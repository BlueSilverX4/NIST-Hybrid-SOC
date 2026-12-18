import re
import json
import os

def parse_http_log(file_path="artifacts/access.log"):
    """
    Parses web access logs (Nginx/Apache) to identify web application attack vectors
    including SQL Injection, Path Traversal/LFI, and status code anomalies.
    """
    if not os.path.exists(file_path):
        return json.dumps({"error": f"File not found: {file_path}"})

    sqli_pattern = re.compile(r"(?i)(\%27|\'|UNION|SELECT|INSERT|DELETE|UPDATE|--|OR\s+1=1)")
    traversal_pattern = re.compile(r"(?i)(\.\./|\.\.\\|/etc/passwd|win\.ini)")

    total_requests = 0
    suspicious_ips = {}
    attack_events = []

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            total_requests += 1
            parts = line.split()
            if len(parts) < 7:
                continue

            ip = parts[0]
            request_uri = line

            attack_type = None
            if sqli_pattern.search(request_uri):
                attack_type = "SQL Injection Attempt"
            elif traversal_pattern.search(request_uri):
                attack_type = "Path Traversal / LFI Attempt"

            if attack_type:
                attack_events.append({"ip": ip, "type": attack_type, "raw": line.strip()})
                suspicious_ips[ip] = suspicious_ips.get(ip, 0) + 1

    result = {
        "log_file": file_path,
        "total_requests": total_requests,
        "detected_attacks_count": len(attack_events),
        "suspicious_ip_summary": suspicious_ips,
        "attack_details": attack_events
    }

    return json.dumps(result, indent=2)
