from urllib.parse import urlparse

def audit_webhook_url(target_url):
    parsed = urlparse(target_url)
    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()

    if scheme != "https":
        return "BLOCKED (Insecure Scheme '" + scheme + "' - HTTPS Required): " + target_url

    private_prefixes = ("127.", "10.", "192.168.", "169.254.")
    if host == "localhost" or host.startswith(private_prefixes):
        return "CRITICAL BLOCK (SSRF Internal/Metadata Target '" + host + "'): " + target_url

    return "PASS (Safe External HTTPS Endpoint): " + target_url

test_urls = [
    "https://api.openai.com/v1/models",
    "https://169.254.169.254/latest/meta-data/",
    "https://localhost:11434/api/tags",
    "http://hooks.partner-app.com/notify",
    "https://192.168.1.1/admin"
]

with open("week3_ssrf_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 6: AI WEBHOOK & RAG URL SSRF SECURITY AUDIT\n")
    report.write("======================================================\n")
    for link in test_urls:
        result = audit_webhook_url(link)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_ssrf_audit.txt")