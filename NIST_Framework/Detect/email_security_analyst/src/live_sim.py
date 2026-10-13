import os
import time
from analyzer import evaluate_email_security
from parser import parse_eml_file

def simulate_live_inbox():
    sample_dir = "samples"
    print("[+] Starting Mock Live Inbox Monitor (Simulating Proton Bridge stream)...")
    
    while True:
        try:
            for filename in os.listdir(sample_dir):
                if filename.endswith(".eml"):
                    file_path = os.path.join(sample_dir, filename)
                    print(f"\n[+] New Email Detected in Ingestion Stream: {filename}")
                    parsed = parse_eml_file(file_path)
                    report = evaluate_email_security(parsed)
                    
                    import json
                    print("--- AI Security Analyst Verdict Report ---")
                    print(json.dumps(report, indent=4))
                    print("=" * 60)
            
            print("\n[+] Monitoring for new messages... (Press Ctrl+C to exit)")
            time.sleep(10) # Wait before checking again
            break # Run once for demo purposes, remove break to loop continuously
            
        except KeyboardInterrupt:
            print("\n[+] Stopping simulation.")
            break

if __name__ == "__main__":
    simulate_live_inbox()
