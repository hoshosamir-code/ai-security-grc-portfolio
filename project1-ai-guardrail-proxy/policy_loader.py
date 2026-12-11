import json
import os

def load_security_policy(config_path="policy_config.json"):
    if not os.path.exists(config_path):
        raise FileNotFoundError("Missing security policy file: " + config_path)

    with open(config_path, "r", encoding="utf-8") as config_file:
        policy = json.load(config_file)

    required_sections = [
        "proxy_name",
        "enforcement_mode",
        "blocked_injection_phrases",
        "ssrf_blocked_hosts",
        "pii_regex_rules",
        "blocked_output_tokens"
    ]

    for section in required_sections:
        if section not in policy:
            raise ValueError("Invalid policy config - missing section: " + section)

    return policy

if __name__ == "__main__":
    loaded_policy = load_security_policy()
    print("Loaded Policy:", loaded_policy["proxy_name"], "v" + loaded_policy["version"])
    print("Enforcement Mode:", loaded_policy["enforcement_mode"])
    print("Injection Signatures Loaded:", len(loaded_policy["blocked_injection_phrases"]))
    print("PII/Secret DLP Rules Loaded:", len(loaded_policy["pii_regex_rules"]))
    print("SSRF Blocked Prefixes Loaded:", len(loaded_policy["ssrf_blocked_hosts"]))
    print("Output Filter Tokens Loaded:", len(loaded_policy["blocked_output_tokens"]))