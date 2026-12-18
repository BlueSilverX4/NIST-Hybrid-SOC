import yaml
import json
from datetime import datetime

def generate_sigma_rule(target_ip, targeted_users, fail_count=3, title="SSH Brute Force Attempt Detected"):
    """
    Generates a standardized Sigma detection rule (YAML format) based on 
    parsed IOCs from authentication log analysis.
    """
    try:
        rule_data = {
            "title": title,
            "id": "e81d7632-4d51-41fa-8a8f-" + datetime.now().strftime("%Y%m%m%S"),
            "status": "experimental",
            "description": f"Detects multiple SSH failed authentication attempts targeting {', '.join(targeted_users)} from source IP {target_ip}.",
            "author": "SecAgent Automated SOC Engine",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "logsource": {
                "category": "authentication",
                "product": "linux"
            },
            "detection": {
                "selection": {
                    "EventID": "sshd",
                    "SrcIP": target_ip,
                    "TargetUser": targeted_users
                },
                "condition": f"selection | count() >= {fail_count}"
            },
            "falsepositives": [
                "System administrators mistyping credentials",
                "Automated internal management scripts"
            ],
            "level": "medium"
        }

        yaml_output = yaml.dump(rule_data, sort_keys=False, default_flow_style=False)
        return yaml_output

    except Exception as e:
        return json.dumps({"error": f"Failed to generate Sigma rule: {str(e)}"})
