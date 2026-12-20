## Detection Case 001 — Privileged Command Execution

### Detection Source
Wazuh Manager

### Event Type
Successful sudo execution

### Rule

ID:
5402

Severity:
Level 3

Description:
Successful sudo to ROOT executed.

### Observed Activity

User:
brandongregg

Target User:
root

Command:
systemctl status alloy

Log Source:
 /var/log/auth.log

### Analyst Assessment

The event represents successful privilege elevation through sudo.
The activity was reviewed as expected administrative behavior during
SOC infrastructure configuration and validation.

The detection confirms Wazuh is successfully monitoring authentication
events and generating security alerts.

### MITRE ATT&CK Mapping

Technique:
T1548.003 - Valid Accounts: Sudo and Sudo Caching

### Evidence

Screenshot:
wazuh-sudo-root-detection.png
