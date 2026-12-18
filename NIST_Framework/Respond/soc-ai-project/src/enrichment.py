#!/usr/bin/env python3

# ============================================================================
# STANDARD LIBRARY
# ============================================================================

import ipaddress
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


# ============================================================================
# PROJECT PATH
# ============================================================================

# IMPORTANT:
# This must happen BEFORE importing config.py.
BASE_DIR = Path(__file__).resolve().parent.parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))


# ============================================================================
# THIRD-PARTY IMPORTS
# ============================================================================

import requests
import urllib3
from dotenv import load_dotenv
from opensearchpy import OpenSearch


# ============================================================================
# ENVIRONMENT
# ============================================================================

load_dotenv(BASE_DIR / ".env")


# ============================================================================
# PROJECT IMPORTS
# ============================================================================

from config import config


# ============================================================================
# TLS WARNING SUPPRESSION
# ============================================================================

# Local Wazuh/OpenSearch installations commonly use self-signed
# certificates. Certificate verification remains configurable.
urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)


# ============================================================================
# CONSTANTS
# ============================================================================

DB_PATH = BASE_DIR / "data" / "threat_cache.db"

DEFAULT_OPENSEARCH_HOST = "127.0.0.1"
DEFAULT_OPENSEARCH_PORT = 9200

DEFAULT_OLLAMA_HOST = "http://localhost:11434"
DEFAULT_OLLAMA_MODEL = "llama3"

# Current Groq production model used as cloud fallback.
DEFAULT_GROQ_MODEL = "llama-3.1-8b-instant"

DEFAULT_ALERT_LEVEL = 7
DEFAULT_ALERT_LIMIT = 10

REQUEST_TIMEOUT = 10
OLLAMA_TIMEOUT = 120
OPENSEARCH_TIMEOUT = 30

ABUSEIPDB_MAX_AGE_DAYS = 90


# ============================================================================
# SQLITE THREAT INTELLIGENCE CACHE
# ============================================================================

def init_cache_db() -> None:
    """Ensure the SQLite threat intelligence cache exists."""

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS ip_cache (
                    ip TEXT PRIMARY KEY,
                    abuse_json TEXT,
                    vt_json TEXT,
                    cached_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            conn.commit()

    except sqlite3.Error as exc:
        print(
            f"[❌] Failed to initialize SQLite cache: {exc}"
        )


def get_cached_intel(
    ip_address: str,
) -> tuple[Optional[dict], Optional[dict]]:
    """
    Retrieve cached AbuseIPDB and VirusTotal data.

    Returns:
        (abuse_data, virustotal_data)

    Returns:
        (None, None) if no valid cache entry exists.
    """

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute(
                """
                SELECT abuse_json, vt_json
                FROM ip_cache
                WHERE ip = ?
                """,
                (ip_address,),
            )

            row = cursor.fetchone()

        if not row:
            return None, None

        abuse_json, vt_json = row

        abuse_data = (
            json.loads(abuse_json)
            if abuse_json
            else None
        )

        vt_data = (
            json.loads(vt_json)
            if vt_json
            else None
        )

        return abuse_data, vt_data

    except (
        sqlite3.Error,
        json.JSONDecodeError,
        TypeError,
    ) as exc:
        print(
            f"    [⚠️] SQLite read error: {exc}"
        )

        return None, None


def save_cached_intel(
    ip_address: str,
    abuse_data: dict,
    vt_data: dict,
) -> None:
    """Save AbuseIPDB and VirusTotal results to SQLite."""

    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO ip_cache (
                    ip,
                    abuse_json,
                    vt_json,
                    cached_at
                )
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
                """,
                (
                    ip_address,
                    json.dumps(abuse_data),
                    json.dumps(vt_data),
                ),
            )

            conn.commit()

    except (
        sqlite3.Error,
        TypeError,
    ) as exc:
        print(
            f"    [⚠️] SQLite write error: {exc}"
        )


# ============================================================================
# ABUSEIPDB
# ============================================================================

def query_abuseipdb(
    ip_address: str,
) -> dict:
    """Query AbuseIPDB API v2 for an IP address."""

    api_key = getattr(
        config,
        "ABUSEIPDB_API_KEY",
        None,
    )

    if not api_key:
        return {
            "status": "skipped",
            "reason": "Missing ABUSEIPDB_API_KEY",
        }

    url = "https://api.abuseipdb.com/api/v2/check"

    headers = {
        "Accept": "application/json",
        "Key": api_key,
    }

    params = {
        "ipAddress": ip_address,
        "maxAgeInDays": ABUSEIPDB_MAX_AGE_DAYS,
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=REQUEST_TIMEOUT,
        )

        if response.status_code == 200:
            payload = response.json()

            data = payload.get(
                "data",
                {},
            )

            return {
                "status": "success",
                "abuse_confidence_score": data.get(
                    "abuseConfidenceScore"
                ),
                "country_code": data.get(
                    "countryCode"
                ),
                "isp": data.get(
                    "isp"
                ),
                "domain": data.get(
                    "domain"
                ),
                "total_reports": data.get(
                    "totalReports"
                ),
                "is_tor": data.get(
                    "isTor",
                    False,
                ),
            }

        return {
            "status": "error",
            "code": response.status_code,
            "reason": response.text[:500],
        }

    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "reason": "AbuseIPDB request timed out",
        }

    except requests.exceptions.RequestException as exc:
        return {
            "status": "error",
            "reason": str(exc),
        }

    except (
        ValueError,
        TypeError,
        json.JSONDecodeError,
    ) as exc:
        return {
            "status": "error",
            "reason": f"Invalid AbuseIPDB response: {exc}",
        }


# ============================================================================
# VIRUSTOTAL
# ============================================================================

def query_virustotal_ip(
    ip_address: str,
) -> dict:
    """Query VirusTotal v3 for IP reputation."""

    api_key = getattr(
        config,
        "VIRUSTOTAL_API_KEY",
        None,
    )

    if not api_key:
        return {
            "status": "skipped",
            "reason": "Missing VIRUSTOTAL_API_KEY",
        }

    url = (
        "https://www.virustotal.com/"
        f"api/v3/ip_addresses/{ip_address}"
    )

    headers = {
        "x-apikey": api_key,
        "Accept": "application/json",
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=REQUEST_TIMEOUT,
        )

        if response.status_code == 200:
            payload = response.json()

            attributes = (
                payload
                .get("data", {})
                .get("attributes", {})
            )

            stats = attributes.get(
                "last_analysis_stats",
                {},
            )

            return {
                "status": "success",
                "malicious": stats.get(
                    "malicious",
                    0,
                ),
                "suspicious": stats.get(
                    "suspicious",
                    0,
                ),
                "harmless": stats.get(
                    "harmless",
                    0,
                ),
                "undetected": stats.get(
                    "undetected",
                    0,
                ),
            }

        return {
            "status": "error",
            "code": response.status_code,
            "reason": response.text[:500],
        }

    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "reason": "VirusTotal request timed out",
        }

    except requests.exceptions.RequestException as exc:
        return {
            "status": "error",
            "reason": str(exc),
        }

    except (
        ValueError,
        TypeError,
        json.JSONDecodeError,
    ) as exc:
        return {
            "status": "error",
            "reason": f"Invalid VirusTotal response: {exc}",
        }


# ============================================================================
# AI TRIAGE PROMPT
# ============================================================================

def build_triage_prompt(
    source: dict,
    threat_intel: dict,
    risk_score: float,
) -> str:
    """Build the SOC analyst prompt used by Ollama and Groq."""

    rule = source.get(
        "rule",
        {},
    )

    agent = source.get(
        "agent",
        {},
    )

    network_ctx = threat_intel.get(
        "network_context",
        {},
    )

    abuse_data = threat_intel.get(
        "abuseipdb",
        {},
    )

    vt_data = threat_intel.get(
        "virustotal",
        {},
    )

    return f"""
You are an expert Security Operations Center (SOC) Analyst.

Analyze the following security alert telemetry and produce a brief,
action-oriented incident assessment.

TELEMETRY DATA:

Rule Description:
{rule.get("description", "Unknown Rule")}

Wazuh Severity:
{rule.get("level", 0)}

Target Host:
{agent.get("name", "Unknown Agent")}

Target Host IP:
{agent.get("ip", "N/A")}

Source IP:
{network_ctx.get("source_ip", "N/A")}

IP Category:
{network_ctx.get("ip_category", "Unknown")}

Calculated Risk Score:
{risk_score}/100

AbuseIPDB Confidence Score:
{abuse_data.get("abuse_confidence_score", "N/A")}%

AbuseIPDB Total Reports:
{abuse_data.get("total_reports", "N/A")}

AbuseIPDB Country:
{abuse_data.get("country_code", "N/A")}

AbuseIPDB ISP:
{abuse_data.get("isp", "N/A")}

AbuseIPDB Tor Exit Node:
{abuse_data.get("is_tor", "N/A")}

VirusTotal Malicious Detections:
{vt_data.get("malicious", "N/A")}

VirusTotal Suspicious Detections:
{vt_data.get("suspicious", "N/A")}

INSTRUCTIONS:

Provide exactly two sections:

1. INCIDENT SUMMARY
   Explain what occurred, the severity, and why the activity may be suspicious.

2. RECOMMENDED ACTION
   Provide two immediate tactical steps for containment or investigation.

Keep the response under 150 words.
""".strip()


# ============================================================================
# OLLAMA + GROQ AI TRIAGE
# ============================================================================

def generate_llm_triage_report(
    source: dict,
    threat_intel: dict,
    risk_score: float,
) -> str:
    """
    Generate a SOC triage report.

    Primary:
        Local Ollama

    Fallback:
        Groq

    No OpenAI dependency is used.
    """

    ollama_host = getattr(
        config,
        "OLLAMA_HOST",
        DEFAULT_OLLAMA_HOST,
    )

    local_model = getattr(
        config,
        "OLLAMA_MODEL",
        DEFAULT_OLLAMA_MODEL,
    )

    groq_api_key = os.getenv(
        "GROQ_API_KEY"
    )

    groq_model = os.getenv(
        "GROQ_MODEL",
        DEFAULT_GROQ_MODEL,
    )

    ollama_host = str(
        ollama_host
    ).rstrip("/")

    prompt = build_triage_prompt(
        source,
        threat_intel,
        risk_score,
    )

    # ========================================================================
    # LOCAL OLLAMA
    # ========================================================================

    print(
        f"    [*] Ollama model: {local_model}"
    )

    try:
        url = (
            f"{ollama_host}/api/generate"
        )

        response = requests.post(
            url,
            json={
                "model": local_model,
                "prompt": prompt,
                "stream": True,
                "options": {
                    "temperature": 0.2,
                    "num_ctx": 2048,
                    "num_predict": 200,
                    "keep_alive": 300,
                },
            },
            timeout=OLLAMA_TIMEOUT,
            stream=True,
        )

        response.raise_for_status()

        full_text = ""

        for line in response.iter_lines():
            if not line:
                continue

            try:
                chunk = json.loads(
                    line.decode("utf-8")
                )

                full_text += chunk.get(
                    "response",
                    "",
                )

            except (
                json.JSONDecodeError,
                UnicodeDecodeError,
            ):
                continue

        if full_text.strip():
            print(
                "    [✓] Ollama triage completed."
            )

            return full_text.strip()

        print(
            "    [⚠️] Ollama returned an empty response."
        )

    except requests.exceptions.Timeout:
        print(
            "    [⚠️] Ollama timed out."
        )

    except requests.exceptions.ConnectionError:
        print(
            "    [⚠️] Ollama is unavailable."
        )

    except requests.exceptions.RequestException as exc:
        print(
            f"    [⚠️] Ollama request failed: {exc}"
        )

    except Exception as exc:
        print(
            f"    [⚠️] Ollama failed: {exc}"
        )

    # ========================================================================
    # GROQ FALLBACK
    # ========================================================================

    if not groq_api_key:
        return (
            "[⚠️] Ollama failed and "
            "GROQ_API_KEY is not configured."
        )

    print(
        f"    [*] Falling back to Groq: {groq_model}"
    )

    try:
        from groq import Groq

        client = Groq(
            api_key=groq_api_key
        )

        completion = client.chat.completions.create(
            model=groq_model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert SOC analyst. "
                        "Be concise, factual, and action-oriented."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            temperature=0.2,
            max_tokens=200,
        )

        content = (
            completion
            .choices[0]
            .message
            .content
        )

        if content:
            print(
                "    [✓] Groq triage completed."
            )

            return content.strip()

        return (
            "[⚠️] Groq returned an empty response."
        )

    except Exception as exc:
        print(
            f"    [⚠️] Groq fallback failed: {exc}"
        )

        return (
            "[⚠️] AI triage unavailable. "
            f"Ollama and Groq failed: {exc}"
        )


# ============================================================================
# OPENSEARCH CONNECTION
# ============================================================================

def get_opensearch_client() -> OpenSearch:
    """Initialize an OpenSearch client configured for Wazuh Indexer."""

    siem_host = getattr(
        config,
        "SIEM_HOST",
        DEFAULT_OPENSEARCH_HOST,
    )

    siem_port = getattr(
        config,
        "SIEM_PORT",
        DEFAULT_OPENSEARCH_PORT,
    )

    siem_host = (
        str(siem_host)
        .replace("https://", "")
        .replace("http://", "")
        .split(":")[0]
    )

    try:
        siem_port = int(
            siem_port
        )
    except (
        TypeError,
        ValueError,
    ):
        siem_port = DEFAULT_OPENSEARCH_PORT

    username, password = getattr(
        config,
        "active_auth",
        ("admin", "admin"),
    )

    verify_certs = getattr(
        config,
        "VERIFY_CERTS",
        False,
    )

    return OpenSearch(
        hosts=[
            {
                "host": siem_host,
                "port": siem_port,
                "scheme": "https",
            }
        ],
        http_auth=(
            username,
            password,
        ),
        verify_certs=verify_certs,
        ssl_show_warn=False,
        timeout=OPENSEARCH_TIMEOUT,
        max_retries=3,
        retry_on_timeout=True,
    )


def test_opensearch_connection(
    client: OpenSearch,
) -> bool:
    """Verify connectivity to OpenSearch."""

    try:
        info = client.info()

        cluster_name = info.get(
            "cluster_name",
            "unknown",
        )

        version = (
            info.get(
                "version",
                {},
            )
            .get(
                "number",
                "unknown",
            )
        )

        print(
            "[✓] OpenSearch connection successful."
        )

        print(
            f"    Cluster: {cluster_name}"
        )

        print(
            f"    Version: {version}"
        )

        return True

    except Exception as exc:
        print(
            f"[❌] OpenSearch connection failed: {exc}"
        )

        return False


# ============================================================================
# ALERT RETRIEVAL
# ============================================================================

def fetch_raw_alerts(
    client: OpenSearch,
    index_pattern: str,
    size: int = DEFAULT_ALERT_LIMIT,
) -> list:
    """
    Fetch recent high-severity alerts that have not yet been enriched.
    """

    query = {
        "size": size,

        "query": {
            "bool": {
                "must": [
                    {
                        "range": {
                            "rule.level": {
                                "gte": DEFAULT_ALERT_LEVEL,
                            }
                        }
                    }
                ],

                "must_not": [
                    {
                        "exists": {
                            "field": "enrichment_status",
                        }
                    }
                ],
            }
        },

        "sort": [
            {
                "@timestamp": {
                    "order": "desc",
                }
            }
        ],
    }

    try:
        response = client.search(
            index=index_pattern,
            body=query,
        )

        hits = (
            response
            .get("hits", {})
            .get("hits", [])
        )

        print(
            f"[+] Found {len(hits)} raw alert(s) "
            "ready for enrichment."
        )

        return hits

    except Exception as exc:
        print(
            f"[❌] Failed to query alerts: {exc}"
        )

        return []


# ============================================================================
# IP CLASSIFICATION
# ============================================================================

def is_private_or_invalid_ip(
    ip_address: str,
) -> bool:
    """
    Determine whether an IP should be treated as internal/non-public.

    Handles:

        - IPv4 private addresses
        - IPv6 private addresses
        - Loopback
        - Link-local
        - Unspecified addresses
        - Invalid/empty values
    """

    if not ip_address:
        return True

    try:
        ip = ipaddress.ip_address(
            ip_address.strip()
        )

    except ValueError:
        return True

    return (
        ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_unspecified
    )


# ============================================================================
# RISK SCORING
# ============================================================================

def calculate_risk_score(
    rule_level: int,
    abuse_score: float,
    vt_malicious: int,
) -> float:
    """
    Calculate normalized SOC risk score.

    Formula:

        Wazuh level × 5
        +
        AbuseIPDB score × 0.4
        +
        VirusTotal malicious × 15

    Maximum score: 100
    """

    risk = (
        (rule_level * 5)
        + (float(abuse_score) * 0.4)
        + (int(vt_malicious) * 15)
    )

    return round(
        min(100, risk),
        2,
    )


# ============================================================================
# ALERT ENRICHMENT
# ============================================================================

def enrich_alert_payload(
    source: dict,
) -> dict:
    """
    Apply SOC enrichment logic to a Wazuh alert.

    Includes:

        - Source IP identification
        - Internal/public classification
        - AbuseIPDB enrichment
        - VirusTotal enrichment
        - SQLite caching
        - Risk scoring
        - Ollama/Groq AI triage
    """

    data = source.get(
        "data",
        {},
    )

    agent = source.get(
        "agent",
        {},
    )

    rule = source.get(
        "rule",
        {},
    )

    # ========================================================================
    # SOURCE IP
    # ========================================================================

    src_ip = (
        data.get("srcip")
        or data.get("src_ip")
        or agent.get("ip")
        or ""
    )

    is_internal = is_private_or_invalid_ip(
        src_ip
    )

    # ========================================================================
    # DEFAULT THREAT INTELLIGENCE
    # ========================================================================

    abuse_data = {
        "status": "skipped",
        "reason": (
            "Internal, missing, or invalid IP"
        ),
    }

    vt_data = {
        "status": "skipped",
        "reason": (
            "Internal, missing, or invalid IP"
        ),
    }

    # ========================================================================
    # EXTERNAL IP ENRICHMENT
    # ========================================================================

    if not is_internal:

        cached_abuse, cached_vt = (
            get_cached_intel(
                src_ip
            )
        )

        if (
            cached_abuse is not None
            and cached_vt is not None
        ):

            print(
                f"    [*] SQLite cache hit "
                f"for IP: {src_ip}"
            )

            abuse_data = cached_abuse
            vt_data = cached_vt

        else:

            print(
                f"    [*] Querying external APIs "
                f"for IP: {src_ip}"
            )

            # ----------------------------------------------------------------
            # AbuseIPDB
            # ----------------------------------------------------------------

            abuse_data = query_abuseipdb(
                src_ip
            )

            if abuse_data.get(
                "status"
            ) == "success":

                print(
                    "    [✓] AbuseIPDB enrichment successful."
                )

            else:

                print(
                    "    [⚠️] AbuseIPDB: "
                    f"{abuse_data.get('reason', 'Unknown error')}"
                )

            # ----------------------------------------------------------------
            # VirusTotal
            # ----------------------------------------------------------------

            vt_data = query_virustotal_ip(
                src_ip
            )

            if vt_data.get(
                "status"
            ) == "success":

                print(
                    "    [✓] VirusTotal enrichment successful."
                )

            else:

                print(
                    "    [⚠️] VirusTotal: "
                    f"{vt_data.get('reason', 'Unknown error')}"
                )

            # ----------------------------------------------------------------
            # Cache results
            # ----------------------------------------------------------------

            save_cached_intel(
                src_ip,
                abuse_data,
                vt_data,
            )

    else:

        print(
            f"    [*] Skipping external threat "
            f"intelligence for internal IP: "
            f"{src_ip or 'N/A'}"
        )

    # ========================================================================
    # EXTRACT REPUTATION VALUES
    # ========================================================================

    abuse_score = 0

    if abuse_data.get(
        "status"
    ) == "success":

        abuse_score = (
            abuse_data.get(
                "abuse_confidence_score",
                0,
            )
            or 0
        )

    vt_malicious = 0

    if vt_data.get(
        "status"
    ) == "success":

        vt_malicious = (
            vt_data.get(
                "malicious",
                0,
            )
            or 0
        )

    # ========================================================================
    # WAZUH BASE SEVERITY
    # ========================================================================

    try:

        base_level = int(
            rule.get(
                "level",
                0,
            )
            or 0
        )

    except (
        TypeError,
        ValueError,
    ):

        base_level = 0

    # ========================================================================
    # RISK SCORE
    # ========================================================================

    calculated_risk = calculate_risk_score(
        rule_level=base_level,
        abuse_score=abuse_score,
        vt_malicious=vt_malicious,
    )

    print(
        f"    [*] Risk score: "
        f"{calculated_risk}/100"
    )

    # ========================================================================
    # NETWORK CONTEXT
    # ========================================================================

    network_context = {
        "source_ip": src_ip or "N/A",

        "ip_category": (
            "Private/Internal"
            if is_internal
            else "Public/External"
        ),
    }

    # ========================================================================
    # THREAT INTELLIGENCE OBJECT
    # ========================================================================

    threat_intel = {
        "network_context": network_context,

        "abuseipdb": abuse_data,

        "virustotal": vt_data,
    }

    # ========================================================================
    # AI TRIAGE
    # ========================================================================

    llm_triage_report = None

    if (
        calculated_risk >= 50
        or base_level >= 10
    ):

        print(
            "    [*] AI triage threshold reached."
        )

        llm_triage_report = (
            generate_llm_triage_report(
                source,
                threat_intel,
                calculated_risk,
            )
        )

    else:

        print(
            "    [*] AI triage skipped "
            f"(risk={calculated_risk}, "
            f"level={base_level})."
        )

    # ========================================================================
    # RECOMMENDED ACTION
    # ========================================================================

    if calculated_risk >= 70:

        recommended_action = (
            "Isolate Endpoint"
        )

    elif calculated_risk >= 40:

        recommended_action = (
            "Investigate"
        )

    else:

        recommended_action = (
            "Monitor"
        )

    # ========================================================================
    # FINAL ENRICHMENT PAYLOAD
    # ========================================================================

    return {
        "enrichment_status": "completed",

        "enriched_at": (
            datetime.now(
                timezone.utc
            ).isoformat()
        ),

        "network_context": network_context,

        "threat_intel": {
            "abuseipdb": abuse_data,
            "virustotal": vt_data,
        },

        "soc_triage": {
            "risk_score": calculated_risk,

            "recommended_action": (
                recommended_action
            ),

            "llm_triage_report": (
                llm_triage_report
            ),
        },
    }


# ============================================================================
# OPENSEARCH UPDATE
# ============================================================================

def update_alert_in_opensearch(
    client: OpenSearch,
    doc_id: str,
    index_name: str,
    enrichment_data: dict,
) -> bool:
    """Update an existing Wazuh alert with enrichment metadata."""

    try:

        result = client.update(
            index=index_name,
            id=doc_id,
            body={
                "doc": enrichment_data,
            },
        )

        print(
            f"[✓] Document {doc_id} enriched successfully. "
            f"Result: {result.get('result')}"
        )

        return True

    except Exception as exc:

        print(
            f"[❌] Failed to update document "
            f"{doc_id}: {exc}"
        )

        return False


# ============================================================================
# MAIN PIPELINE
# ============================================================================

def run_enrichment_pipeline() -> None:
    """
    Main SOC AI enrichment pipeline.

    Flow:

        Wazuh
          ↓
        OpenSearch
          ↓
        Threat Intelligence
          ↓
        Risk Scoring
          ↓
        Ollama
          ↓
        Groq fallback
          ↓
        OpenSearch enrichment
    """

    print("=" * 70)
    print(
        " Starting SOC AI Enrichment Pipeline"
    )
    print(
        " OpenSearch + Threat Intel + Ollama + Groq"
    )
    print("=" * 70)

    # ========================================================================
    # INITIALIZE CACHE
    # ========================================================================

    init_cache_db()

    print(
        f"[✓] SQLite cache ready: {DB_PATH}"
    )

    # ========================================================================
    # CONNECT TO OPENSEARCH
    # ========================================================================

    client = get_opensearch_client()

    if not test_opensearch_connection(
        client
    ):

        print(
            "[❌] Pipeline stopped because "
            "OpenSearch is unavailable."
        )

        return

    # ========================================================================
    # DETERMINE TODAY'S WAZUH INDEX
    # ========================================================================

    today = datetime.now(
        timezone.utc
    ).strftime("%Y.%m.%d")

    target_index = (
        f"wazuh-alerts-4.x-{today}"
    )

    print(
        f"[+] Target index: {target_index}"
    )

    # ========================================================================
    # RETRIEVE ALERTS
    # ========================================================================

    alerts = fetch_raw_alerts(
        client,
        index_pattern=target_index,
        size=DEFAULT_ALERT_LIMIT,
    )

    if not alerts:

        print(
            "[*] No unprocessed high-severity "
            "alerts found."
        )

        return

    # ========================================================================
    # PROCESS ALERTS
    # ========================================================================

    successful = 0
    failed = 0

    for alert in alerts:

        doc_id = alert.get(
            "_id"
        )

        index_name = alert.get(
            "_index"
        )

        raw_source = alert.get(
            "_source",
            {},
        )

        rule = raw_source.get(
            "rule",
            {},
        )

        rule_id = rule.get(
            "id",
            "N/A",
        )

        rule_description = rule.get(
            "description",
            "Unknown Rule",
        )

        print()
        print(
            "-" * 70
        )

        print(
            "[>] Processing Alert"
        )

        print(
            f"    ID: {doc_id}"
        )

        print(
            f"    Rule: {rule_id}"
        )

        print(
            f"    Description: {rule_description}"
        )

        try:

            enrichment_payload = (
                enrich_alert_payload(
                    raw_source
                )
            )

            success = (
                update_alert_in_opensearch(
                    client,
                    doc_id=doc_id,
                    index_name=index_name,
                    enrichment_data=(
                        enrichment_payload
                    ),
                )
            )

            if success:

                successful += 1

            else:

                failed += 1

        except Exception as exc:

            failed += 1

            print(
                f"[❌] Alert processing failed: "
                f"{exc}"
            )

    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================

    print()
    print(
        "=" * 70
    )

    print(
        " SOC AI ENRICHMENT COMPLETE"
    )

    print(
        "=" * 70
    )

    print(
        f"Processed : {len(alerts)}"
    )

    print(
        f"Successful: {successful}"
    )

    print(
        f"Failed    : {failed}"
    )

    print(
        "=" * 70
    )


# ============================================================================
# SCRIPT ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    run_enrichment_pipeline()
