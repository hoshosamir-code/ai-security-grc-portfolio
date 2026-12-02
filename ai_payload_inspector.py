import requests

# 1. Create a Python dictionary shaped like a real AI API request
ai_request = {
    "model": "gpt-enterprise-v1",
    "user_prompt": "Summarize my account balance.",
    "allow_external_tools": True
}

# 2. Send the dictionary as JSON to a safe test server
url = "https://httpbin.org/post"
response = requests.post(url, json=ai_request)

# 3. Convert the server's JSON reply back into a Python dictionary
reply_data = response.json()
sent_payload = reply_data["json"]

print("Status Code:", response.status_code)
print("AI Model Requested:", sent_payload["model"])
print("User Prompt:", sent_payload["user_prompt"])

# 4. Security check on the dictionary setting
if sent_payload["allow_external_tools"] == False:
    print("WARNING: AI agent has external tool access enabled!")
else:
    print("SAFE: External tools are disabled.")