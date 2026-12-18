import os
import json
import yaml
import pytest
from functions.parse_auth_log import parse_auth_log
from functions.parse_http_log import parse_http_log
from functions.generate_sigma_rule import generate_sigma_rule
from functions.generate_yara_rule import generate_yara_rule

# Test parse_auth_log
def test_parse_auth_log_default_file():
    result_str = parse_auth_log("artifacts/auth.log")
    data = json.loads(result_str)
    
    assert "log_file" in data
    assert "successful_logins" in data
    assert "suspicious_ip_activity" in data
    assert isinstance(data["successful_logins"], list)
    assert isinstance(data["suspicious_ip_activity"], dict)

def test_parse_auth_log_missing_file():
    result_str = parse_auth_log("artifacts/non_existent.log")
    data = json.loads(result_str)
    
    assert "error" in data

# Test parse_http_log
def test_parse_http_log():
    result_str = parse_http_log("artifacts/access.log")
    data = json.loads(result_str)
    
    assert "log_file" in data
    assert "total_requests" in data
    assert "detected_attacks_count" in data
    assert data["detected_attacks_count"] >= 2

# Test generate_sigma_rule
def test_generate_sigma_rule():
    target_ip = "185.220.101.5"
    targeted_users = ["admin", "root"]
    rule_yaml = generate_sigma_rule(target_ip=target_ip, targeted_users=targeted_users, fail_count=3)
    
    parsed_rule = yaml.safe_load(rule_yaml)
    assert parsed_rule["title"] == "SSH Brute Force Attempt Detected"
    assert parsed_rule["detection"]["selection"]["SrcIP"] == target_ip
    assert parsed_rule["detection"]["selection"]["TargetUser"] == targeted_users
    assert "selection | count() >= 3" in parsed_rule["detection"]["condition"]

# Test generate_yara_rule
def test_generate_yara_rule():
    rule_name = "SSH_BruteForce_Payload"
    strings = ["Failed password", "invalid user"]
    sha256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    
    rule_str = generate_yara_rule(
        rule_name=rule_name,
        strings_to_match=strings,
        sha256_hash=sha256,
        description="Unit test YARA rule."
    )
    
    assert f"rule {rule_name}" in rule_str
    assert '$str1 = "Failed password"' in rule_str
    assert '$str2 = "invalid user"' in rule_str
    assert f'hash.sha256(0, filesize) == "{sha256}"' in rule_str
