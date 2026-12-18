# 🛡️ sec-agent

> Automated Defensive Security & Log Triage Agent powered by Python and the Google Gemini API.

`sec-agent` is an automated Security Operations Center (SOC) assistant designed to triage security events, parse system and web-server authentication logs, and generate detection-engineering artifacts including **Sigma** and **YARA** rules aligned with the **NIST Cybersecurity Framework (CSF)**.

---

# 🏗️ Architecture & Component Overview

The core architecture combines structured Gemini tool declarations through the `google-genai` SDK with a deterministic Python function dispatcher.

The agent receives a security-analysis request, selects the appropriate defensive tool, executes the local parser or rule-generation function, and returns structured security outputs.

```text
                    ┌───────────────────────────┐
                    │     User Prompt / Query    │
                    └─────────────┬─────────────┘
                                  │
                                  ▼
                    ┌───────────────────────────┐
                    │   Gemini 2.5 Security      │
                    │          Agent             │
                    └─────────────┬─────────────┘
                                  │
                         Tool Call Dispatcher
                                  │
             ┌────────────────────┼────────────────────┐
             │                    │                    │
             ▼                    ▼                    ▼
    ┌────────────────┐   ┌────────────────┐   ┌────────────────────┐
    │ parse_auth_log │   │ parse_http_log │   │ Detection Engines  │
    │                │   │                │   │                    │
    │ Linux Auth     │   │ Web Vectors    │   │ Sigma + YARA        │
    └────────────────┘   └────────────────┘   └────────────────────┘
             │                    │                    │
             └────────────────────┼────────────────────┘
                                  ▼
                    ┌───────────────────────────┐
                    │ Structured Incident       │
                    │ Response & Rule Outputs   │
                    └───────────────────────────┘
```

---

# ⚡ Features & Capabilities

## 🔐 Authentication Log Triage

### `parse_auth_log`

Analyzes Linux `auth.log` data for indicators including:

* Failed root or administrator authentication attempts
* Brute-force source IP clusters
* Successful unauthorized login activity

The parser converts raw authentication telemetry into structured information suitable for further analysis by the security agent.

---

## 🌐 Web Application Vector Analysis

### `parse_http_log`

Analyzes Apache/Nginx HTTP access logs for suspicious request patterns, including:

* Path traversal attempts
* `/etc/passwd` access
* Local File Inclusion (LFI)
* SQL injection indicators
* `UNION SELECT`
* `' OR 1=1`

This provides the agent with a second telemetry source focused on web-based attack activity.

---

# 🧪 Automated Detection Engineering

The agent can generate defensive detection artifacts based on identified indicators.

## Sigma Rule Engine

### `generate_sigma_rule`

Dynamically generates YAML-based **Sigma detection rules** tailored to detected indicators such as:

* Malicious source IPs
* Targeted accounts
* Suspicious authentication activity

---

## YARA Rule Engine

### `generate_yara_rule`

Generates **YARA rule structures** using:

* Byte-string signatures
* SHA-256 hash conditions
* Suspicious artifact indicators

These outputs are intended to provide threat-hunting and endpoint-detection starting points.

---

# 🧪 Automated Testing

The project includes a `pytest` test suite covering:

* Log parser behavior
* Detection-tool outputs
* Rule-generation functionality
* Rule schema validity

Run the test suite with:

```bash
python -m pytest tests/test_tools.py -v
```

---

# 🚀 Quickstart

## Prerequisites

* Linux or macOS
* Python 3.13+
* Virtual environment
* Google Gemini API access

The project was tested on Kali Linux.

---

## 1. Clone the Repository

```bash
git clone https://github.com/BlueSilverX4/sec-agent.git
cd sec-agent
```

---

## 2. Create the Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure the API Key

Set the Gemini API key as an environment variable:

```bash
export GEMINI_API_KEY="your_api_key_here"
```

---

# 💻 Usage

## Run Unit Tests

Validate the parser and detection-engineering components:

```bash
python -m pytest tests/test_tools.py -v
```

---

## Execute the Main Agent

Start the security agent:

```bash
python main.py
```

The agent can then process supported security-analysis requests through its configured tool dispatcher.

---

# 📸 Portfolio Evidence

The repository contains screenshots documenting the major capabilities of the system.

| Artifact             | File                                     | Description                                  |
| -------------------- | ---------------------------------------- | -------------------------------------------- |
| **Incident Report**  | `screenshots/01_incident_report.png`     | Incident summary generated during log triage |
| **YARA Generation**  | `screenshots/02_generate_yara_rules.png` | Automated YARA rule construction             |
| **Sigma Generation** | `screenshots/03_generate_sigma.png`      | Automated Sigma rule generation              |
| **Unit Tests**       | `screenshots/04_pytest_results.png`      | Successful `pytest` execution                |

These artifacts provide visual verification of the agent's security-analysis and detection-engineering workflow.

---

# 📁 Repository Structure

```text
sec-agent/
├── artifacts/
│   ├── auth.log
│   └── access.log
│
├── functions/
│   ├── __init__.py
│   ├── generate_sigma_rule.py
│   ├── generate_yara_rule.py
│   ├── parse_auth_log.py
│   └── parse_http_log.py
│
├── screenshots/
│
├── tests/
│   └── test_tools.py
│
├── call_function.py
├── main.py
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

# 🔄 SOC Workflow

The overall workflow can be summarized as:

```text
Security Telemetry
       │
       ▼
 Gemini Security Agent
       │
       ▼
Tool Call Dispatcher
       │
       ├───────────────┐
       ▼               ▼
Auth Log Parser    HTTP Log Parser
       │               │
       └───────┬───────┘
               ▼
        Security Analysis
               │
        ┌──────┴──────┐
        ▼             ▼
   Sigma Rule     YARA Rule
   Generation     Generation
        │             │
        └──────┬──────┘
               ▼
      Actionable Detection
          Artifacts
```

---

# 🛡️ NIST CSF Alignment

`sec-agent` primarily supports the **Respond (RS)** function by helping transform security-event analysis into actionable response and detection-engineering outputs.

The project demonstrates:

* Security-event triage
* Incident analysis
* Automated response assistance
* Detection-rule generation
* Structured security outputs

The generated Sigma and YARA artifacts can then support downstream detection and threat-hunting workflows.

---

# 🧠 Skills Demonstrated

This project demonstrates practical experience with:

* Python security automation
* Google Gemini API integration
* Structured tool calling
* Function dispatching
* Linux authentication-log analysis
* HTTP log analysis
* Detection engineering
* Sigma
* YARA
* Pytest
* YAML-based security rules
* SOC automation
* Incident triage
* NIST CSF alignment

---

# 📜 License

Distributed under the **MIT License**. See `LICENSE` for details.
