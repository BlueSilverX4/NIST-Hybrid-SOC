# 🔵 NIST-Hybrid-SOC

A unified cybersecurity engineering lab integrating **NIST Framework modules** and the **Hybrid Operations Suite**.  
This repository showcases hands-on SOC pipelines, detection engineering projects, threat hunting exercises, and operational resilience labs built by **BlueSilverX4**.

---

## 📘 Overview

This repo is designed as a **portfolio-grade SOC engineering showcase**, demonstrating real-world defensive operations across:

- **NIST CSF Alignment:** Identify, Protect, Detect, Respond, and Recover
- **Hybrid SOC Architecture:** Bare-metal telemetry + containerized/orchestrated labs
- **Threat Hunting & Log Analysis**
- **Incident Simulation & Automated Containment**
- **Dashboarding, Observability & Forensics**

Modules are built and tested inside a hybrid defensive lab using **Zeek**, **Snort**, **Wazuh**, **Grafana Alloy**, **Loki**, **Grafana**, **Elastic/OpenSearch**, **Prometheus**, and custom automation tooling.

---

## 📂 Project Index

A complete index of NIST-aligned and Hybrid SOC modules in this repository.

### 🔹 NIST Framework — Identify
- **Project-Transcode-WaveMonitor** — Asset/telemetry discovery and monitoring groundwork.
- **Real-Time IDS Flow Visualizer** — Network flow visibility and baseline traffic inspection.

### 🔹 NIST Framework — Protect
- **Protect Suite** — Defensive hardening, configuration baselines, and access/control modules.

### 🔹 NIST Framework — Detect
- **Email Security Analyst (Proton AI Analyst)** (`NIST_Framework/Detect/email_security_analyst`) — Local `.eml` parsing, header/auth inspection, heuristic phishing triage, and quarantine workflow.
- **Wazuh-Testing** — Multi-scenario detection validation (Nmap, Dirb, Hydra, SQLi) with alert breakdowns.
- **Operation Grid Shield** — Wazuh detection modules, Ansible containment playbooks, and dashboard evidence.
- **SOC Investigation Workbench** — Log collection and investigation workflows (including Alloy pipelines).
- **Automated Forensic Extraction** — Zeek logs, PCAPs, case studies, and triage captures.
- **Operation PhishShield** — Email ingestion pipeline, Alloy validation, and SIEM ingestion proof.
- **Project RAIL-BEAST** — Chaos simulation, Snort detection, Loki ingestion, and Prometheus metrics.
- **Volatile Mirage** — Web shell hunting, `auditd` triggers, persistence checks, and triage notes.
- **Snort3 IDS Automated Detection** — Snort3 rules, Lua configs, and alert pipelines.
- **Log Armor** — Authentication failure auditing, hardening, and SIEM visualization.
- **Hunting Web Shells** — SQLi/web traffic triage and host indicators.

### 🔹 NIST Framework — Respond
- **Discord-Bot** (`NIST_Framework/Respond/Discord-Bot`) — Alerting, incident modules, and SOC workflow orchestration.
- **sec-agent / soc-agent** (`NIST_Framework/Respond/sec-agent`) — AI-assisted SOC analysis agent with log parsers, Sigma/YARA generators, and `uv`/Python tests.
- **soc-ai-project** (`NIST_Framework/Respond/soc-ai-project`) — Threat enrichment, Wazuh connectivity checks, report viewers, and triage scripts.
- **Additional Respond Modules** — `BERSERK-IR`, `Ghost_In_Machine`, `MMBN_IRP_EXE`, `Project-Scilab-Firewall`, `Style_Change_Framework`, `digipolice-enrichment`, `operation-d-brigade`, and `project-chaosdramon`.

### 🔹 NIST Framework — Recover
- **Dynamic Threat-Response Firewall Engine** — Log-driven `iptables` (`DOCKER-USER`) containment and recovery workflow.
- **Data Remanence Forensics Lab** — Secure wiping, partition auditing, and memory/disk recovery validation.

### 🔹 Hybrid Operations Suite
- **Hardware Guardian Mini-SOC** — Modular SOC dashboard, Filebeat configs, sanitized logs, and resilience docs.
- **Operation Ironclad** — Attacker/defender telemetry, Zeek logs, log shippers, and SIEM proof.
- **Project PET Defender** — Wazuh deployment, Zeek anomaly checks, and DNS spike analysis.

---

## 📊 Evidence, Logs & Telemetry

- **Zeek Logs:** `conn`, `dns`, `http`, `kerberos`, `ssl`, `weird`, `x509`
- **IDS / Host Alerts:** Snort rules/Lua configs and Wazuh alert breakdowns
- **Metrics & Dashboards:** Prometheus, cAdvisor, Grafana Loki/Alloy streams, and dashboard exports
- **Honeypots & PCAPs:** Cowrie SSH telemetry and sanitized packet captures

---

## 🚀 BlueBuster Sync & Release Pipeline

Maintained with standardized repository hygiene across all modules:

- Enforced `kebab-case` / clean directory layout with regular tracked folders (no broken submodules)
- Per-project `.gitignore` rules excluding `.venv/`, `venv/`, `__pycache__/`, `.env`, and local DBs/logs
- Versioned releases (`v1.0.x`) with zipped artifacts and commit-based notes on the **Releases** tab

---

## 🛠 Technologies Used

- **Zeek** & **Snort**
- **Wazuh**
- **Grafana**, **Grafana Alloy**, **Loki**, **Prometheus**
- **Elastic / OpenSearch**
- **Cowrie Honeypot**
- **Python (`uv` / `venv`)**, **Docker / Compose**, **iptables**

---

## 👤 Author

**Brandon Lawrence Gregg (BlueSilverX4)**  
Defensive Security / SOC Operations • Detection Engineering • Pipeline Architecture  
Bronx, NY

> *“Defensive engineering is an art — build boldly.”*
