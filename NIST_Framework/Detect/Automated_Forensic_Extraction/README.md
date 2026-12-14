🔎 NetSupport RAT — Zeek Network Forensics Investigation

📌 Project Overview

This project demonstrates a resource-efficient approach to network forensics and incident investigation using Zeek (formerly Bro).

Raw PCAP (Packet Capture) data was processed through Zeek to generate structured, protocol-specific network logs. These artifacts were analyzed to investigate a suspected NetSupport RAT infection within a corporate network.

The investigation was conducted in a resource-constrained Linux environment with 4 GB of RAM, demonstrating the ability to perform meaningful network security analysis without relying on resource-intensive infrastructure.

The primary investigative objectives were to identify:

- The potentially compromised endpoint.
- The associated hostname and MAC address.
- The potentially affected user account.
- The suspicious external network destination.
- Network evidence associated with NetSupport RAT command-and-control (C2) activity.

---

🛡️ NIST Cybersecurity Framework (CSF) 2.0 Alignment

This investigation primarily supports the following NIST CSF 2.0 functions:

Function| Alignment| Implementation
Detect (DE)| Network Anomaly Detection| Analysis of Zeek-generated network telemetry to identify suspicious external communications and potential C2 activity.
Respond (RS)| Incident Investigation| Correlation of network artifacts to characterize the potentially affected endpoint and support incident response decisions.

Framework Scope: This project demonstrates detection and investigative support. It does not independently establish complete incident containment, eradication, or recovery.

---

🧰 Technical Skills Demonstrated

Network Security Monitoring

- PCAP analysis and protocol-level traffic inspection using Zeek.
- Structured network log generation and filtering.
- Investigation of suspicious external communications.
- Analysis of DHCP, Kerberos, and HTTP-related telemetry.

Linux Systems Engineering

- Command-line forensic workflows.
- Linux environment configuration and resource management.
- Log filtering and extraction using "grep" and "zeek-cut".
- Efficient investigation within a 4 GB RAM environment.

Digital Forensics & Incident Response

- Correlation of Layer 2 MAC addresses with Layer 3 IP addresses.
- Hostname and network identity identification.
- Kerberos-based user identity correlation.
- Investigation of suspected malicious C2 communications.
- Evidence-based incident documentation.

---

🚨 Investigation Findings

The investigation produced the following endpoint and network indicators:

Artifact| Investigation Finding
Hostname| "DESKTOP-TEYQ2NR"
User Account| "Brad Rolf (brolf)"
Victim IP| "10.2.28.88"
MAC Address| "00:19:d1:b2:4d:ad"
MAC Vendor| Intel Corporation
C2 Destination| "45.131.214.85:443"
Identified Malware| NetSupport RAT

Key Finding

The investigation identified suspicious outbound network communication originating from the potentially compromised endpoint ("10.2.28.88") toward the documented external destination ("45.131.214.85:443").

By correlating network telemetry, hostname information, MAC address records, and Kerberos identity artifacts, the investigation associated the suspicious activity with the documented endpoint and user account.

The findings provided a consolidated investigative picture of the suspected NetSupport RAT infection.

Note: The C2 attribution and malware identification should be supported by the original PCAP, relevant log records, and corroborating threat intelligence. An outbound connection to an IP address and port alone does not establish malware attribution.

---

🔬 Investigation Methodology

The investigation followed a three-stage forensic workflow.

1. PCAP Ingestion & Telemetry Extraction

Raw PCAP data was processed using Zeek to extract protocol-specific network artifacts and generate structured logs.

The resulting telemetry provided a foundation for investigating endpoint identity, network activity, and suspicious external communications.

Primary Tool: Zeek

2. Protocol Log Analysis

Command-line utilities, including "zeek-cut" and "grep", were used to filter and examine relevant network records.

The investigation focused on:

- DHCP: Extracting hostname, assigned IP address, and available MAC address information.
- Kerberos: Examining authentication-related telemetry to correlate network activity with a user identity.
- HTTP / Connection Logs: Investigating application-layer activity and outbound communication patterns.

Primary Tools: "zeek-cut", "grep", Linux CLI

3. Evidence Correlation & Incident Characterization

Artifacts were correlated across multiple network layers to develop an investigative relationship between the suspicious communication and the potentially affected endpoint.

The correlation process connected:

- Layer 2: MAC address and hardware vendor information.
- Layer 3: Internal IP address and external destination.
- Identity Layer: Hostname and Kerberos-associated user identity.
- Network Activity: Suspicious outbound communication associated with the investigation.

The resulting evidence supported the identification and characterization of the suspected NetSupport RAT incident.

---

🗺️ Investigation Workflow

              Raw PCAP
                  |
                  v
                 Zeek
                  |
          Structured Logs
                  |
        +---------+---------+
        |         |         |
        v         v         v
      DHCP    Kerberos   HTTP / Conn
        |         |         |
        v         v         v
     Host/MAC   User      Network
   Identification Identity  Analysis
        |         |         |
        +---------+---------+
                  |
                  v
         Evidence Correlation
                  |
                  v
       Endpoint Identification
                  |
                  v
       NetSupport RAT Finding
                  |
                  v
       Incident Documentation

---

🎯 Project Outcome

This investigation demonstrates how Zeek can transform raw network packet captures into actionable forensic telemetry.

Despite operating within a limited 4 GB RAM environment, the workflow successfully supported:

- Protocol-specific network traffic analysis.
- Endpoint and hostname identification.
- User identity correlation.
- Suspicious external communication investigation.
- Documentation of a suspected NetSupport RAT infection.

Project Focus: Network Forensics · Zeek · PCAP Analysis · Incident Investigation · Threat Detection

Framework: NIST Cybersecurity Framework 2.0

Environment: Linux · 4 GB RAM

Core Tooling: Zeek · "zeek-cut" · "grep"
