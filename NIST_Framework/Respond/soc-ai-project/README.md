# 🛡️ SOC AI Pipeline

**Automated SIEM Threat Intelligence & AI Triage Engine**

**Python · OpenSearch · Wazuh · Ollama · Groq · SQLite**

An automated threat-enrichment and SOC triage pipeline that transforms raw Wazuh SIEM alerts into structured incident reports. The pipeline combines local AI processing, cloud AI failover, threat intelligence, risk scoring, and OpenSearch enrichment.

> **Repository:** [BlueSilverX4/soc-ai-project](https://github.com/BlueSilverX4/soc-ai-project)

---

## ✨ Key Features

### Hybrid AI Failover
- Uses local **Ollama (`gemma:2b`)** for private AI triage.
- Automatically falls back to **Groq (`llama-3.1-8b-instant`)** when local inference times out or fails.
- Keeps the local-first architecture while providing a resilient fallback path.

### Threat Intelligence & Caching
- Queries threat intelligence sources for external IP evaluation.
- Uses a local SQLite database (`threat_cache.db`) to cache results.
- Reduces redundant external API requests and improves repeat evaluations.

### Wazuh & OpenSearch Enrichment
- Reads security alerts from Wazuh/OpenSearch.
- Calculates normalized risk scores from **0.0–100.0**.
- Writes structured `soc_triage` data back into the OpenSearch alert document.
- Targets Wazuh alert indices such as `wazuh-alerts-4.x-*`.

### SOC Analyst CLI Reporting
- Provides a command-line report viewer.
- Renders enriched alerts as structured SOC incident reports.
- Includes a test utility for injecting sample alerts.

---

## 🏗️ Architecture

```text
[ Wazuh Alert ]
       │
       ▼
[ OpenSearch Index ]
       │
       ▼
[ Enrichment Engine ]
       │
       ├───────────────┐
       ▼               ▼
[ Threat Intel ]   [ SQLite Cache ]
       │               │
       └───────┬───────┘
               ▼
      [ Risk Score Evaluator ]
               │
               ▼
       [ AI Triage Generator ]
          ┌────┴────┐
          │         │
          ▼         ▼
      [ Ollama ] [ Groq API ]
       Local       Fallback
          │         │
          └────┬────┘
               ▼
[ OpenSearch Document Update ]
               │
               ▼
[ SOC Analyst CLI Report ]
```

---

## 🔧 Technical Journey & Critical Fixes

The project evolved through several integration and architectural fixes:

### Hybrid Failover Scope
Resolved a scoping issue where the fallback mechanism was executing outside the triage loop. Local Ollama requests were placed inside strict exception handling so failures can seamlessly trigger the Groq fallback.

### Model Lifecycle Management
Replaced deprecated API usage such as `openai.ChatCompletion` and removed reliance on the decommissioned `llama3-8b-8192` model in favor of an active Groq serverless endpoint.

### Environment Configuration
Restructured `.env` loading across the `src/` modules to provide reliable configuration loading when the project is executed from different working directories.

### OpenSearch Schema Consistency
Standardized the `soc_triage` JSON structure so enriched alerts can be queried and updated consistently without causing unnecessary OpenSearch `noop` or update behavior.

---

## 📁 Project Structure

```text
soc-ai-project/
├── data/
│   └── threat_cache.db          # SQLite threat intelligence cache
│
├── scripts/
│   └── view_reports.py          # CLI viewer for enriched SIEM alerts
│
├── src/
│   ├── .env                     # Local configuration and credentials
│   ├── enrichment.py            # Main enrichment pipeline
│   └── triage.py                # Ollama/Groq AI inference handling
│
├── tests/
│   └── inject_test_alert.py     # Test alert injection utility
│
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

> **Security note:** Do not commit `src/.env`, API keys, passwords, or other secrets to Git. Add sensitive configuration files to `.gitignore`.

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- OpenSearch cluster / Wazuh Indexer
- Ollama
- `gemma:2b` model
- Groq API key

---

### 1. Clone the Repository

```bash
git clone https://github.com/BlueSilverX4/soc-ai-project.git
cd soc-ai-project
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create or edit:

```text
src/.env
```

Example configuration:

```env
OPENSEARCH_HOST=https://localhost:9200
OPENSEARCH_USER=admin
OPENSEARCH_PASSWORD=your_password
GROQ_API_KEY=gsk_your_groq_api_key_here
OLLAMA_HOST=http://localhost:11434
```

Replace the placeholder values with your local configuration.

---

## 🤖 Ollama Setup

Make sure Ollama is installed and running locally, then pull the required model:

```bash
ollama pull gemma:2b
```

Verify the model:

```bash
ollama list
```

---

## 🧪 Usage

### 1. Inject a Test Alert

Inject a sample high-risk SSH external-access alert into OpenSearch:

```bash
python3 tests/inject_test_alert.py
```

### 2. Run the Enrichment Pipeline

Process Wazuh alerts, perform threat intelligence enrichment, calculate risk scores, and generate AI triage reports:

```bash
python3 src/enrichment.py
```

### 3. View Enriched Incident Reports

Display the latest SOC triage results:

```bash
python3 scripts/view_reports.py
```

---

## 📊 Example SOC Incident Report

```text
==========================================================================
                    SOC INCIDENT REPORT
==========================================================================

Alert ID        : jtDO6p8Bmzk7lqBO4CuB
Timestamp       : 2026-08-10T08:34:14.187965+00:00
Agent           : kali-lab-endpoint (192.168.1.50)
Rule ID         : 5710 (Level 10) - SSHD attempt from high-risk IP

--------------------------------------------------------------------------
NETWORK CONTEXT & THREAT INTEL
--------------------------------------------------------------------------

Source IP       : 185.220.101.5 (Public/External)
Risk Score      : 50.0 / 100

--------------------------------------------------------------------------
AI TRIAGE REPORT
Generated via Groq / llama-3.1-8b-instant
--------------------------------------------------------------------------

INCIDENT SUMMARY

An SSHD attempt was detected from a high-risk external IP address
(185.220.101.5) targeting kali-lab-endpoint (192.168.1.50).
The Wazuh severity level is 10.

RECOMMENDED ACTION

1. Immediate Containment:
   Block source IP 185.220.101.5 at the firewall or host level.

2. Investigation:
   Review SSH authentication logs on the target host for successful
   logins.

==========================================================================
```

---

## 🔄 Pipeline Summary

```text
Wazuh
  │
  ▼
OpenSearch
  │
  ▼
Threat Intelligence
  │
  ▼
SQLite Cache
  │
  ▼
Risk Scoring
  │
  ▼
Local Ollama AI
  │
  ├── Success ───────► SOC Triage
  │
  └── Failure/Timeout
           │
           ▼
        Groq API
           │
           ▼
       SOC Triage
           │
           ▼
     OpenSearch Update
           │
           ▼
      Analyst Report
```

---

## 🛡️ Security Considerations

- Keep API keys and passwords outside source control.
- Never publish real credentials in the README.
- Avoid committing `.env` files containing secrets.
- Use test IP addresses and sanitized alert data when publishing screenshots or reports.
- Review firewall containment recommendations before applying them to production systems.

---

## 📌 Project Status

The pipeline currently documents a working workflow for:

- Wazuh alert ingestion
- OpenSearch enrichment
- Threat intelligence lookup and caching
- Risk scoring
- Local Ollama inference
- Groq AI failover
- SOC triage generation
- CLI incident reporting

