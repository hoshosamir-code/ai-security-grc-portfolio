import requests

def audit_cors_policy(url):
    evil_origin = "https://evil-attacker.com"
    custom_headers = {"Origin": evil_origin}

    try:
        response = requests.get(url, headers=custom_headers, timeout=5)
        allow_origin = response.headers.get("Access-Control-Allow-Origin", "")
        allow_creds = response.headers.get("Access-Control-Allow-Credentials", "").lower()

        if allow_origin == evil_origin and allow_creds == "true":
            return "CRITICAL FAIL (Reflects Untrusted Origin + Credentials): " + url
        elif allow_origin == evil_origin or allow_origin == "*":
            return "WARNING (Permissive CORS Policy '" + allow_origin + "'): " + url
        else:
            return "PASS (Strict CORS Policy - Untrusted Origin Blocked): " + url
    except Exception:
        return "ERROR (Connection Failed): " + url

targets = [
    "https://httpbin.org/get",
    "https://github.com",
    "https://api.github.com"
]

with open("week3_cors_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 4: AI API CORS POLICY SECURITY AUDIT\n")
    report.write("===============================================\n")
    for site in targets:
        result = audit_cors_policy(site)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_cors_audit.txt")