import json

with open("ai_system_manifest.json", "r") as manifest_file:
    system_data = json.load(manifest_file)

policy_rules = [
    ("GOVERN", "owner_assigned", "Accountable AI system owner assigned"),
    ("MAP", "human_in_the_loop", "Human-in-the-loop oversight configured"),
    ("MEASURE", "redteam_passed", "Pre-deployment adversarial red-team suite passed"),
    ("MANAGE", "pii_dlp_enabled", "Input PII and secret DLP redaction active"),
    ("MANAGE", "output_guard_enabled", "Runtime LLM output safety guardrail active"),
    ("MANAGE", "audit_logging_enabled", "Immutable prompt and response audit logging enabled")
]

passed = 0
total = len(policy_rules)

with open("week4_nist_rmf_audit.txt", "w") as report:
    header = "WEEK 4 DAY 4: NIST AI RMF POLICY-AS-CODE COMPLIANCE AUDIT\n"
    divider = "=========================================================\n"
    target_info = "Target System: " + system_data["system_name"] + " (Risk Tier: " + system_data["risk_tier"] + ")\n\n"
    print(header + divider + target_info.strip())
    report.write(header + divider + target_info)

    for function_name, control_key, description in policy_rules:
        is_compliant = system_data.get(control_key, False)
        if is_compliant:
            passed += 1
            line = "[PASS] [" + function_name + "] " + description
        else:
            line = "[FAIL] [" + function_name + "] " + description
        print(line)
        report.write(line + "\n")

    score = int((passed / total) * 100)
    if passed == total:
        decision = "APPROVED FOR PRODUCTION"
    else:
        decision = "BLOCKED FOR PRODUCTION - Remediate Failed Controls"

    footer = "\nNIST AI RMF Compliance Score: " + str(passed) + "/" + str(total) + " (" + str(score) + "%)\nRelease Gate Decision: " + decision
    print(footer)
    report.write(footer + "\n")

print("\nSaved audit evidence to week4_nist_rmf_audit.txt")