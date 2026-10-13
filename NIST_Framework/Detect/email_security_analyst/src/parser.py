import os
import re
import email
from email import policy

def extract_urls(text):
    """Extracts HTTP/HTTPS URLs from email body text."""
    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
    return list(set(re.findall(url_pattern, text)))

def parse_eml_file(file_path):
    print(f"\n[+] Parsing Email Artifact: {file_path}")
    print("=" * 60)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        msg = email.message_from_file(f, policy=policy.default)
        
    # Extract core headers
    headers = {
        "Subject": msg.get("Subject"),
        "From": msg.get("From"),
        "To": msg.get("To"),
        "Return-Path": msg.get("Return-Path"),
        "Authentication-Results": msg.get("Authentication-Results"),
        "Received": msg.get("Received")
    }
    
    for key, value in headers.items():
        print(f"  {key}: {value}")
        
    # Extract Body Content
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                payload = part.get_payload(decode=True)
                if payload:
                    body += payload.decode('utf-8', errors='ignore')
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            body = payload.decode('utf-8', errors='ignore')
            
    print("\n--- Extracted Body Preview ---")
    print(body[:300].strip() + ("..." if len(body) > 300 else ""))
    
    # Extract and list URLs
    urls = extract_urls(body)
    print(f"\n[+] Extracted URLs ({len(urls)} found):")
    for url in urls:
        print(f"    - {url}")
        
    print("=" * 60)
    return {"headers": headers, "body": body, "urls": urls}

if __name__ == "__main__":
    sample_dir = "samples"
    for filename in os.listdir(sample_dir):
        if filename.endswith(".eml"):
            parse_eml_file(os.path.join(sample_dir, filename))
