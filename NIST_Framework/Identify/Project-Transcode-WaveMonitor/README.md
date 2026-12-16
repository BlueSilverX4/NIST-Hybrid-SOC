🌐 Project Transcode: Wave World Monitor

«A wireless asset discovery, RF reconnaissance, and network observability framework inspired by the Wave World of Mega Man Star Force.»

Project Transcode is a resource-optimized wireless monitoring and asset discovery laboratory designed to identify, catalog, and analyze nearby 802.11 wireless infrastructure.

Built around physical wireless monitoring hardware, Linux-based reconnaissance utilities, Grafana Alloy, and Loki, the project transforms raw wireless discovery exports into structured telemetry for centralized analysis.

The architecture demonstrates how wireless asset discovery and log observability can support network visibility, asset inventory management, and the identification of potentially unauthorized wireless infrastructure.

---

🛰️ Portfolio Overview

The project focuses on three primary capabilities:

- Wireless Asset Discovery: Identify nearby wireless access points and catalog their BSSIDs, channels, and advertised security configurations.
- RF Reconnaissance: Examine observed 802.11 management-frame information to identify unusual wireless configurations and potential security concerns.
- Telemetry Engineering: Convert wireless discovery exports into structured log streams using Grafana Alloy and Loki.

The monitoring environment operates on bare-metal hardware using a physical Alfa wireless monitoring interface.

---

🔍 Wireless Reconnaissance & Threat Analysis

Using a physical Alfa wireless interface configured for passive 802.11 monitoring, the sensor collected wireless discovery information and examined available access point metadata.

The investigation focused on identifying wireless infrastructure with potentially weak or unusual security configurations.

🛰️ Observed Wireless Infrastructure

The following BSSIDs were identified during reconnaissance with an open security configuration ("OPN") and hidden or unavailable ESSID information.

Observed BSSID| Channel| Configuration| Investigation Status
"AC:EC:85:9E:1D:76"| 6| OPN / Hidden| Requires verification
"C0:36:53:0C:71:C8"| 6| OPN / Hidden| Requires verification
"AC:EC:85:9D:8F:76"| 6| OPN / Hidden| Requires verification

Security Investigation Context

Open wireless configurations and hidden SSIDs can warrant further investigation, particularly when they appear unexpectedly within a monitored environment.

However, these characteristics alone do not establish that an access point is unauthorized or operating as an Evil Twin.

Additional investigation should examine:

- Whether the BSSID belongs to an authorized wireless asset.
- Whether the access point matches an established infrastructure baseline.
- Whether its advertised security configuration is expected.
- Whether its signal characteristics and observed behavior are consistent with known infrastructure.
- Whether duplicate or impersonated network identities are present.

Investigation Objective: Establish a wireless asset baseline and identify infrastructure requiring additional security review.

---

⚡ Star Force Interpretation — Lore Toggle

«"Rogue signals detected echoing across Channel 6 of the Wave Road!"»

Within the Star Force-inspired Wave World interpretation, each discovered wireless access point represents an observable signal within the electromagnetic network environment.

The Star Carrier's objective is to identify unfamiliar signals, catalog their physical identifiers, and investigate unusual transmission characteristics.

By correlating BSSIDs, channels, and security configurations, the Wave World Monitor establishes a baseline for identifying potentially unauthorized wireless infrastructure.

Real-world equivalent: Wireless asset inventory, passive reconnaissance, and rogue access point investigation.

---

⚙️ Automated Log Pipeline Architecture

To move beyond manual batch inspection, Project Transcode incorporates an automated telemetry pipeline built around Grafana Alloy and Loki.

The pipeline transforms wireless discovery exports into structured log streams suitable for centralized querying and visualization.

Pipeline Components

Component| Function
Alfa Wireless Interface| Physical wireless monitoring hardware.
airodump-ng| Collects wireless discovery and access point metadata.
CSV Exports| Stores captured wireless reconnaissance information.
Grafana Alloy| Monitors, parses, and forwards exported telemetry.
Grafana Loki| Aggregates and stores wireless discovery logs.
Grafana| Provides centralized visualization and investigation.

Telemetry Flow

       Alfa Wireless Interface
                  |
                  v
             airodump-ng
                  |
                  v
          Raw CSV Telemetry
                  |
                  v
             Grafana Alloy
                  |
                  v
          Regex Parsing Layer
                  |
                  v
          Structured Log Streams
                  |
                  v
             Grafana Loki
                  |
                  v
          Grafana Visualization
                  |
                  v
       Wireless Asset Investigation

---

🚀 Pipeline Verification

Before deploying the monitoring pipeline, validate the Alloy configuration.

alloy validate alloy_wireless_pipeline.alloy

To launch the pipeline:

alloy run alloy_wireless_pipeline.alloy

Note: "alloy run" starts the actual collection process. It is not a dry-run operation.

---

🛠️ Grafana Alloy Configuration

Configuration File: "alloy_wireless_pipeline.alloy"

The following configuration demonstrates how the wireless CSV export can be monitored, parsed, and forwarded into a local Loki instance.

// Discover wireless reconnaissance CSV exports.

local.file_match "wireless_logs" {
  path_targets = [
    {
      "__path__" = "/path/to/Project-Transcode-WaveMonitor/data_exports/wave_capture-01.csv",
      "job"      = "wave-world-monitor",
    },
  ]
}

// Collect wireless telemetry.

loki.source.file "wave_sensor_stream" {
  targets    = local.file_match.wireless_logs.targets
  forward_to = [loki.process.parse_wireless_csv.receiver]
}

// Extract wireless asset metadata.

loki.process "parse_wireless_csv" {
  stage.regex {
    expression = "^(?P<bssid>(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}),[^,]*,[^,]*,(?P<channel>[0-9]+),[^,]*,(?P<privacy>[^,]*)"
  }

  // Use low-cardinality fields as Loki stream labels.
  // BSSID remains in the original log entry.

  stage.labels {
    values = {
      channel = "channel",
      privacy = "privacy",
    }
  }

  forward_to = [loki.write.local_loki_sink.receiver]
}

// Forward telemetry to the local Loki instance.

loki.write "local_loki_sink" {
  endpoint {
    url = "http://127.0.0.1:3100/loki/api/v1/push"
  }
}

Configuration Notes:

- The file path should be adjusted to match the deployment environment.
- The regex assumes the standard comma-separated airodump-ng access point CSV layout.
- The BSSID is extracted for analysis but deliberately excluded from Loki stream labels to reduce label cardinality.
- The original CSV record remains available in the ingested log line.
- The configuration should be tested against actual CSV exports before production use.

---

📊 System Architecture & NIST CSF 2.0 Mapping

Project Transcode primarily supports the Identify function, with additional Detect capabilities through wireless monitoring.

Identify (ID) — Asset Management

ID.AM-01 — Hardware Asset Inventory

- Identified and cataloged 57 unique observed wireless endpoints.
- Recorded wireless hardware identifiers and associated access point metadata.
- Established a baseline for local wireless infrastructure discovery.

ID.AM-03 — Network Communication & Data Flow Mapping

- Documented the flow of wireless reconnaissance data.
- Mapped CSV exports through Grafana Alloy into Loki.
- Established visibility into the telemetry collection and aggregation architecture.

Detect (DE) — Continuous Monitoring

DE.CM-01 — Network Monitoring

- Collected wireless discovery telemetry through passive 802.11 monitoring.
- Examined access point security configurations.
- Identified unfamiliar wireless infrastructure requiring investigation.
- Established a foundation for ongoing wireless asset monitoring.

Protect (PR) — Supporting Operational Engineering

The project also incorporates resource optimization to maintain stable monitoring operations.

These are infrastructure engineering measures rather than claims of a specific NIST Protect outcome.

---

🖥️ Hardware Constraints & Resource Optimization

Project Transcode was deployed entirely on bare-metal hardware to minimize virtualization overhead.

Primary Environment:

Component| Specification
Host System| HP Pavilion 23 All-in-One
Operating System| Kali Linux
Available RAM| Approximately 3.4 GiB
Wireless Hardware| Physical Alfa wireless monitoring interface
Telemetry Collector| Grafana Alloy
Log Aggregation| Grafana Loki

Memory Optimization — zRAM

To improve performance under memory constraints, the system incorporated a compressed memory-backed swap device.

Device: "/dev/zram0"

Compression Algorithm: "lz4"

Observed Compression Ratio: Approximately 2.5:1.

The zRAM configuration was intended to reduce reliance on slower disk-based swap operations and improve operational responsiveness while running the monitoring environment.

This represents a measured performance characteristic of the laboratory workload, not a guarantee of equivalent performance under all workloads.

---

🏆 Technical Skills Demonstrated

Wireless Security & Reconnaissance

- Passive 802.11 wireless monitoring.
- Wireless access point discovery.
- BSSID and channel identification.
- Wireless security configuration analysis.
- Rogue access point investigation methodology.

Security Telemetry Engineering

- Grafana Alloy pipeline configuration.
- CSV log ingestion and parsing.
- Regex-based metadata extraction.
- Loki log aggregation.
- Structured telemetry organization.

Linux Systems Engineering

- Bare-metal Linux deployment.
- Resource optimization on low-memory hardware.
- zRAM configuration and performance monitoring.
- Wireless interface management.
- Command-line automation and troubleshooting.

Security Monitoring & Asset Management

- Wireless asset inventory development.
- Network infrastructure baseline creation.
- Identification of potentially unauthorized wireless devices.
- NIST CSF 2.0 alignment.
- Centralized security telemetry visualization.

---

⚠️ Operational Safety & Scope

- Perform wireless reconnaissance only on networks and environments where monitoring is authorized.
- Prefer passive wireless discovery when building asset inventories.
- Do not classify an access point as malicious based solely on an open security configuration or hidden SSID.
- Protect captured wireless telemetry because it may reveal network identifiers and infrastructure details.
- Review exported CSV files before publishing screenshots or sample data.
- Restrict access to monitoring interfaces and stored telemetry.

---

🎯 Project Objective

Project Transcode demonstrates how physical wireless monitoring hardware, Linux-based reconnaissance utilities, and modern observability tools can be integrated into a lightweight wireless asset discovery framework.

By transforming raw 802.11 discovery data into structured telemetry, the project establishes a repeatable workflow for wireless asset identification, infrastructure baseline development, and suspicious access point investigation.

Project: Transcode — Wave World Monitor

Architecture: Wireless Asset Discovery & Observability

Environment: Bare-Metal Kali Linux

Hardware: HP Pavilion 23 / Alfa Wireless Interface

Core Tooling: airodump-ng · Grafana Alloy · Loki · Grafana · zRAM

Primary NIST Function: Identify (ID)

Supporting NIST Function: Detect (DE)
