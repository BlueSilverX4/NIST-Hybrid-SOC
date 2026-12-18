import argparse
import os
import sys
import time
import traceback
from dotenv import load_dotenv

from google.genai import Client
from google.genai import types

from call_function import available_tools, execute_tool_call
from config import MAX_ITERS
from prompts import SOC_SYSTEM_PROMPT as system_prompt


def generate_content(client, messages, verbose):
    """Handles the API call using the high-quota Gemini 3.1 Flash-Lite."""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_tools],
                system_instruction=system_prompt,
            ),
        )
    except Exception as e:
        # Rethrow so the loop can catch 429s specifically
        raise e

    if not response or not response.candidates:
        raise RuntimeError("API response malformed")

    if verbose:
        print(
            f"Tokens: P={response.usage_metadata.prompt_token_count} "
            f"R={response.usage_metadata.candidates_token_count}"
        )

    model_content = response.candidates[0].content
    messages.append(model_content)

    # Extract tool calls
    tool_calls = []
    if model_content.parts:
        tool_calls = [
            p.function_call
            for p in model_content.parts
            if p.function_call
        ]

    # If no tool calls, return the model's text output
    if not tool_calls:
        return response.text

    # Execute tool calls
    tool_responses = []
    for fc in tool_calls:
        result_part = execute_tool_call(fc, verbose)
        tool_responses.append(result_part)

    # Append tool responses back into the conversation
    messages.append(types.Content(role="tool", parts=tool_responses))
    return None


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not set")
        sys.exit(1)

    client = Client(api_key=api_key)

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    for _ in range(MAX_ITERS):
        try:
            final_text = generate_content(client, messages, args.verbose)

            if final_text:
                print(f"\n--- Response ---\n{final_text}")
                return

        except Exception as e:
            if "429" in str(e):
                print("🕒 Rate limit hit. Cooling down for 30s...")
                time.sleep(30)
                continue

            traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    main()

