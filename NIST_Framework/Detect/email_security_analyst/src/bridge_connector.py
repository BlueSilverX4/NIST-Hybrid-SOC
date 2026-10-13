import os
import imaplib
import email
from email import policy
from dotenv import load_dotenv
from analyzer import evaluate_email_security

# Load local environment variables
load_dotenv()

IMAP_SERVER = os.getenv("PROTON_IMAP_SERVER", "127.0.0.1")
IMAP_PORT = int(os.getenv("PROTON_IMAP_PORT", 1143))
USERNAME = os.getenv("PROTON_USER")
PASSWORD = os.getenv("PROTON_BRIDGE_PASSWORD")

def fetch_and_analyze_live_emails():
    if not USERNAME or not PASSWORD:
        print("[-] Error: Proton IMAP credentials missing. Please configure your .env file.")
        return

    print(f"[+] Connecting to Proton Mail Bridge at {IMAP_SERVER}:{IMAP_PORT}...")
    
    try:
        # Connect to local Proton Bridge via IMAP over SSL
        mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
        mail.login(USERNAME, PASSWORD)
        print("[+] Successfully authenticated with Proton Mail Bridge.")
        
        # Select Inbox
        mail.select("INBOX")
        
        # Search for unread messages (or all messages if testing: mail.search(None, "ALL"))
        status, messages = mail.search(None, 'UNSEEN')
        
        if status != "OK":
            print("[-] Failed to search mailbox.")
            return
            
        email_ids = messages[0].split()
        print(f"[+] Found {len(email_ids)} unread message(s) in inbox.")
        
        for e_id in email_ids:
            # Fetch the email raw content by ID
            res, msg_data = mail.fetch(e_id, '(RFC822)')
            if res != 'OK':
                continue
                
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1], policy=policy.default)
                    
                    # Extract headers
                    headers = {
                        "Subject": msg.get("Subject"),
                        "From": msg.get("From"),
                        "To": msg.get("To"),
                        "Return-Path": msg.get("Return-Path"),
                        "Authentication-Results": msg.get("Authentication-Results"),
                        "Received": msg.get("Received")
                    }
                    
                    # Extract Body
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                payload = part.get_payload(decode=True)
                                if payload:
                                    body += payload.decode('utf-8', errors='ignore')
                    else:
                        payload = msg.get_payload(decode=True)
                        if payload:
                            body = payload.decode('utf-8', errors='ignore')
                            
                    # Extract URLs (importing helper from parser)
                    from src.parser import extract_urls
                    urls = extract_urls(body)
                    
                    parsed_data = {
                        "headers": headers,
                        "body": body,
                        "urls": urls
                    }
                    
                    print(f"\n[+] Analyzing Live Message: {headers.get('Subject')}")
                    print("=" * 60)
                    report = evaluate_email_security(parsed_data)
                    
                    import json
                    print(json.dumps(report, indent=4))
                    print("=" * 60)
                    
        mail.logout()
        print("[+] Disconnected from Proton Mail Bridge.")
        
    except Exception as e:
        print(f"[-] Connection Error: {e}")

if __name__ == "__main__":
    fetch_and_analyze_live_emails()
