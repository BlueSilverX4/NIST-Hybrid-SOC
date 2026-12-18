import re
import json
from collections import defaultdict

def parse_auth_log(file_path="artifacts/auth.log"):
    """
    Parses SSH/Authentication log files to extract key security indicators:
    - Failed password attempts per IP and username
    - Successful logins per IP and username
    - Invalid user probe attempts
    - Time window of detected activity
    """
    failed_attempts = defaultdict(lambda: {"count": 0, "users": set()})
    successful_logins = []
    invalid_user_probes = defaultdict(int)
    timestamps = []

    # Regex patterns for standard Linux auth.log entries
    failed_pat = re.compile(r'(?P<time>\w+\s+\d+\s+[\d:]+).*sshd\[\d+\]: Failed password for (invalid user )?(?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)')
    success_pat = re.compile(r'(?P<time>\w+\s+\d+\s+[\d:]+).*sshd\[\d+\]: Accepted \S+ for (?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)')
    invalid_pat = re.compile(r'(?P<time>\w+\s+\d+\s+[\d:]+).*sshd\[\d+\]: Invalid user (?P<user>\S+) from (?P<ip>\d+\.\d+\.\d+\.\d+)')

    try:
        with open(file_path, "r") as f:
            for line in f:
                # Track timestamps for event timeline
                time_match = re.search(r'^\w+\s+\d+\s+[\d:]+', line)
                if time_match:
                    timestamps.append(time_match.group(0))

                # Check Failed Passwords
                f_match = failed_pat.search(line)
                if f_match:
                    ip = f_match.group("ip")
                    user = f_match.group("user")
                    failed_attempts[ip]["count"] += 1
                    failed_attempts[ip]["users"].add(user)
                    continue

                # Check Successful Passwords
                s_match = success_pat.search(line)
                if s_match:
                    successful_logins.append({
                        "timestamp": s_match.group("time"),
                        "user": s_match.group("user"),
                        "ip": s_match.group("ip")
                    })
                    continue

                # Check Invalid User Probes
                i_match = invalid_pat.search(line)
                if i_match:
                    user = i_match.group("user")
                    invalid_user_probes[user] += 1

        # Format failure metrics converting sets to lists for JSON serialization
        suspicious_ips = {}
        for ip, details in failed_attempts.items():
            suspicious_ips[ip] = {
                "failed_count": details["count"],
                "targeted_users": list(details["users"])
            }

        summary = {
            "log_file": file_path,
            "first_seen": timestamps[0] if timestamps else "N/A",
            "last_seen": timestamps[-1] if timestamps else "N/A",
            "total_lines_parsed": len(timestamps),
            "successful_logins": successful_logins,
            "suspicious_ip_activity": suspicious_ips,
            "invalid_user_probes": dict(invalid_user_probes)
        }

        return json.dumps(summary, indent=2)

    except Exception as e:
        return json.dumps({"error": f"Failed to parse log file: {str(e)}"})
