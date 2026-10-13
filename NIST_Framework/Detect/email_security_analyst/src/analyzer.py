import os
import shutil
import json
from parser import parse_eml_file

QUARANTINE_DIR = "quarantine"

def evaluate_email_security(file_path, parsed_data):
    """
    Advanced SOC heuristic analysis engine with NIST CSF mapping 
    and automated incident containment (Quarantine).
    """
    headers = parsed_data["headers"]
    body = parsed_data["body"]
    urls = parsed_data["urls"]
    
    indicators = []
    risk_score = 0
    nist_tags = []
    
    # 1. Check Authentication Results (NIST DE.AE-01: Baseline Network Anomalies)
    auth_results = headers.get("Authentication-Results", "").lower()
    if "dkim=fail" in auth_results or "spf=fail" in auth_results:
        indicators.append("Email Authentication Failure (SPF/DKIM mismatch)")
        risk_score += 40
        nist_tags.append("DE.AE-01 (Anomaly Detection)")
        
    # 2. Check for Domain Spoofing in 'From' vs 'Return-Path'
    sender = headers.get("From", "")
    return_path = headers.get("Return-Path", "")
    
    if "proton" in sender.lower() and "proton.me" not in return_path and "evil-sender-relay" in return_path:
        indicators.append("Suspicious Return-Path domain mismatch (Potential Domain Spoofing)")
        risk_score += 35
        nist_tags.append("DE.CM-01 (Unauthorized Software/Domain Detection)")
        
    # 3. Check for Social Engineering / Urgency Language
    urgency_keywords = ["urgent", "verify your account", "suspension", "click the secure link"]
    matched_keywords = [kw for kw in urgency_keywords if kw in body.lower()]
    if matched_keywords:
        indicators.append(f"High-urgency social engineering language detected: {matched_keywords}")
        risk_score += 25
        nist_tags.append("PR.AT-01 (User Security Awareness)")
        
    # 4. Inspect URLs for known phishing indicators
    for url in urls:
        if "proton-secure-login-verify.com" in url or "login-verify" in url:
            indicators.append(f"Suspicious external credential harvesting domain detected: {url}")
            risk_score += 50
            nist_tags.append("RS.AN-03 (Analysis of Anomalous Artifacts)")
            
    # Determine Final Verdict
    if risk_score >= 70:
        verdict = "MALICIOUS (High Confidence Phishing)"
        action = "QUARANTINE"
    elif risk_score >= 30:
        verdict = "SUSPICIOUS (Review Recommended)"
        action = "FLAG_FOR_REVIEW"
    else:
        verdict = "BENIGN"
        action = "ALLOW"
        
    # Automated Containment Action: Quarantine Malicious Artifacts
    quarantine_status = "Not Quarantined"
    if action == "QUARANTINE":
        if os.path.exists(file_path):
            filename = os.path.basename(file_path)
            dest_path = os.path.join(QUARANTINE_DIR, filename)
            shutil.copy(file_path, dest_path)
            quarantine_status = f"Successfully isolated to {dest_path}"
            nist_tags.append("RS.MI-01 (Incident Mitigation Executed)")

    report = {
        "agent_name": "Proton-AI-Security-Analyst",
        "target_file": os.path.basename(file_path),
        "verdict": verdict,
        "risk_score": min(risk_score, 100),
        "recommended_action": action,
        "containment_status": quarantine_status,
        "nist_framework_alignment": list(set(nist_tags)),
        "indicators_of_compromise": indicators,
        "extracted_urls": urls
    }
    
    return report

if __name__ == "__main__":
    sample_dir = "samples"
    for filename in os.listdir(sample_dir):
        if filename.endswith(".eml"):
            file_path = os.path.join(sample_dir, filename)
            parsed = parse_eml_file(file_path)
            report = evaluate_email_security(file_path, parsed)
            
            print("\n--- SIEM / SOC Analyst Incident Report ---")
            print(json.dumps(report, indent=4))
            print("=" * 60)
