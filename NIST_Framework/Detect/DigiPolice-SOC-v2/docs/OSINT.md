# OSINT Investigation Workflow

## Objective

Security alerts often require additional context before determining whether an event represents malicious activity.

Open-Source Intelligence (OSINT) helps enrich security events by providing reputation data, malware analysis, vulnerability information, and adversary techniques.

---

## Workflow

1. Review Wazuh alert
2. Identify IP address, domain, or hash
3. Query AbuseIPDB
4. Query VirusTotal
5. Review MITRE ATT&CK techniques
6. Check CISA Known Exploited Vulnerabilities
7. Document findings
8. Determine severity

---

## Resources Used

- AbuseIPDB
- VirusTotal
- MITRE ATT&CK
- CISA KEV Catalog

---

## Analyst Outcome

The enriched intelligence provides additional context that assists with triage, prioritization, and incident response decisions.
