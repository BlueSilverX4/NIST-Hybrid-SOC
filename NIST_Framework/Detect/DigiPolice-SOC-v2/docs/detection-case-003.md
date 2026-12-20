# Detection Case 003
## Privileged Root Command Execution Detection

### Objective

Detect privileged command execution through sudo and generate a custom Wazuh alert for analyst investigation.

---

## Data Sources

- Linux Authentication Logs (/var/log/auth.log)
- Wazuh Logcollector
- Wazuh Rules Engine
- Grafana Loki
- Grafana Dashboards

---

## Detection Logic

Custom Wazuh Rule

Rule ID:
100001

Trigger:

- sudo command executed
- User elevates privileges to root
- Command captured from authentication logs

---

## Example Event

User:

brandongregg

Executed Command:

sudo systemctl status alloy

Result:

Custom DigiPolice alert generated.

---

## MITRE ATT&CK

Technique:
T1548.003

Tactic:
Privilege Escalation

---

## Investigation Steps

1. Verify the user account.
2. Review executed command.
3. Determine whether the activity was expected.
4. Check for additional privilege escalation.
5. Review surrounding authentication events.
6. Correlate with Grafana timeline.

---

## Detection Outcome

Status:
Successful

The custom Wazuh rule successfully detected privileged command execution and generated an alert that was searchable within Grafana Loki.
