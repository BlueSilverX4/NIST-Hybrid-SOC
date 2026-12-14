🖤 Operation Heartless: Real-Time SSH Threat Detection & Observability Pipeline

Executive Summary

Operation Heartless is a real-time SSH threat detection and security observability pipeline designed to identify suspicious authentication activity, particularly rapid SSH brute-force attempts.

Built on a bare-metal architecture, the project integrates log ingestion, centralized telemetry aggregation, custom LogQL detection logic, automated Loki Ruler evaluations, and Grafana dashboards to provide continuous visibility into SSH authentication failures.

The detection pipeline demonstrates how lightweight observability infrastructure can support security monitoring, threshold-based alerting, and practical SOC detection engineering without requiring a resource-intensive SIEM deployment.

Core Capabilities

- Real-Time Log Collection: Ingests SSH authentication telemetry through Grafana Alloy / Filebeat.
- Centralized Log Aggregation: Uses Grafana Loki for log storage and querying.
- Detection Engineering: Implements custom LogQL queries to identify abnormal SSH authentication activity.
- Automated Alerting: Uses Loki Ruler to evaluate detection rules and generate alerts.
- Security Visualization: Integrates Grafana dashboards for authentication monitoring and threat visibility.
- Detection Validation: Simulates SSH authentication failures to verify alert behavior and detection thresholds.

---

1. Architecture & Telemetry Ingestion

1.1 Log Ingestion

Authentication telemetry is collected and forwarded to Grafana Loki through the configured log collection pipeline.

Supported ingestion components:

- Grafana Alloy
- Filebeat

The pipeline captures SSH authentication events, including failed password attempts, and forwards the resulting log streams for centralized analysis.

1.2 Stream Indexing & Metadata

Configured Loki stream labels to organize incoming telemetry and support targeted LogQL queries.

Configured labels:

Label| Purpose
"job"| Identifies the Operation Heartless telemetry stream
"target_node"| Identifies the monitored system
"process"| Identifies the originating process
"realm"| Provides logical environment classification

Example stream selector:

{job="operation-heartless"}

Indexing consideration: Loki labels are reserved for relatively low-cardinality metadata. Dynamic values such as usernames, source IP addresses, and process IDs should generally remain in log content or structured metadata rather than being promoted to indexed labels.

1.3 Storage & Service Architecture

- Deployment: Bare-metal infrastructure.
- Log Backend: Grafana Loki.
- Storage: Local filesystem-backed directory structures.
- Alert Evaluation: Loki Ruler.
- Visualization: Grafana.
- Architecture: Decoupled log ingestion, storage, detection, and visualization components.

---

2. Detection Engineering & LogQL Logic

Developed custom LogQL aggregation queries and Loki Ruler detection rules to identify abnormal SSH authentication activity within a defined evaluation window.

2.1 Detection Rule: SSHBruteForceAttempt

Attribute| Configuration
Rule Name| "SSHBruteForceAttempt"
Severity| Critical
Category| Security
Detection Type| SSH Authentication Abuse
Evaluation Window| 1 minute
Threshold| More than 3 failed attempts
Detection Engine| Loki Ruler

2.2 Detection Query

sum by (job, filename) (
  count_over_time(
    {job="operation-heartless"} |= "Failed password" [1m]
  )
) > 3

2.3 Detection Logic

The query performs the following operations:

1. Stream Selection: Filters log streams associated with Operation Heartless.
2. Event Filtering: Searches for SSH authentication failure messages containing "Failed password".
3. Time-Based Aggregation: Counts matching events within a rolling one-minute range.
4. Grouping: Aggregates authentication failures by job and filename.
5. Threshold Evaluation: Returns results when the event count exceeds three.

Alert condition: A firing condition occurs when an individual grouped log stream records more than three failed SSH password attempts within the evaluated 60-second window.

---

3. Testing Strategy & Verification

Implemented controlled telemetry simulations to validate detection accuracy, alert evaluation, and dashboard integration.

3.1 Loki Ruler Initialization

Configured native ruler functionality through:

/etc/loki/config.yml

Verified rule deployment and availability through the Loki API:

/loki/api/v1/rules

3.2 Telemetry Simulation

Developed Bash-based log injection loops to generate controlled SSH authentication failure events.

Example simulated event:

sshd[1234]: Failed password for invalid user testuser from 192.0.2.45 port 54321 ssh2

Generated events were appended to the monitored authentication log stream using live system timestamps.

This allowed controlled testing of:

- Log ingestion and forwarding.
- Timestamp alignment.
- LogQL event matching.
- Rolling-window aggregation.
- Threshold-based detection behavior.

Testing objective: Confirm that the detection rule identifies simulated authentication bursts exceeding the configured threshold.

3.3 Alert Lifecycle Validation

Monitored alert state transitions through the Loki Prometheus-compatible API:

/prometheus/api/v1/alerts

Validated the expected alert lifecycle:

State| Description
Pending| Detection condition has been met but the alert is awaiting its firing criteria.
Firing| Alert has satisfied its configured firing conditions.
Resolved| Detection condition is no longer active.

3.4 Grafana Dashboard Integration

Developed Grafana visualization panels to provide real-time insight into SSH authentication activity.

Dashboard components:

- SSH Authentication Failure Rate.
- Failed Authentication Threshold Monitoring.
- Real-Time SSH Authentication Log Viewer.
- Authentication Failure Volume Spikes.
- Target Account Extraction.

---

4. Key Artifacts & Deliverables

Artifact| Description
Loki Ruler Configuration| "/etc/loki/rules/fake/ssh_alerts.yaml"
Grafana Dashboard| SSH Authentication Failure Rate
Detection Rule| "SSHBruteForceAttempt"
LogQL Detection Query| Rolling one-minute authentication failure aggregation
Log Evidence| Screenshots of simulated authentication bursts
Raw Telemetry| Exported JSON log archives

Evidence Collection

The project maintains supporting evidence demonstrating:

- Successful telemetry ingestion.
- Detection query execution.
- Threshold breach identification.
- Loki Ruler alert evaluation.
- Grafana dashboard visualization.
- Simulated SSH authentication failure bursts.

---

5. Security Engineering Objectives

Operation Heartless demonstrates practical implementation of several defensive security capabilities:

Security Capability| Implementation
Log Management| Grafana Loki
Security Monitoring| SSH authentication telemetry
Detection Engineering| Custom LogQL queries
Threshold-Based Detection| Rolling one-minute aggregation
Alert Management| Loki Ruler
Security Visualization| Grafana dashboards
Detection Validation| Controlled Bash telemetry simulation

MITRE ATT&CK Alignment

- T1110 – Brute Force: Detection of repeated authentication failures associated with potential brute-force activity.
- T1110.001 – Password Guessing: Monitoring repeated password authentication failures.

---

6. Project Outcome

Operation Heartless demonstrates an end-to-end security monitoring workflow, from authentication log collection through detection engineering and alert visualization.

By combining Grafana Alloy / Filebeat, Loki, LogQL, Loki Ruler, and Grafana, the project establishes a lightweight detection pipeline capable of identifying suspicious SSH authentication patterns in near real time.

The implementation reinforces practical SOC Tier 1 and detection engineering skills, including:

- Security event monitoring.
- Log analysis and correlation.
- Detection rule development.
- Alert lifecycle investigation.
- Telemetry validation.
- Security dashboard development.
- Technical documentation and evidence collection.

Project Classification: Blue Team | SOC Monitoring | Detection Engineering | Security Observability

Status: Implemented detection pipeline with simulated authentication testing.
