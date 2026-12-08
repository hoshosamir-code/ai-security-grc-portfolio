import requests

def audit_rate_limit(url):
    burst_count = 3
    blocked_at = 0

    for attempt in range(1, burst_count + 1):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 429:
                blocked_at = attempt
                break
        except Exception:
            return "ERROR (Connection Failed): " + url

    if blocked_at > 0:
        return "PASS (Throttled with HTTP 429 on request #" + str(blocked_at) + "): " + url
    else:
        return "FAIL (No Rate Limit - Allowed all " + str(burst_count) + " burst requests): " + url

targets = [
    "https://httpbin.org/status/429",
    "https://httpbin.org/get"
]

with open("week3_ratelimit_audit.txt", "w") as report:
    report.write("WEEK 3 DAY 5: AI API RATE-LIMITING & BURST PROTECTION AUDIT\n")
    report.write("===========================================================\n")
    for endpoint in targets:
        result = audit_rate_limit(endpoint)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week3_ratelimit_audit.txt")