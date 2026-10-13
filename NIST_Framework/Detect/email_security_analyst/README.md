# 🛡️ Proton AI Analyst — Email Security & Automated Quarantine

A Python-based Security Orchestration, Automation, and Response (SOAR) project designed to analyze email artifacts, inspect authentication headers and URLs, evaluate phishing indicators, generate structured threat assessments, and support controlled quarantine operations.

**Focus Areas:** Email Security · Phishing Detection · Threat Analysis · SOAR · Automated Quarantine · NIST CSF 2.0

---

## 🎯 Project Overview

Inspired by Security Operations Center (SOC) workflows and the challenges of analyzing email from privacy-focused platforms, **Proton AI Analyst** explores how local security automation can support phishing detection without requiring direct remote access to decrypted mailbox contents.

The project follows a modular architecture intended to connect email artifact ingestion, heuristic analysis, incident reporting, and containment into a repeatable defensive workflow.

### Core Capabilities

- **Local Email Analysis:** Parse `.eml` files and extract security-relevant headers, message content, and URLs.
- **Authentication Inspection:** Examine available SPF/DKIM authentication results and compare sender information with return-path data.
- **Heuristic Threat Detection:** Evaluate suspicious URLs, domain inconsistencies, and high-urgency social-engineering language.
- **Risk Assessment:** Produce a threat verdict, risk score, and recommended response based on configured detection logic.
- **Structured Incident Reporting:** Organize findings into JSON output suitable for downstream security tooling.
- **Quarantine Workflow:** Support the isolation of flagged email artifacts within a dedicated `quarantine/` directory.
- **Modular Integration:** Provide an architectural foundation for simulated ingestion and potential local mailbox integration.

> **Implementation scope:** Local `.eml` analysis is distinct from live mailbox monitoring. Proton Bridge, live IMAP ingestion, and real-time processing should be considered planned or integration-dependent capabilities until verified through the source code and execution evidence.

The project emphasizes **local analysis, explainable security decisions, repeatable testing, and controlled containment**.

---

## 🛡️ NIST Cybersecurity Framework 2.0 Alignment

The following mappings describe how the project's intended capabilities relate to selected NIST Cybersecurity Framework (CSF) 2.0 objectives. They represent project-level alignment, not certification or proof of complete implementation of the associated subcategories.

| NIST Function | Category / Subcategory | Security Objective | Project Alignment |
|---|---|---|---|
| **Detect (DE)** | DE.AE — Adverse Events | Analyze potential adverse events and associated indicators. | Evaluate email headers, authentication results, URLs, and suspicious message characteristics. |
| **Detect (DE)** | DE.CM — Continuous Monitoring | Monitor systems and activity for potentially adverse events. | Provide a foundation for repeated email inspection and ingestion. |
| **Protect (PR)** | PR.AT — Awareness and Training | Support personnel awareness of cybersecurity risks. | Surface phishing indicators that can support security education and analyst review. |
| **Respond (RS)** | RS.AN — Incident Analysis | Investigate and analyze security incidents. | Generate structured findings and risk assessments for review. |
| **Respond (RS)** | RS.MI — Incident Mitigation | Contain incidents and prevent further impact. | Support quarantine of flagged email artifacts, subject to implementation and validation. |

### 🔍 Detect Function — Email Security Analyst

**Module:** `NIST_Framework/Detect/email_security_analyst/`

- **Related subcategories:** DE.AE-01 and DE.CM-01, where applicable to the implemented detection and monitoring workflow.
- **Objective:** Analyze email artifacts for suspicious characteristics and produce structured findings.
- **Intended output:** SIEM-ready JSON containing a verdict, risk score, and relevant indicators.

**Operational value:** Demonstrates how an analyst-oriented detection component can transform raw email artifacts into structured information for investigation and escalation.

---

## 🏗️ Project Architecture

```text
proton-ai-analyst/
├── docs/                    # Portfolio documentation and notes
├── quarantine/              # Isolated email artifacts
├── samples/                 # Benign and suspicious test emails
├── screenshots/             # Execution evidence and captures
└── src/
    ├── parser.py            # MIME parsing and header extraction
    ├── analyzer.py          # Heuristic analysis and risk assessment
    ├── bridge_connector.py  # Mailbox integration entry point
    └── live_sim.py          # Simulated ingestion workflow
```

*This tree reflects the documented project layout. Verify filenames and directory names against the actual repository before publishing.*

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `parser.py` | Extract email headers and MIME content for analysis. |
| `analyzer.py` | Evaluate configured indicators, calculate a risk score, and produce a threat verdict. |
| `bridge_connector.py` | Provide an entry point for local mailbox integration. |
| `live_sim.py` | Simulate incoming email artifacts for repeatable testing. |
| `quarantine/` | Hold email files selected for isolation. |
| `samples/` | Supply test artifacts for validating detection and false-positive behavior. |
| `docs/` | Document architecture, testing procedures, and implementation decisions. |
| `screenshots/` | Preserve visual evidence of verified execution results. |

---

## ⚙️ Setup & Execution

### 1. Clone the repository

```bash
git clone https://github.com/BlueSilverX4/proton-ai-analyst.git
cd proton-ai-analyst
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

The current documented dependency is `python-dotenv`.

```bash
python -m pip install --upgrade pip
pip install python-dotenv
```

If the source code imports additional third-party packages, install those dependencies as well. A `requirements.txt` file is recommended to make future deployments reproducible.

### 4. Run the analysis engine

```bash
python3 src/analyzer.py
```

Use the project's sample email artifacts to exercise the analysis workflow. Confirm any required command-line arguments, input paths, environment variables, and expected output against the actual implementation.

### 5. Verify quarantine behavior

Before testing containment, confirm that the quarantine destination is scoped to the project and that the implementation handles existing filenames, file permissions, and failed file operations safely.

Do not assume that a quarantine action succeeded solely because the analyzer recommended it. Verify the resulting file path and record the execution evidence.

---

## 📊 Sample Incident Report

The following JSON is an **illustrative output example**, not a claim that this exact verdict, score, or containment result has been produced by a verified execution.

```json
{
  "agent_name": "Proton-AI-Security-Analyst",
  "target_file": "phish_sample_01.eml",
  "verdict": "MALICIOUS",
  "risk_score": 100,
  "recommended_action": "QUARANTINE",
  "containment_status": "EXAMPLE_ONLY_NOT_VERIFIED",
  "nist_framework_alignment": [
    "DE.AE-01",
    "DE.CM-01",
    "PR.AT-01",
    "RS.AN-03",
    "RS.MI-01"
  ],
  "indicators_of_compromise": [
    "Suspicious email authentication results",
    "Potential sender and return-path inconsistency",
    "High-urgency social-engineering language",
    "Potential credential-harvesting URL"
  ]
}
```

### Example Detection Indicators

- **Authentication anomalies:** SPF/DKIM results that warrant further investigation.
- **Sender inconsistencies:** Differences between the visible sender and return-path information.
- **Social engineering:** Language designed to create urgency or pressure a recipient into acting.
- **Suspicious URLs:** Links that may lead to credential-harvesting or malicious destinations.
- **Containment decisions:** Recommendations based on the combined risk assessment.

**Analyst consideration:** No single indicator proves that an email is malicious. Authentication failures can occur in legitimate email, and sender differences may be expected in forwarding or third-party delivery systems. Findings should be evaluated in context before taking consequential action.

A risk score is meaningful only when its scoring logic, contributing indicators, and limitations are documented.

---

## 🔍 Validation & Evidence

A credible SOC portfolio demonstration should show not only the intended architecture but also what happens when the software encounters different inputs.

Use the following checklist to document repeatable tests:

- [ ] Analyze a known phishing test sample.
- [ ] Analyze a benign email to check for false positives.
- [ ] Evaluate an email with SPF/DKIM authentication failures.
- [ ] Test suspicious URLs and sender inconsistencies.
- [ ] Verify the generated verdict, risk score, and supporting indicators.
- [ ] Verify that quarantine moves the intended file to the expected destination.
- [ ] Confirm that the original file is handled according to the documented containment policy.
- [ ] Test malformed or unsupported email files.
- [ ] Verify behavior when files are missing, unreadable, or already present in quarantine.
- [ ] Capture screenshots and representative terminal output.
- [ ] Document known limitations and any integration features that remain incomplete.

Store relevant screenshots and sanitized test results in `screenshots/` and `docs/`.

Distinguish **implemented functionality, simulated behavior, and planned enhancements** so reviewers can evaluate the project accurately.

---

## 🔐 Safe Testing Practices

- Use synthetic, sanitized, or otherwise authorized email samples.
- Never commit mailbox credentials, API keys, access tokens, or private email content.
- Treat extracted URLs and attachments as potentially malicious.
- Do not open suspicious links or execute attachments on the host system.
- Keep file operations scoped to the intended project directory.
- Avoid destructive or irreversible actions without appropriate safeguards.
- Test with benign samples to evaluate false positives as well as malicious samples to evaluate detection behavior.
- Review automated findings before relying on them for consequential security decisions.
- Record containment results separately from recommended actions.

---

## 🚀 Project Objectives & Future Enhancements

Proton AI Analyst explores how a modular Python security agent can connect **email artifact parsing, heuristic threat detection, structured incident reporting, and controlled quarantine** into a repeatable defensive workflow.

Potential enhancements, subject to implementation and testing, include:

- **Reproducible testing:** Add a test suite for MIME parsing, detection logic, and quarantine operations.
- **Dependency management:** Maintain a `requirements.txt` file for consistent setup.
- **Improved risk transparency:** Document scoring weights, thresholds, and reasons behind each verdict.
- **SIEM integration:** Validate JSON output against a downstream ingestion pipeline.
- **Mailbox integration:** Implement and test local IMAP or Proton Bridge ingestion where supported.
- **Operational safeguards:** Add audit logging, error handling, and explicit containment verification.
- **Portfolio evidence:** Publish sanitized screenshots and test results demonstrating actual execution.

These enhancements are proposed development directions, not claims of existing functionality.

---

## 👨‍💻 Author

**Brandon Lawrence Gregg**

- **GitHub:** [BlueSilverX4](https://github.com/BlueSilverX4)
- **Repository:** [Proton AI Analyst](https://github.com/BlueSilverX4/proton-ai-analyst)

*Developed as part of a hands-on defensive cybersecurity and security automation homelab portfolio, with an emphasis on SOC workflows, threat analysis, and practical incident response.*
