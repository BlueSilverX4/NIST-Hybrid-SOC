🐾🛡️ Project PET-Defender: Decoupled SIEM & Network Detection Lab

«A resource-optimized, bare-metal Security Information and Event Management (SIEM) and Network Security Monitoring (NSM) laboratory integrating Wazuh, Grafana Alloy, Loki, and Zeek.»

Project PET-Defender is a manually engineered defensive security environment designed to demonstrate enterprise-style security monitoring on resource-constrained hardware.

Built on bare-metal Kali Purple, the architecture uses a decoupled deployment model to independently provision and manage the Wazuh Security Platform while integrating a separate network telemetry pipeline powered by Zeek, Grafana Alloy, and Loki.

The project emphasizes practical Linux systems engineering, SIEM administration, service optimization, network visibility, and continuous security telemetry collection.

---

🏗️ Architecture & Component Flow

Due to hardware limitations, the environment avoids relying on resource-intensive, monolithic deployment workflows.

Instead, individual components are manually provisioned, configured, and optimized to operate within the available system resources.

Core Architecture

Component| Primary Function| Operational Role
Zeek| Network Security Monitoring| Passively captures and analyzes network activity, generating protocol-specific logs.
Grafana Alloy| Telemetry Collection| Discovers, collects, and forwards Zeek log files.
Grafana Loki| Log Aggregation| Stores and indexes log streams using structured labels.
Wazuh Indexer| Security Data Storage| Stores and indexes Wazuh security events.
Wazuh Manager| Security Analysis| Performs endpoint security analysis, rule evaluation, and alert generation.
Wazuh Dashboard| Security Visualization| Provides an interface for investigating Wazuh alerts and security events.

Telemetry Architecture

The laboratory operates two complementary monitoring pipelines.

Pipeline 01 — Host Security Monitoring

       Wazuh Security Platform
                  |
          +-------+-------+
          |       |       |
          v       v       v
       Manager Indexer Dashboard
          |       |
          v       v
      Security   Event
      Analysis   Storage

Pipeline 02 — Network Security Monitoring

          Network Interface
                  |
                  v
             Zeek Sensor
                  |
                  v
          /opt/zeek/logs/current/
                  |
                  v
            Grafana Alloy
                  |
                  v
             Grafana Loki
               (Port 3100)
                  |
                  v
        Centralized Log Analysis
                  |
                  v
          Grafana Visualization

Together, these pipelines provide complementary visibility into host security events and network-level activity.

---

🛠️ Deployment Log & Hardware Troubleshooting

Deploying enterprise-oriented SIEM components on resource-constrained bare-metal hardware required hands-on Linux administration, service engineering, and performance optimization.

The following challenges document the primary engineering problems encountered and their resolutions.

1. Bypassing Hardware Minimum Enforcement

Symptom:

The installation workflow halted after reporting:

ERROR: Your system does not meet the recommended minimum
hardware requirements of 4Gb of RAM and 2 CPU cores.

Root Cause:

The automated installation workflow enforced its recommended hardware baseline, making the default deployment unsuitable for the laboratory's available resources.

Resolution:

Implemented a manually decoupled installation workflow to provision the Wazuh components independently.

Additional resource optimization included:

- Configuring a restricted Java Virtual Machine (JVM) heap allocation.
- Limiting the Wazuh Indexer heap to approximately 1 GB.
- Separating service initialization and troubleshooting.
- Avoiding unnecessary deployment overhead from monolithic installation workflows.

This approach allowed the individual components to be managed independently within the available hardware constraints.

2. Mitigating Systemd Initialization Timeouts

Symptom:

Services failed during startup with systemd timeout errors:

result 'timeout'

The failures occurred after approximately 90 seconds.

Root Cause:

The limited CPU resources increased initialization time for Java-based services and Wazuh Manager rule loading.

The default systemd startup timeout was insufficient for the laboratory's hardware.

Resolution:

Created native systemd drop-in overrides to extend the permitted startup duration.

Wazuh Indexer — 10-minute startup allowance

sudo mkdir -p /etc/systemd/system/wazuh-indexer.service.d

printf '[Service]\nTimeoutStartSec=600\n' | \
sudo tee /etc/systemd/system/wazuh-indexer.service.d/override.conf

Wazuh Manager — 5-minute startup allowance

sudo mkdir -p /etc/systemd/system/wazuh-manager.service.d

printf '[Service]\nTimeoutStartSec=300\n' | \
sudo tee /etc/systemd/system/wazuh-manager.service.d/override.conf

Reload systemd and restart services

sudo systemctl daemon-reload

sudo systemctl restart wazuh-indexer

sudo systemctl restart wazuh-manager

This provided additional initialization time without requiring modifications to the original service unit files.

---

🔌 Observability & Network Telemetry Pipeline

Following the deployment of the host security platform, an independent network monitoring pipeline was established to collect and analyze Zeek-generated telemetry.

1. Zeek Network Telemetry

Zeek operates as a passive network monitoring sensor, generating structured protocol-specific logs from observed network traffic.

The primary telemetry directory is:

/opt/zeek/logs/current/

Relevant log sources include:

Log File| Monitoring Purpose
"conn.log"| Network connection metadata and traffic patterns.
"dns.log"| DNS queries, responses, and resolution activity.
"http.log"| HTTP transaction metadata.
"ssl.log"| TLS connection and certificate metadata, depending on Zeek version and configuration.
"notice.log"| Zeek-generated notices and suspicious activity indicators.

These logs provide the raw network telemetry used by the downstream observability pipeline.

2. Grafana Alloy Pipeline Ingestion

Grafana Alloy was deployed as the log collection agent responsible for monitoring Zeek's log directory and forwarding selected telemetry to a local Loki instance.

Loki Endpoint:

http://localhost:3100

During initial deployment, Alloy encountered filesystem permission errors when accessing Zeek-generated logs.

Resolution:

Aligned Linux group membership and directory traversal permissions to allow the Alloy service account to access the required telemetry.

# Add Alloy to the Zeek group
sudo usermod -aG zeek alloy

# Allow directory traversal
sudo chmod 755 /opt/zeek/logs/current/

The Alloy service must be restarted after group membership changes to acquire the updated permissions.

Operational consideration: Directory traversal permissions alone do not grant read access to the log files. File ownership, group permissions, and appropriate ACLs must also be verified.

3. Log Ingestion Configuration

The following illustrates a simplified Grafana Alloy configuration for collecting selected Zeek logs and assigning meaningful stream labels.

File: "config.alloy"

// Discover selected Zeek network telemetry files.

local.file_match "zeek_logs" {
  path_targets = [
    {
      "__path__" = "/opt/zeek/logs/current/dns.log",
      "log_type" = "dns",
    },
    {
      "__path__" = "/opt/zeek/logs/current/conn.log",
      "log_type" = "conn",
    },
  ]
}

// Collect and forward Zeek log entries.

loki.source.file "zeek_ingest" {
  targets    = local.file_match.zeek_logs.targets
  forward_to = [loki.write.local_loki.receiver]
}

// Forward collected logs to local Loki.

loki.write "local_loki" {
  endpoint {
    url = "http://localhost:3100/loki/api/v1/push"
  }
}

This example assigns the "log_type" label through the file discovery targets, allowing DNS and connection telemetry to be queried independently.

Additional Zeek log sources can be added as the monitoring environment expands.

---

📈 Threat Detection & Network Visibility Use Cases

Using Loki and LogQL, the collected Zeek telemetry can be queried and visualized to support network security investigations.

1. DNS Query Anomaly Monitoring

LogQL selector:

{log_type="dns"}

Detection objectives:

- Identify unusual increases in DNS query volume.
- Investigate suspicious external domain lookups.
- Identify potentially abnormal DNS communication patterns.
- Support investigations into suspected DNS tunneling or beaconing.

2. TCP Connection Monitoring

LogQL selector:

{log_type="conn"}

Detection objectives:

- Monitor inbound and outbound connection patterns.
- Identify unusual connection volumes.
- Investigate repeated connection failures.
- Support identification of potential scanning activity.
- Examine suspicious outbound communication.

Investigation Note: DNS spikes, failed connections, and unusual traffic patterns are investigative indicators, not definitive proof of malicious activity. Additional contextual analysis is required before classifying an event as a confirmed threat.

---

🏆 Key Defensive Skills Demonstrated

Linux Performance Tuning & Systemd Engineering

- Diagnosed service initialization failures under CPU and memory constraints.
- Configured native systemd drop-in overrides.
- Optimized Java-based service resource allocation.
- Troubleshot Linux service dependencies and startup behavior.

Manual SIEM Administration

- Independently provisioned Wazuh Indexer, Manager, and Dashboard.
- Managed individual service configurations.
- Troubleshot SIEM deployment limitations.
- Implemented a decoupled architecture instead of relying exclusively on automated deployment scripts.

Network Security Monitoring

- Configured Zeek for passive network telemetry collection.
- Analyzed protocol-specific network logs.
- Established an independent network monitoring pipeline.
- Integrated Zeek telemetry into Loki for centralized querying.

Observability Engineering

- Configured Grafana Alloy file discovery and log forwarding.
- Implemented structured log stream labels.
- Integrated Loki as a centralized log aggregation backend.
- Developed a foundation for LogQL-based network threat investigation.

Linux Permissions & Access Management

- Managed service account group membership.
- Troubleshot filesystem access and directory traversal permissions.
- Configured appropriate access to sensitive security telemetry.

---

🛡️ NIST Cybersecurity Framework (CSF) 2.0 Alignment

NIST Function| Laboratory Implementation| Security Objective
Identify (ID)| Host and network telemetry visibility| Improve awareness of monitored endpoints and network activity.
Protect (PR)| Linux permissions and service hardening| Restrict access to security telemetry and strengthen service configurations.
Detect (DE)| Wazuh monitoring and Zeek network telemetry| Identify suspicious host activity and anomalous network communication.
Respond (RS)| Centralized security event investigation| Provide supporting telemetry for incident triage and investigation.

Framework Scope: This laboratory primarily demonstrates security monitoring, detection, and investigative support. Full incident containment, recovery, and governance capabilities are not claimed by the current implementation.

---

🚀 Future Development Opportunities

- Integrate Snort NIDS alerts into the centralized observability pipeline.
- Develop custom LogQL queries for DNS and connection anomaly detection.
- Implement Grafana alerting for high-priority network indicators.
- Expand Wazuh endpoint monitoring and file integrity detection.
- Introduce lightweight Python-based security automation.
- Develop documented incident response playbooks.
- Add MITRE ATT&CK technique mapping to selected detection use cases.

---

🎯 Project Objective

Project PET-Defender demonstrates how an independently provisioned SIEM and a separate network monitoring pipeline can operate together on resource-constrained bare-metal hardware.

Rather than relying on automated deployment frameworks, the project emphasizes direct administration of Linux services, manual component integration, telemetry engineering, and practical troubleshooting.

The result is a modular defensive security laboratory designed to demonstrate the engineering principles behind enterprise-style security monitoring.

Project: PET-Defender

Architecture: Decoupled SIEM & Network Security Monitoring

Environment: Bare-Metal Kali Purple / HP Pavilion 23

Core Stack: Wazuh · Grafana Alloy · Loki · Zeek

Focus: SIEM Administration · Linux Engineering · Network Detection · Security Observability

Framework: NIST Cybersecurity Framework 2.0
