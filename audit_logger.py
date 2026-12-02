import requests

def check_endpoint(full_url):
    response = requests.get(full_url)
    if response.status_code == 200:
        return "FOUND (200): " + full_url
    else:
        return "Not found: " + full_url

base_url = "http://scanme.nmap.org"
paths = ["/index.html", "/v1/models", "/api/chat", "/docs"]

with open("scan_report.txt", "w") as report:
    report.write("AI & Web Endpoint Audit Report\n")
    for path in paths:
        target = base_url + path
        result = check_endpoint(target)
        print(result)
        report.write(result + "\n")

print("Saved report to scan_report.txt")