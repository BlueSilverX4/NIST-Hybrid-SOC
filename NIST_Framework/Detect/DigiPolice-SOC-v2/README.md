# 🛡️ DigiPolice-SOC v2

> **Enterprise-inspired Security Operations Center (SOC) laboratory built on Kali Purple using Wazuh, Grafana, Grafana Alloy, Loki, and Zeek.**

DigiPolice-SOC v2 is a lightweight, portfolio-ready SOC laboratory designed to simulate enterprise security monitoring while remaining practical on modest hardware.

The environment brings together endpoint security, SIEM operations, log aggregation, network monitoring, visualization, threat hunting, detection engineering, and incident investigation into a unified Blue Team workflow.

---

## 📋 Overview

DigiPolice-SOC v2 demonstrates practical Blue Team operations including:

- Security Information and Event Management (SIEM)
- Endpoint Detection and Response (EDR)
- Threat Hunting
- Log Aggregation
- Authentication Monitoring
- Privilege Escalation Detection
- Security Visualization
- Incident Investigation
- MITRE ATT&CK Mapping
- Detection Engineering

## 🎯 Project Goals

- Build a production-style SOC laboratory
- Develop hands-on enterprise SIEM experience
- Practice threat-hunting techniques
- Demonstrate repeatable Blue Team workflows
- Develop reusable Grafana dashboards
- Build and validate security detections
- Maintain professional cybersecurity documentation
- Create a portfolio-ready SOC environment

## 🧰 Technology Stack

| Component | Purpose |
|---|---|
| **Kali Purple** | Security operating system and SOC host |
| **Wazuh** | SIEM / HIDS / endpoint security |
| **Wazuh Indexer** | Security data storage and indexing |
| **Wazuh Dashboard** | SIEM investigation interface |
| **Grafana** | Security visualization and dashboards |
| **Loki** | Centralized log aggregation and storage |
| **Grafana Alloy** | Log collection and telemetry pipeline |
| **Zeek** | Network Security Monitoring |
| **Docker** | Initial deployment and testing |
| **Git / GitHub** | Version control and project management |

## 🏗️ Architecture

```text
                         DigiPolice SOC v2
                                │
                         ┌──────▼──────┐
                         │ Kali Purple │
                         └──────┬──────┘
                                │
                  ┌─────────────┴─────────────┐
                  │                           │
                  ▼                           ▼
          Zeek Network Logs          Wazuh Security Alerts
                  │                           │
                  └─────────────┬─────────────┘
                                │
                                ▼
                     Grafana Alloy Pipeline
                                │
                                ▼
                         Loki Storage
                                │
                                ▼
                       Grafana Dashboards
                                │
                                ▼
                    Threat Hunting & Analysis
```

## 📁 Repository Structure

```text
DigiPolice-SOC-v2/
├── assets/
│   ├── diagrams/
│   └── logo/
├── configs/
│   └── alloy/
├── docs/
├── logs/
├── rules/
├── decoders/
├── scripts/
├── sigma/
├── grafana/
├── screenshots/
│   ├── 01-deployment/
│   ├── 02-dashboard/
│   ├── 03-agents/
│   ├── 04-alerts/
│   ├── 05-threat-hunting/
│   ├── 06-mitre/
│   ├── 07-grafana/
│   ├── 08-osint/
│   ├── 09-detections/
│   └── 10-final/
├── wazuh-docker/
├── BUILD-JOURNAL.md
├── CHANGELOG.md
└── README.md
```

# 🚀 Deployment Journey

## Initial Docker Deployment

The project began by evaluating the official Wazuh Docker deployment approach.

- ✅ Official Wazuh Docker repository cloned
- ✅ Docker Engine verified
- ✅ Docker Compose validated
- ✅ Repository structure inspected

## Hardware Constraints

The deployment host uses:

- **AMD E2-1800 APU**
- **2 CPU cores**
- **Limited RAM**

During testing, several Docker images required **x86-64-v2 CPU instructions** that were not supported by the hardware.

To maintain stability and compatibility, the deployment transitioned to **native Wazuh services**.

## ✅ Current Environment

| Component | Status |
|---|---|
| Wazuh Manager | ✅ Operational |
| Wazuh Indexer | ✅ Operational |
| Wazuh Dashboard | ✅ Operational |
| Grafana | ✅ Operational |
| Loki | ✅ Operational |
| Grafana Alloy | ✅ Operational |
| Zeek | ✅ Operational |
| Local Kali Agent | ✅ Connected |

# 🛡️ Wazuh Deployment

Wazuh serves as the primary **SIEM and endpoint-security platform**.

Capabilities demonstrated include:

- Endpoint Monitoring
- Log Collection
- Rule Correlation
- File Integrity Monitoring
- Security Configuration Assessment
- Agent Management
- MITRE ATT&CK Mapping

# 📊 Grafana + Loki + Alloy Integration

Grafana provides centralized visualization for collected security telemetry.

Grafana Alloy collects:

- Wazuh Alerts
- Zeek Logs
- Linux System Logs

Collected telemetry is forwarded into **Loki**, where Grafana dashboards provide centralized visualization and investigation.

```text
Wazuh Alerts ─────┐
                  │
Zeek Logs ────────┼──► Grafana Alloy ───► Loki ───► Grafana
                  │
Linux Logs ───────┘
```

# 🔎 Threat Hunting

Current investigations include:

- Authentication Monitoring
- PAM Events
- `sudo` Activity
- Root User Activity
- Privileged Commands
- Authentication Timelines
- Session Monitoring
- Interactive Investigation

### Example Wazuh Detection

```text
Rule ID:
5402

Description:
Successful sudo to ROOT executed

Source:
Linux Authentication Logs

Category:
Privilege Escalation
```

# ⚙️ Detection Engineering

DigiPolice-SOC v2 uses both **Wazuh native rules** and **Sigma detection logic**.

```text
Security Event
      │
      ▼
Log Collection
      │
      ▼
Decoder / Parsing
      │
      ▼
Detection Rule
      │
      ▼
Alert Generation
      │
      ▼
Visualization
      │
      ▼
Investigation
      │
      ▼
Validation & Documentation
```

## Wazuh Custom Detection Rules

### Example Detection

```text
Rule ID:
100001

Name:
DigiPolice: Privileged Root Command Execution

Severity:
Level 7

Purpose:
Detect privileged commands executed through sudo resulting in root access.
```

### Detection Flow

```text
Linux Authentication Logs
          ↓
Wazuh Decoder
          ↓
Custom Detection Rule
          ↓
Wazuh Alert Generation
          ↓
alerts.json
          ↓
Grafana Visualization
          ↓
Investigation
```

### MITRE ATT&CK Mapping

**T1548.003 — Abuse Elevation Control Mechanism: Sudo and Sudo Caching**

## 📐 Sigma Detection Rules

Sigma rules provide portable, vendor-neutral detection logic.

Rules are stored in:

```text
sigma/
```

Current detection:

```text
digipolice-privileged-root-command.yml
```

### Detection Objective

Detect privileged root command execution through Linux `sudo` activity.

### Example Logic

```yaml
selection:
    Command|contains: "/"
    User: root

condition:
    selection
```

The detection logic can be adapted to:

- Wazuh
- Elastic Security
- Splunk
- Microsoft Sentinel
- Other SIEM platforms

## 🧪 Detection Validation

Validation process:

1. Execute a monitored privileged command.
2. Generate the Linux authentication event.
3. Confirm the Wazuh rule match.
4. Verify alert creation.
5. Review event details.
6. Visualize activity in Grafana.
7. Document the investigation.

Validation evidence:

- ✅ Wazuh alerts generated
- ✅ Custom rule triggered
- ✅ Sigma rule created
- ✅ Grafana investigation panels validated
- ✅ Screenshots collected

# 📦 Version 1.0 — Release Candidate

Added:

- Custom Wazuh detection engineering
- Sigma detection rule integration
- Privileged root command detection
- SOC health-check automation
- Updated project documentation
- Finalized threat-hunting workflow
- Validation screenshots

**Status: Release Candidate**

# 🔬 Investigation Workflow

```text
1. Security event detected by Wazuh
                 ↓
2. Alert reviewed in Wazuh Dashboard
                 ↓
3. Raw log validated
                 ↓
4. Event correlated using Loki
                 ↓
5. Activity visualized in Grafana
                 ↓
6. Findings documented
```

# 📈 Grafana Dashboards

Custom dashboards cover:

- Successful Authentication Events
- Session Closed Events
- Successful `sudo` Activity
- Privileged Commands Executed
- Authentication Timeline
- Authentication Event Log
- Root Activity
- Privilege Escalation Events
- Executed Commands
- Root User Timeline
- Root Command History
- Authentication + `sudo` Correlation
- Interactive Investigation

Each dashboard includes supporting validation material such as screenshots, CSV exports, log exports, and validation testing.

# 🌐 Zeek Network Monitoring

**Zeek** provides network visibility alongside Wazuh endpoint monitoring.

Collected telemetry includes:

- Connection Logs
- DNS Activity
- SSL Sessions
- HTTP Requests
- QUIC Traffic
- Statistics
- Network Telemetry

Zeek logs are collected through Grafana Alloy and forwarded into Loki for centralized investigation.

This provides both **endpoint visibility through Wazuh** and **network visibility through Zeek**.

# 🟦 Blue Team Capabilities

- SIEM Operations
- Endpoint Detection
- Threat Hunting
- Log Aggregation
- Authentication Monitoring
- Privilege Escalation Detection
- Incident Investigation
- Dashboard Development
- MITRE ATT&CK Mapping
- Security Visualization
- Detection Engineering
- Sigma Detection Logic

# ✅ Project Validation

The environment has been validated through:

- ✅ Wazuh alert generation
- ✅ Local agent registration
- ✅ Authentication monitoring
- ✅ `sudo` detection
- ✅ Grafana dashboard visualization
- ✅ Loki log ingestion
- ✅ Alloy log collection
- ✅ CSV exports
- ✅ Dashboard screenshots

# 📸 Screenshots

```text
screenshots/

01-deployment
02-dashboard
03-agents
04-alerts
05-threat-hunting
06-mitre
07-grafana
08-osint
09-detections
10-final
```

Each section documents a different phase of deployment, investigation, detection engineering, or validation.

# 🩺 SOC Health Monitoring

The automated health-check script validates platform availability and basic system health.

It monitors:

- Wazuh Manager status
- Wazuh Indexer status
- Wazuh Dashboard status
- Grafana status
- Loki status
- Grafana Alloy status
- Zeek status
- Disk utilization
- Memory utilization
- CPU load
- Recent security alerts

Example:

```bash
./scripts/health-check.sh
```

# 🔮 Future Improvements

Planned enhancements include:

- Sigma Rule Integration
- Windows Endpoint Monitoring
- Sysmon Integration
- Suricata Integration
- Automated Alerting
- Detection Engineering Expansion
- OSINT Dashboards
- Incident Response Playbooks
- SOAR Automation
- Multi-host Monitoring

# 🧠 Lessons Learned

This project provided practical experience in:

- Enterprise-style SIEM deployment
- Troubleshooting security services
- Log pipeline engineering
- Dashboard development
- Threat-hunting workflows
- Security event analysis
- Linux administration
- Infrastructure troubleshooting
- Detection engineering
- Security documentation

A major lesson was learning to adapt enterprise-style security architecture to real hardware limitations while maintaining a functional and repeatable SOC workflow.

# 🙏 Acknowledgements

This project builds upon:

- Wazuh
- Grafana
- Grafana Alloy
- Loki
- Zeek
- Kali Purple

# 📄 License

This repository is intended for **educational, research, and cybersecurity portfolio purposes**.
