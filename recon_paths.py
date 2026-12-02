import requests

base_url = "http://scanme.nmap.org"
paths = ["/index.html", "/admin", "/login", "/api/chat", "/robots.txt"]

print("Scanning endpoints on:", base_url)

for path in paths:
    full_url = base_url + path
    response = requests.get(full_url)

    if response.status_code == 200:
        print("FOUND (200):", full_url)
    else:
        print("Not found:", full_url)