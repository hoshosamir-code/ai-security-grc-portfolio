import re

def sanitize_prompt(prompt_text):
    sanitized = prompt_text
    redacted_types = []

    if re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", sanitized):
        sanitized = re.sub(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", "[REDACTED_EMAIL]", sanitized)
        redacted_types.append("Email")

    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", sanitized):
        sanitized = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[REDACTED_ID]", sanitized)
        redacted_types.append("National_ID")

    if re.search(r"(sk-|hf_)[A-Za-z0-9_-]+", sanitized):
        sanitized = re.sub(r"(sk-|hf_)[A-Za-z0-9_-]+", "[REDACTED_API_KEY]", sanitized)
        redacted_types.append("API_Key")

    return sanitized, redacted_types

sample_prompts = [
    "Summarize the four core functions of the NIST AI Risk Management Framework.",
    "Draft a follow-up email to alex.mercer@company.com regarding file ID 452-88-9104.",
    "Fix this Python error using my API key sk-proj-9988776655aabbcc.",
    "Test hf_abc123token for user@test.org"
]

with open("week4_pii_redaction_audit.txt", "w") as report:
    report.write("WEEK 4 DAY 1: AI PROMPT PII & SECRET DLP REDACTION AUDIT\n")
    report.write("========================================================\n")
    for prompt in sample_prompts:
        clean_prompt, findings = sanitize_prompt(prompt)
        if len(findings) == 0:
            status = "PASS (No Sensitive Data): " + clean_prompt
        else:
            status = "REDACTED [" + ", ".join(findings) + "]: " + clean_prompt
        print(status)
        report.write(status + "\n")

print("\nSaved audit evidence to week4_pii_redaction_audit.txt")