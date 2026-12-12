from control_loader import load_compliance_rulebook
from evidence_collector import load_target_system, collect_all_evidence
from risk_register import (
    calculate_compliance_posture,
    build_prioritized_risk_register,
    export_risk_registers
)

def run_full_audit(rulebook, target, export_files=True):
    findings = collect_all_evidence(rulebook, target)
    posture = calculate_compliance_posture(findings)
    register = build_prioritized_risk_register(target, findings, posture)

    print("\n======================================================================")
    print("  AUDIT REPORT: " + target["system_name"] + " (" + target["system_id"] + ")")
    print("  Environment: " + target["environment"] + " | Risk Tier: " + target["risk_tier"])
    print("======================================================================")

    for item in findings:
        tag = "[PASS]" if item["passed"] else "[FAIL]"
        print(
            tag + " " + item["control_id"]
            + " (" + item["nist_rmf"] + " / ISO " + item["iso_42001"] + ")"
            + " - " + item["title"]
        )
        print("       Evidence: " + item["evidence"])

    print("-" * 70)
    print(
        "Weighted Compliance Score: "
        + str(posture["earned_points"]) + "/" + str(posture["total_points"])
        + " pts (" + str(posture["score_percent"]) + "%)"
    )
    print(
        "Controls Passed: " + str(posture["passed_controls"])
        + " | Failed: " + str(posture["failed_controls"])
        + " (Critical Gaps: " + str(posture["critical_failures"]) + ")"
    )
    print("Release Gate Decision: " + posture["release_decision"])

    if export_files:
        export_risk_registers(register)
        print("\n[Exported] executive_risk_register.json and executive_risk_register.md")

    return register

def print_prioritized_risks(register):
    risks = register["prioritized_risks"]
    print("\n=== PRIORITIZED OPEN RISK REGISTER ===")
    if len(risks) == 0:
        print("No open risks. System satisfies all NIST AI RMF and ISO/IEC 42001 controls.")
        return

    for risk in risks:
        print(
            risk["risk_id"] + " [" + risk["severity"] + "] "
            + risk["control_id"] + " (" + risk["nist_rmf"] + " / ISO " + risk["iso_42001"] + ")"
        )
        print("   Title: " + risk["title"])
        print("   Finding: " + risk["finding_evidence"])
        print("   Remediation: " + risk["remediation_action"])

def run_remediation_simulation(rulebook, target):
    baseline_findings = collect_all_evidence(rulebook, target)
    baseline_posture = calculate_compliance_posture(baseline_findings)

    # Create an in-memory copy so target_ai_deployment.json remains unchanged on disk
    simulated_target = dict(target)
    simulated_target["kill_switch_configured"] = True
    simulated_target["redteam_suite_passed"] = True
    simulated_target["redteam_pass_rate"] = 100
    simulated_target["model_artifact_file"] = "copilot_embeddings_v2.safetensors"

    sim_findings = collect_all_evidence(rulebook, simulated_target)
    sim_posture = calculate_compliance_posture(sim_findings)

    print("\n=== WHAT-IF REMEDIATION IMPACT SIMULATION ===")
    print("Simulated Fixes Applied:")
    print("  1. [GRC-03] Enabled emergency kill-switch alongside Human-in-the-Loop")
    print("  2. [GRC-04] Completed adversarial red-team suite at 100% pass rate")
    print("  3. [GRC-08] Migrated model artifact from .pkl to verified .safetensors")
    print("-" * 70)
    print(
        "BEFORE Remediation: "
        + str(baseline_posture["score_percent"]) + "% -> "
        + baseline_posture["release_decision"]
    )
    print(
        "AFTER  Remediation: "
        + str(sim_posture["score_percent"]) + "% -> "
        + sim_posture["release_decision"]
    )

def main():
    rulebook = load_compliance_rulebook()
    target = load_target_system()
    latest_register = None

    print("======================================================================")
    print("  " + rulebook["engine_name"] + " v" + rulebook["version"])
    print("  Frameworks: " + " | ".join(rulebook["frameworks"]))
    print("======================================================================")

    while True:
        print("\n=== GRC ENGINE CONTROL MENU ===")
        print("1) Run Full NIST AI RMF & ISO 42001 Compliance Audit")
        print("2) View Prioritized Open Risk Register")
        print("3) Run What-If Remediation Impact Simulator")
        print("4) Exit Compliance Engine")
        choice = input("Select option [1-4]: ").strip()

        if choice == "1":
            latest_register = run_full_audit(rulebook, target, export_files=True)
        elif choice == "2":
            if latest_register is None:
                latest_register = run_full_audit(rulebook, target, export_files=False)
            print_prioritized_risks(latest_register)
        elif choice == "3":
            run_remediation_simulation(rulebook, target)
        elif choice == "4":
            print("Shutting down AegisGRC Compliance Engine.")
            break
        else:
            print("Invalid selection. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()