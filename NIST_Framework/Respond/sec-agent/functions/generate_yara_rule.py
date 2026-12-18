import json
from datetime import datetime

def generate_yara_rule(
    rule_name="Suspicious_Payload_Artifact",
    strings_to_match=None,
    sha256_hash=None,
    description="Automated YARA rule for endpoint threat detection."
):
    """
    Generates a standardized YARA detection rule string based on provided string patterns or SHA256 hashes.
    """
    if strings_to_match is None:
        strings_to_match = []

    # Clean rule name (YARA identifiers allow letters, numbers, underscores)
    clean_rule_name = "".join(c if c.isalnum() or c == "_" else "_" for c in rule_name)
    if not clean_rule_name[0].isalpha() and clean_rule_name[0] != "_":
        clean_rule_name = "Rule_" + clean_rule_name

    date_str = datetime.now().strftime("%Y-%m-%d")

    string_block = ""
    conditions = []

    # Construct String Indicators
    if strings_to_match:
        string_lines = []
        for idx, pattern in enumerate(strings_to_match):
            var_name = f"$str{idx + 1}"
            string_lines.append(f'        {var_name} = "{pattern}" ascii wide nocase')
        string_block = "    strings:\n" + "\n".join(string_lines) + "\n"
        conditions.append("any of ($str*)")

    # Construct Hash Condition if provided
    if sha256_hash:
        conditions.append(f'hash.sha256(0, filesize) == "{sha256_hash}"')

    # Fallback condition if no specific indicators provided
    if not conditions:
        conditions.append("uint16(0) == 0x5A4D")  # PE header fallback check

    condition_block = "    condition:\n        " + " or\n        ".join(conditions)

    # Format YARA Rule
    yara_rule = f"""import "hash"

rule {clean_rule_name} {{
    meta:
        description = "{description}"
        author = "SecAgent Automated SOC Engine"
        date = "{date_str}"
        severity = "Medium"

{string_block}{condition_block}
}}
"""

    return yara_rule
