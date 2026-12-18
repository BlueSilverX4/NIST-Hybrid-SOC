import os
from google.genai import types
from config import MAX_CHARS

def get_file_content(working_directory=".", file_path=""):
    try:
        # Default working directory to current working directory if missing or relative
        abs_working_dir = os.path.abspath(working_directory)
        
        # Resolve absolute path properly
        if os.path.isabs(file_path):
            abs_file_path = os.path.normpath(file_path)
        else:
            abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(abs_file_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += (
                    f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read (e.g. 'artifacts/auth.log' or absolute path)",
            ),
        },
        required=["file_path"],
    ),
)
