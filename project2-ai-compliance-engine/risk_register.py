import json
from datetime import datetime
from control_loader import load_compliance_rulebook
from evidence_collector import load_target_system, collect_all_evidence

SEVERITY_RANK = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4
}

def calculate_compliance_posture(findings):
    total_points = sum(item["weight"] for item in findings)
    earned_points = sum(item["weight"] for item in findings if item["passed"])
    score_percent = round((earned_points / total_points) * 100, 1) if total_points > 0 else 0.0

    passed_count = sum(1 for item in findings if item["passed"])
    failed_items = [item for item in findings if not item["passed"]]
    critical_failures = sum(1 for item in failed_items if item["severity"] == "Critical")

    if critical_failures > 0:
        release_decision = "BLOCKED - Critical Control Gaps Present"
    elif score_percent < 85.0:
        release_decision = "CONDITIONAL HOLD - Score Below 85% Threshold"
    else:
        release_decision = "APPROVED FOR PRODUCTION"

    return {
        "earned_points": earned_points,
        "total_points": total_points,
        "score_percent": score_percent,
        "passed_controls": passed_count,
        "failed_controls": len(failed_items),
        "critical_failures": critical_failures,
        "release_decision": release_decision
    }

def build_prioritized_risk_register(target, findings, posture):
    failed_items = [item for item in findings if not item["passed"]]
    sorted_failures = sorted(
        failed_items,
        key=lambda item: (SEVERITY_RANK.get(item["severity"], 99), -item["weight"])
    )

    risk_entries = []
    for index, gap in enumerate(sorted_failures, start=1):
        risk_entries.append({
            "risk_id": "RISK-" + str(index).zfill(2),
            "control_id": gap["control_id"],
            "nist_rmf": gap["nist_rmf"],
            "iso_42001": gap["iso_42001"],
            "severity": gap["severity"],
            "weight_lost": gap["weight"],
            "title": gap["title"],
            "finding_evidence": gap["evidence"],
            "remediation_action": gap["remediation"],
            "status": "OPEN"
        })

    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "system_id": target["system_id"],
        "system_name": target["system_name"],
        "environment": target["environment"],
        "risk_tier": target["risk_tier"],
        "posture_summary": posture,
        "prioritized_risks": risk_entries,
        "control_evaluations": findings
    }

def export_risk_registers(register, json_path="executive_risk_register.json", md_path="executive_risk_register.md"):
    with open(json_path, "w", encoding="utf-8") as json_file:
        json.dump(register, json_file, indent=2)

    posture = register["posture_summary"]
    with open(md_path, "w", encoding="utf-8") as md_file:
        md_file.write("# Executive AI Governance & Compliance Risk Register\n\n")
        md_file.write("- **System Name:** " + register["system_name"] + " (`" + register["system_id"] + "`)\n")
        md_file.write("- **Environment & Risk Tier:** " + register["environment"] + " | " + register["risk_tier"] + "\n")
        md_file.write("- **Audit Timestamp:** " + register["generated_at"] + "\n")
        md_file.write("- **Weighted Compliance Score:** " + str(posture["earned_points"]) + "/" + str(posture["total_points"]) + " pts (" + str(posture["score_percent"]) + "%)\n")
        md_file.write("- **Release Gate Decision:** **" + posture["release_decision"] + "**\n\n")

        md_file.write("## Prioritized Open Risks\n\n")
        if len(register["prioritized_risks"]) == 0:
            md_file.write("No open compliance gaps detected. All NIST AI RMF and ISO/IEC 42001 controls passed.\n")
        else:
            md_file.write("| Risk ID | Control | Frameworks | Severity | Finding | Required Remediation |\n")
            md_file.write("| :--- | :--- | :--- | :--- | :--- | :--- |\n")
            for risk in register["prioritized_risks"]:
                frameworks = risk["nist_rmf"] + " / ISO " + risk["iso_42001"]
                row = (
                    "| " + risk["risk_id"]
                    + " | " + risk["control_id"]
                    + " | " + frameworks
                    + " | **" + risk["severity"] + "**"
                    + " | " + risk["finding_evidence"]
                    + " | " + risk["remediation_action"] + " |\n"
                )
                md_file.write(row)

if __name__ == "__main__":
    rulebook = load_compliance_rulebook()
    target_system = load_target_system()
    findings = collect_all_evidence(rulebook, target_system)
    posture = calculate_compliance_posture(findings)
    register = build_prioritized_risk_register(target_system, findings, posture)
    export_risk_registers(register)

    print("System Audited:", register["system_name"], "(" + register["system_id"] + ")")
    print("Weighted Score:", str(posture["earned_points"]) + "/" + str(posture["total_points"]), "(" + str(posture["score_percent"]) + "%)")
    print("Release Decision:", posture["release_decision"])
    print("-" * 70)
    for risk in register["prioritized_risks"]:
        print(risk["risk_id"] + " [" + risk["severity"] + "] " + risk["control_id"] + " - " + risk["title"])
        print("   Action:", risk["remediation_action"])
    print("\nExported executive_risk_register.json and executive_risk_register.md")