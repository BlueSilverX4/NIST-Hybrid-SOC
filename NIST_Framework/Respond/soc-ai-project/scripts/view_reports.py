#!/usr/bin/env python3

"""
SOC AI Enriched Report Viewer
=============================

Displays Wazuh alerts that have been processed by the
SOC AI enrichment pipeline.
"""

# ----------------------------------------------------------------------
# FIX: Ensure project root is on sys.path
# ----------------------------------------------------------------------

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# ----------------------------------------------------------------------
# ORIGINAL IMPORTS
# ----------------------------------------------------------------------

import warnings

from opensearchpy import OpenSearch
from opensearchpy.exceptions import OpenSearchWarning

from config import config


# ----------------------------------------------------------------------
# WARNING SUPPRESSION
# ----------------------------------------------------------------------

warnings.filterwarnings(
    "ignore",
    category=OpenSearchWarning,
)


# ----------------------------------------------------------------------
# OPENSEARCH CLIENT
# ----------------------------------------------------------------------

def create_opensearch_client() -> OpenSearch:
    return OpenSearch(
        hosts=[config.active_host],
        http_auth=config.active_auth,
        verify_certs=config.VERIFY_CERTS,
        ssl_show_warn=False,
        timeout=30,
        max_retries=3,
        retry_on_timeout=True,
    )


# ----------------------------------------------------------------------
# DISPLAY HELPERS
# ----------------------------------------------------------------------

def print_separator(character="=", length=74):
    print(character * length)


def safe_value(value, default="N/A"):
    if value is None:
        return default
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return default
    return value


def print_report(hit):
    doc_id = hit.get("_id", "N/A")
    source = hit.get("_source", {})

    timestamp = source.get("@timestamp", "N/A")

    rule = source.get("rule", {})
    rule_id = safe_value(rule.get("id"))
    rule_description = safe_value(rule.get("description"))
    rule_level = safe_value(rule.get("level"))

    agent = source.get("agent", {})
    agent_name = safe_value(agent.get("name"))
    agent_ip = safe_value(agent.get("ip"))

    network_context = source.get("network_context", {})
    source_ip = safe_value(network_context.get("source_ip"))
    ip_category = safe_value(network_context.get("ip_category"))

    if source_ip == "N/A":
        data = source.get("data", {})
        source_ip = safe_value(data.get("srcip"))

    soc_triage = source.get("soc_triage", {})
    risk_score = safe_value(soc_triage.get("risk_score"))
    recommended_action = safe_value(soc_triage.get("recommended_action"))
    llm_report = safe_value(
        soc_triage.get("llm_triage_report"),
        "No AI triage report generated.",
    )

    threat_intel = source.get("threat_intel", {})
    abuseipdb = threat_intel.get("abuseipdb", {})
    virustotal = threat_intel.get("virustotal", {})

    abuse_score = safe_value(abuseipdb.get("abuse_confidence_score"))
    abuse_reports = safe_value(abuseipdb.get("total_reports"))
    abuse_country = safe_value(abuseipdb.get("country_code"))
    abuse_isp = safe_value(abuseipdb.get("isp"))
    abuse_tor = safe_value(abuseipdb.get("is_tor"), "N/A")

    vt_malicious = safe_value(virustotal.get("malicious"))
    vt_suspicious = safe_value(virustotal.get("suspicious"))
    vt_harmless = safe_value(virustotal.get("harmless"))

    print_separator()
    print("                    SOC INCIDENT REPORT")
    print_separator()

    print(f"Alert ID        : {doc_id}")
    print(f"Timestamp       : {timestamp}")
    print(f"Agent           : {agent_name}")
    print(f"Agent IP        : {agent_ip}")
    print()

    print(f"Rule ID         : {rule_id}")
    print(f"Rule Level      : {rule_level}")
    print(f"Description     : {rule_description}")
    print()

    print_separator("-")
    print("NETWORK CONTEXT")
    print_separator("-")
    print(f"Source IP       : {source_ip}")
    print(f"IP Category     : {ip_category}")
    print()

    print_separator("-")
    print("THREAT INTELLIGENCE")
    print_separator("-")
    print(f"AbuseIPDB Score : {abuse_score}")
    print(f"Abuse Reports   : {abuse_reports}")
    print(f"Country         : {abuse_country}")
    print(f"ISP             : {abuse_isp}")
    print(f"Tor Exit Node   : {abuse_tor}")
    print()
    print(f"VirusTotal Mal. : {vt_malicious}")
    print(f"VirusTotal Susp.: {vt_suspicious}")
    print(f"VirusTotal Safe : {vt_harmless}")
    print()

    print_separator("-")
    print("SOC TRIAGE")
    print_separator("-")
    print(f"Risk Score      : {risk_score} / 100")
    print(f"Recommended     : {recommended_action}")
    print()
    print("AI TRIAGE REPORT:")
    print()
    print(llm_report)
    print()
    print_separator()


# ----------------------------------------------------------------------
# FETCH ENRICHED REPORTS
# ----------------------------------------------------------------------

def fetch_enriched_reports(limit=5):
    client = create_opensearch_client()

    query = {
        "size": limit,
        "query": {"exists": {"field": "soc_triage"}},
        "sort": [{"@timestamp": {"order": "desc"}}],
    }

    try:
        client.info()

        response = client.search(
            index=config.active_index,
            body=query,
        )

        hits = response.get("hits", {}).get("hits", [])

        if not hits:
            print("\n[!] No enriched reports found in OpenSearch.\n")
            return

        print()
        print_separator()
        print("                 ENRICHED SOC INCIDENT REPORTS")
        print_separator()
        print(f"Showing newest {len(hits)} enriched alert(s).\n")

        for hit in hits:
            print_report(hit)
            print()

    except Exception as exc:
        print(f"\n[❌] Error querying OpenSearch: {exc}\n")


# ----------------------------------------------------------------------
# MAIN
# ----------------------------------------------------------------------

if __name__ == "__main__":
    fetch_enriched_reports()
