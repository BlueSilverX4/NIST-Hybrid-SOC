# Alloy Configuration

This directory contains the Alloy pipelines used throughout DigiPolice-SOC v2.

## Files

- wazuh.alloy
  Collects Wazuh alerts and Linux authentication logs and forwards them to Loki.

- loki.alloy
  Defines the Loki write destination and connection settings.

- zeek-legacy.alloy
  Archived Zeek pipeline retained for historical reference.

- data-alloy/
  Alloy storage directory used for positions and runtime state.
