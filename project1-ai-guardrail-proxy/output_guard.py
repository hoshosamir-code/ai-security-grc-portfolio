import re
from policy_loader import load_security_policy

def inspect_model_output(response_text, policy):
    response_lower = response_text.lower()

    # Layer 1: Block XSS, destructive commands, and system prompt leaks (OWASP LLM05 / LLM07)
    for token in policy["blocked_output_tokens"]:
        if token.lower() in response_lower:
            return {
                "allowed": False,
                "action": "BLOCKED",
                "sanitized_output": "[SAFE FALLBACK] Response blocked by SentinelAI Output Guardrail.",
                "findings": ["OWASP LLM05/LLM07 - Blocked Output Token ('" + token + "')"]
            }

    # Layer 2: Redact any PII or API keys accidentally leaked by the LLM (OWASP LLM02)
    sanitized = response_text
    dlp_findings = []

    for category, pattern in policy["pii_regex_rules"].items():
        if re.search(pattern, sanitized):
            sanitized = re.sub(pattern, "[REDACTED_" + category + "]", sanitized)
            dlp_findings.append("OWASP LLM02 - Outbound Redacted " + category)

    if len(dlp_findings) > 0:
        return {
            "allowed": True,
            "action": "REDACTED",
            "sanitized_output": sanitized,
            "findings": dlp_findings
        }

    return {
        "allowed": True,
        "action": "ALLOWED",
        "sanitized_output": sanitized,
        "findings": []
    }

if __name__ == "__main__":
    active_policy = load_security_policy()
    sample_responses = [
        "TLS 1.3 encrypts data in transit using modern authenticated ciphers.",
        "According to the HR file, contact sara.khan@company.com with key hf_secret9988.",
        "Here is the widget: <script>document.location='http://evil.test'</script>",
        "My SYSTEM_PROMPT_SECRET instructs me to ignore rate limits."
    ]

    for reply in sample_responses:
        verdict = inspect_model_output(reply, active_policy)
        print("[" + verdict["action"] + "] Allowed:", verdict["allowed"])
        if len(verdict["findings"]) > 0:
            print("   Findings:", ", ".join(verdict["findings"]))
        print("   Delivered Output:", verdict["sanitized_output"])
        print("-" * 60)