import urllib3
from opensearchpy import OpenSearch
from config import config

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def test_connection():
    print("=" * 50)
    print(f" Testing connection to {config.SIEM_TYPE.upper()}...")
    print(f" Target Host  : {config.active_host}")
    print(f" User         : {config.active_auth[0]}")
    print(f" Target Index : {config.active_index}")
    print("=" * 50)

    try:
        # Initialize native OpenSearch client
        client = OpenSearch(
            hosts=[config.active_host],
            http_auth=config.active_auth,
            verify_certs=config.VERIFY_CERTS,
            ssl_show_warn=False,
            timeout=10
        )

        # Get cluster info
        info = client.info()
        print(" [✓] Successfully connected to Wazuh Indexer / OpenSearch!")
        print(f" Cluster Name : {info.get('cluster_name')}")
        print(f" Version      : {info.get('version', {}).get('number')}")

        # Get health
        health = client.cluster.health()
        print(f" Status       : {health.get('status').upper()}")

    except Exception as e:
        print(f"\n [❌] Connection Error: {e}")

if __name__ == "__main__":
    test_connection()
