import sys
import urllib3
from pathlib import Path
from datetime import datetime, timezone

# Ensure project root is in Python path for 'config' import
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from opensearchpy import OpenSearch
from config import config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def inject_public_test_alert():
    # Initialize OpenSearch client
    host = getattr(config, "SIEM_HOST", "127.0.0.1").replace('https://', '').replace('http://', '').split(':')[0]
    client = OpenSearch(
        hosts=[{
            'host': host,
            'port': 9200,
            'scheme': 'https'
        }],
        http_auth=getattr(config, "active_auth", ("admin", "admin")),
        verify_certs=getattr(config, "VERIFY_CERTS", False),
        ssl_show_warn=False,
        timeout=30,
        max_retries=3,
        retry_on_timeout=True
    )

    today = datetime.now(timezone.utc).strftime("%Y.%m.%d")
    target_index = f"wazuh-alerts-4.x-{today}"

    # Target a public IP to trigger API lookups
    TEST_PUBLIC_IP = "185.220.101.5"  # Known Tor exit node / active scanner IP

    mock_alert = {
        "@timestamp": datetime.now(timezone.utc).isoformat(),
        "rule": {
            "id": "5710",
            "level": 10,
            "description": "SSHD attempt from external high-risk IP address."
        },
        "agent": {
            "name": "kali-lab-endpoint",
            "ip": "192.168.1.50"
        },
        "full_log": f"Aug 08 02:15:22 kali-lab sshd[20140]: Failed password for invalid user admin from {TEST_PUBLIC_IP} port 51022 ssh2",
        "data": {
            "srcip": TEST_PUBLIC_IP,
            "dstuser": "admin"
        }
    }

    try:
        res = client.index(index=target_index, body=mock_alert)
        print(f"[✓] Successfully injected public IP test alert!")
        print(f"    Target IP : {TEST_PUBLIC_IP}")
        print(f"    Index     : {target_index}")
        print(f"    Doc ID    : {res['_id']}")
    except Exception as e:
        print(f"[❌] Injection failed: {e}")

if __name__ == "__main__":
    inject_public_test_alert()
