#!/bin/bash

echo "========================================="
echo " DigiPolice-SOC v2 Health Check"
echo "========================================="
echo "Timestamp: $(date)"
echo

SERVICES=(
    "wazuh-manager"
    "wazuh-indexer"
    "wazuh-dashboard"
    "grafana-server"
    "loki"
    "alloy"
)

for service in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$service"; then
        printf "[ OK ] %-18s Running\n" "$service"
    else
        printf "[FAIL] %-18s Not Running\n" "$service"
    fi
done

echo

if pgrep -x zeek >/dev/null; then
    printf "[ OK ] %-18s Running\n" "zeek"
else
    printf "[FAIL] %-18s Not Running\n" "zeek"
fi

echo
echo "Disk Usage"
df -h /

echo
echo "Memory Usage"
free -h

echo
echo "CPU Load"
uptime

echo
echo "Recent Wazuh Alerts"
sudo tail -5 /var/ossec/logs/alerts/alerts.json

echo
echo "========================================="
echo " Health Check Complete"
echo "========================================="
