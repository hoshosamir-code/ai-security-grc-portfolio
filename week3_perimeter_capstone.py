import socket
import ssl
from urllib.parse import urlparse
from datetime import datetime
import requests

def check_tls(hostname):
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, 443), timeout=5) as raw_sock:
            with context.wrap_socket(raw_sock, server_hostname=hostname) as secure_sock:
                tls_ver = secure_sock.cipher()[1]
                return True, "TLS Encryption (" + hostname + "): Valid certificate (" + tls_ver + ")"
    except Exception:
        return False, "TLS Encryption (" + hostname + "): Invalid certificate or port 443 closed"

def check_cookies(url):
    try:
        resp = requests.get(url, allow_redirects=False, timeout=5)
        cookie = resp.headers.get("Set-Cookie", "").lower()
        if "httponly" in cookie and "secure" in cookie and "samesite" in cookie:
            return True, "Session Cookies (" + url + "): HttpOnly, Secure, and SameSite enforced"
        return False, "Session Cookies (" + url + "): Missing mandatory cookie security flags"
    except Exception:
        return False, "Session Cookies (" + url + "): Connection error during inspection"

def check_dns_spoof(domain):
    trusted = ["openai.com", "anthropic.com", "github.com"]
    brands = ["openai", "anthropic", "github"]
    clean = domain.lower().strip()
    if clean in trusted:
        return True, "DNS Domain Check (" + clean + "): Verified official domain"
    normalized = clean.replace("0", "o").replace("1", "l").replace("-", "")
    for brand in brands:
        if brand in normalized:
            return False, "DNS Domain Check (" + clean + "): Lookalike phishing domain impersonating " + brand
    return True, "DNS Domain Check (" + clean + "): No brand impersonation detected"

def check_cors(url):
    evil_origin = "https://evil-attacker.com"
    try:
        resp = requests.get(url, headers={"Origin": evil_origin}, timeout=5)
        allow_origin = resp.headers.get("Access-Control-Allow-Origin", "")
        if allow_origin == evil_origin or allow_origin == "*":
            return False, "CORS Policy (" + url + "): Permissive policy allows '" + allow_origin + "'"
        return True, "CORS Policy (" + url + "): Strict policy blocked untrusted origin"
    except Exception:
        return False, "CORS Policy (" + url + "): Connection error during CORS probe"

def check_rate_limit(url):
    for attempt in range(1, 5):
        try:
            resp = requests.get(url, timeout=5)
            if resp.status_code == 429:
                return True, "Rate Limiting (" + url + "): Throttled burst with HTTP 429 on request #" + str(attempt)
        except Exception:
            return False, "Rate Limiting (" + url + "): Connection error during burst test"
    return False, "Rate Limiting (" + url + "): Allowed 4 rapid requests without HTTP 429 throttling"

def check_ssrf(webhook_url):
    parsed = urlparse(webhook_url)
    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    private_prefixes = ("127.", "10.", "192.168.", "169.254.")
    if scheme != "https" or host == "localhost" or host.startswith(private_prefixes):
        return False, "SSRF Guard (" + webhook_url + "): Blocked insecure or internal/metadata target"
    return True, "SSRF Guard (" + webhook_url + "): Verified safe external HTTPS endpoint"

audit_checks = [
    check_tls("httpbin.org"),
    check_cookies("https://github.com"),
    check_dns_spoof("openai.com"),
    check_cors("https://httpbin.org/get"),
    check_rate_limit("https://httpbin.org/status/429"),
    check_ssrf("https://169.254.169.254/latest/meta-data/")
]

passed_count = 0
total_checks = len(audit_checks)
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("week3_capstone_perimeter_report.txt", "w") as report:
    header = "WEEK 3 CAPSTONE: AI NETWORK & WEB PERIMETER SECURITY AUDIT\n"
    divider = "==========================================================\n"
    meta = "Audit Timestamp: " + timestamp + "\n\n"
    print(header + divider + meta.strip())
    report.write(header + divider + meta)

    for passed, message in audit_checks:
        if passed:
            passed_count += 1
            line = "[PASS] " + message
        else:
            line = "[FAIL] " + message
        print(line)
        report.write(line + "\n")

    score_percent = int((passed_count / total_checks) * 100)
    summary = "\nPerimeter Compliance Score: " + str(passed_count) + "/" + str(total_checks) + " (" + str(score_percent) + "%)"
    print(summary)
    report.write(summary + "\n")

print("\nSaved capstone evidence to week3_capstone_perimeter_report.txt")