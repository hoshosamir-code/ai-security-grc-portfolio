import requests

def audit_cookie_security(url):
    response = requests.get(url, allow_redirects=False, timeout=5)
    cookie_header = response.headers.get("Set-Cookie", "")

    if cookie_header == "":
        return "INFO: " + url + " did not set any session cookies."

    cookie_lower = cookie_header.lower()
    missing_flags = []

    if "httponly" not in cookie_lower:
        missing_flags.append("HttpOnly")
    if "secure" not in cookie_lower:
        missing_flags.append("Secure")
    if "samesite" not in cookie_lower:
        missing_flags.append("SameSite")

    if len(missing_flags) == 0:
        return "PASS: " + url + " enforces HttpOnly, Secure, and SameSite flags."
    else:
        return "FAIL: " + url + " is missing cookie flags: " + ", ".join(missing_flags)

targets = [
    "https://httpbin.org/cookies/set?ai_session=token99",
    "https://github.com"
]

with open("week3_cookie_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 2: AI WEB SESSION & COOKIE SECURITY AUDIT\n")
    report.write("====================================================\n")
    for site in targets:
        result = audit_cookie_security(site)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_cookie_audit.txt")