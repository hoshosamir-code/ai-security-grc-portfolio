import socket

trusted_domains = ["openai.com", "anthropic.com", "github.com"]
protected_brands = ["openai", "anthropic", "github"]

def audit_domain(domain):
    clean_domain = domain.lower().strip()
    if clean_domain in trusted_domains:
        return "PASS (Verified Official Domain): " + clean_domain

    normalized = clean_domain.replace("0", "o").replace("1", "l").replace("-", "")
    matched_brand = ""
    for brand in protected_brands:
        if brand in normalized:
            matched_brand = brand

    if matched_brand != "":
        try:
            ip_address = socket.gethostbyname(clean_domain)
            return "HIGH RISK (Active Spoof IP " + ip_address + " impersonating " + matched_brand + "): " + clean_domain
        except socket.gaierror:
            return "WARNING (Unregistered Lookalike impersonating " + matched_brand + "): " + clean_domain

    return "INFO (Unrelated Domain): " + clean_domain

test_domains = [
    "openai.com",
    "0penai-login.com",
    "anthr0pic-api.com",
    "g1thub-security.com",
    "example.com"
]

with open("week3_dns_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 3: DNS & AI PHISHING DOMAIN AUDIT\n")
    report.write("============================================\n")
    for site in test_domains:
        result = audit_domain(site)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_dns_audit.txt")