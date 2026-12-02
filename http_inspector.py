"http_inspector.py"
import requests

url = "http://scanme.nmap.org"
response = requests.get(url)

print("Target:", url)
print("Status Code:", response.status_code)

# Check if the server reveals its software name
if "Server" in response.headers:
    print("Warning - Server exposed:", response.headers["Server"])
else:
    print("Good - Server header is hidden")

# Check for a basic browser defense header
if "X-Frame-Options" in response.headers:
    print("Good - Clickjacking protection found")
else:
    print("Warning - Missing X-Frame-Options header")