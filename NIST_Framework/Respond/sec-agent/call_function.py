import json
from google.genai import types
from functions.parse_auth_log import parse_auth_log
from functions.parse_http_log import parse_http_log
from functions.generate_sigma_rule import generate_sigma_rule
from functions.generate_yara_rule import generate_yara_rule

# Define tool schemas for Gemini Function Calling
schema_parse_auth_log = types.FunctionDeclaration(
    name="parse_auth_log",
    description="Parses SSH/system authentication logs to extract failed login attempts, successful logins, and brute force IPs.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the auth log file. Defaults to 'artifacts/auth.log'."
            )
        }
    )
)

schema_parse_http_log = types.FunctionDeclaration(
    name="parse_http_log",
    description="Parses HTTP access logs (Nginx/Apache) to detect web application attack vectors like SQL Injection and Path Traversal.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the access log file. Defaults to 'artifacts/access.log'."
            )
        }
    )
)

schema_generate_sigma_rule = types.FunctionDeclaration(
    name="generate_sigma_rule",
    description="Generates a YAML-formatted Sigma rule based on suspicious activity metrics.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "target_ip": types.Schema(type=types.Type.STRING, description="The malicious source IP address."),
            "targeted_users": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of targeted username strings."
            ),
            "fail_count": types.Schema(type=types.Type.INTEGER, description="Threshold count of failed attempts.")
        },
        required=["target_ip", "targeted_users"]
    )
)

schema_generate_yara_rule = types.FunctionDeclaration(
    name="generate_yara_rule",
    description="Generates a YARA detection rule for file or string signature matching.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "rule_name": types.Schema(type=types.Type.STRING, description="Identifier for the YARA rule."),
            "strings_to_match": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of string patterns to match."
            ),
            "sha256_hash": types.Schema(type=types.Type.STRING, description="Optional SHA256 file hash condition."),
            "description": types.Schema(type=types.Type.STRING, description="Summary description for the rule metadata.")
        },
        required=["rule_name", "strings_to_match"]
    )
)

# Export tools configuration for Gemini Client initialization
sec_agent_tools = types.Tool(
    function_declarations=[
        schema_parse_auth_log,
        schema_parse_http_log,
        schema_generate_sigma_rule,
        schema_generate_yara_rule
    ]
)

# Function Dispatcher
def call_function(function_call):
    name = function_call.name
    args = function_call.args

    if name == "parse_auth_log":
        file_path = args.get("file_path", "artifacts/auth.log")
        return parse_auth_log(file_path=file_path)

    elif name == "parse_http_log":
        file_path = args.get("file_path", "artifacts/access.log")
        return parse_http_log(file_path=file_path)

    elif name == "generate_sigma_rule":
        return generate_sigma_rule(
            target_ip=args.get("target_ip"),
            targeted_users=list(args.get("targeted_users", [])),
            fail_count=int(args.get("fail_count", 5))
        )

    elif name == "generate_yara_rule":
        return generate_yara_rule(
            rule_name=args.get("rule_name"),
            strings_to_match=list(args.get("strings_to_match", [])),
            sha256_hash=args.get("sha256_hash", ""),
            description=args.get("description", "Auto-generated YARA Rule")
        )

    else:
        return json.dumps({"error": f"Unknown function call: {name}"})
