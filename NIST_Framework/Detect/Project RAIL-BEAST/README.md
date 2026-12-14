🦾 Project RAIL-BEAST // Dual-Pipeline Blue Team Monitoring Console

«A unified defensive monitoring architecture combining Network Intrusion Detection System (NIDS) telemetry with real-time infrastructure observability.»

Project RAIL-BEAST is a dual-pipeline Blue Team monitoring environment built around Grafana Alloy, Loki, Prometheus, and Grafana.

The architecture integrates high-fidelity network intrusion detection telemetry from Snort with infrastructure performance metrics collected through cAdvisor.

By combining security event monitoring and container resource observability, RAIL-BEAST provides a centralized operational view of network threats, container activity, and system performance.

---

📐 Architecture Overview

RAIL-BEAST operates through two independent telemetry pipelines that converge at a unified Grafana visualization layer.

Pipeline 01 — Network Security Telemetry

Objective: Centralize and visualize Snort NIDS detection events.

Component| Function
Snort NIDS| Generates network intrusion detection alerts.
Grafana Alloy| Monitors and collects local Snort alert logs.
Loki| Receives, stores, and indexes structured log streams.
Grafana| Visualizes intrusion events and security telemetry.

Telemetry Source: "snort_logs/alert_fast.txt"

Pipeline 02 — Infrastructure Observability

Objective: Monitor Docker container resource consumption and infrastructure performance.

Component| Function
cAdvisor| Collects container resource utilization metrics.
Prometheus| Scrapes, stores, and queries numerical time-series metrics.
Grafana| Visualizes infrastructure health and performance indicators.

Telemetry Source: Docker container runtime metrics.

Unified Visualization Layer

Both pipelines feed into Grafana, providing a consolidated monitoring interface for:

- Network intrusion detection events.
- Container resource utilization.
- Infrastructure performance trends.
- Operational visibility across monitored services.

---

🔄 Telemetry Architecture

             PIPELINE 01
          NETWORK SECURITY
                  |
                  v
             Snort NIDS
                  |
                  v
          alert_fast.txt
                  |
                  v
           Grafana Alloy
                  |
                  v
                Loki
                  |
                  |
                  v
          +---------------+
          |    Grafana    |
          |               |
          | Unified SOC   |
          |  Dashboard    |
          |               |
          +---------------+
                  ^
                  |
                  |
             Prometheus
                  ^
                  |
                  |
              cAdvisor
                  ^
                  |
                  |
          Docker Containers

          PIPELINE 02
       INFRASTRUCTURE METRICS

---

📁 Repository Structure

Project RAIL-BEAST/
│
├── docker-compose.yml
│   └── Multi-container service orchestration
│
├── alloy-host-config.alloy
│   └── Grafana Alloy log collection and routing configuration
│
├── prometheus.yml
│   └── Prometheus scrape and target configuration
│
├── snort_logs/
│   └── alert_fast.txt
│       └── Active Snort NIDS alert telemetry
│
├── snort_rules/
│   └── local.rules
│       └── Custom network intrusion detection signatures
│
├── screenshots/
│   └── Dashboard screenshots and operational verification evidence
│
└── backup_pre_hybrid/
    └── Previous baseline configurations

---

🧰 Technical Skills Demonstrated

Network Security Monitoring

- Snort NIDS deployment and alert monitoring.
- Custom intrusion detection rule management.
- Network security event collection and analysis.
- Centralized security log visualization.

Security Telemetry Engineering

- Grafana Alloy log collection and processing.
- Loki log aggregation and LogQL querying.
- Structured telemetry ingestion workflows.
- Log pipeline configuration and troubleshooting.

Infrastructure Observability

- Docker container monitoring.
- cAdvisor resource metric collection.
- Prometheus scraping and time-series monitoring.
- Grafana dashboard development.

Linux & Container Engineering

- Docker Compose service orchestration.
- Linux host-level log integration.
- Containerized monitoring infrastructure.
- Configuration management and troubleshooting.

---

🎯 Project Objectives & Outcomes

RAIL-BEAST demonstrates how separate monitoring pipelines can be integrated into a unified defensive operations console.

The project focuses on:

1. Security Visibility: Centralizing Snort intrusion detection alerts.
2. Infrastructure Awareness: Monitoring container resource utilization.
3. Telemetry Integration: Connecting Alloy, Loki, and Prometheus to Grafana.
4. Operational Observability: Providing security and infrastructure visibility through a unified dashboard.
5. Modular Architecture: Maintaining independent telemetry pipelines for easier troubleshooting and expansion.

---

🛡️ NIST Cybersecurity Framework (CSF) 2.0 Alignment

NIST Function| Alignment| Implementation
Identify (ID)| Asset and Infrastructure Visibility| Monitoring Docker containers and their operational metrics.
Protect (PR)| Defensive Monitoring Infrastructure| Maintaining the monitoring environment and custom Snort detection rules.
Detect (DE)| Security Event Detection| Collecting and visualizing Snort NIDS alerts through Alloy and Loki.
Respond (RS)| Incident Investigation Support| Providing centralized security telemetry to support alert triage and investigation.
Recover (RC)| Operational Monitoring Support| Observing infrastructure performance during and after operational disruptions.

Framework Scope: These mappings describe supporting capabilities. Dashboard visibility alone does not establish complete implementation of each NIST CSF outcome. Governance (GV) is not claimed unless documented through the project's policies, responsibilities, and risk-management practices.

---

⚙️ Core Technology Stack

Technology| Primary Role
Snort| Network Intrusion Detection
Grafana Alloy| Log Collection and Processing
Loki| Log Aggregation
Prometheus| Metrics Collection and Storage
cAdvisor| Container Resource Monitoring
Grafana| Unified Visualization
Docker Compose| Container Orchestration
LogQL / PromQL| Telemetry Query Languages

---

⚠️ Operational Scope & Safety

- Snort detection rules should be tested against authorized network traffic.
- Docker socket access should be restricted to trusted monitoring components.
- Host log directories should use appropriate filesystem permissions.
- Monitoring dashboards should not expose sensitive operational information publicly.
- Backup configurations should be reviewed before restoring or replacing active configurations.

---

🚀 Future Development Opportunities

- Add Wazuh endpoint telemetry for host-level security visibility.
- Integrate Zeek for deeper network protocol analysis.
- Develop Grafana alerting rules for high-priority intrusion events.
- Correlate security alerts with infrastructure performance anomalies.
- Introduce automated incident notification workflows.

---

Project: RAIL-BEAST
Architecture: Dual-Pipeline Blue Team Monitoring
Focus: NIDS · SIEM Telemetry · Infrastructure Observability
Core Stack: Snort · Grafana Alloy · Loki · Prometheus · cAdvisor · Grafana
Deployment: Docker Compose
