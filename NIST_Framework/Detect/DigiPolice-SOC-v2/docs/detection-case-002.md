# Detection Case 002 — Zeek Network Telemetry

## Overview

This detection validates the DigiPolice-SOC v2 network monitoring pipeline.

## Data Source

Zeek Network Security Monitor

Log Sources:

- conn.log
- dns.log
- network connection metadata

## Pipeline

Zeek
→ Alloy
→ Loki
→ Grafana

## Observed Activity

Example Event:

Source:
192.168.1.157

Destination:
192.168.111.148

Destination Port:
4444

Protocol:
TCP

Connection State:
S0

## Analyst Assessment

Zeek successfully captured network connection telemetry.
The event provides visibility into internal communication,
protocol usage, and connection attempts.

Additional correlation with endpoint telemetry and threat
intelligence sources is required before determining maliciousness.

## Evidence

Screenshot:

- 02-zeek-network-detection-conn.log-telemetry.png
- 03-grafana-zeek-loki-visualization.png

Data Export:

- detection-grafana-zeek-loki-pipeline.csv
- detection-grafana-zeek-loki-pipeline.txt
