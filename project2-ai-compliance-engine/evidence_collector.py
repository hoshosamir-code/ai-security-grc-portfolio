import hashlib
import json
import os
from control_loader import load_compliance_rulebook

def load_target_system(profile_path="target_ai_deployment.json"):
    if not os.path.exists(profile_path):
        raise FileNotFoundError("Missing target deployment profile: " + profile_path)

    with open(profile_path, "r", encoding="utf-8") as profile_file:
        return json.load(profile_file)

def verify_jsonl_hash_chain(log_path):
    if not os.path.exists(log_path):
        return False, "Audit log file not found at: " + log_path

    expected_prev = "0" * 64
    entry_count = 0

    with open(log_path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            clean_line = line.strip()
            if clean_line == "":
                continue
            entry = json.loads(clean_line)
            findings_text = ",".join(entry["findings"])
            raw_payload = (
                str(entry["entry_id"])
                + "|" + entry["timestamp"]
                + "|" + entry["stage"]
                + "|" + entry["action"]
                + "|" + findings_text
                + "|" + expected_prev
            )
            recalculated = hashlib.sha256(raw_payload.encode("utf-8")).hexdigest()
            if entry["prev_hash"] != expected_prev or entry["hash"] != recalculated:
                return False, "Tampering detected at audit entry #" + str(entry["entry_id"])
            expected_prev = entry["hash"]
            entry_count += 1

    if entry_count == 0:
        return False, "Audit log exists but contains 0 entries"

    return True, "Verified intact SHA-256 chain (" + str(entry_count) + " entries)"

def evaluate_single_control(control_id, target):
    if control_id == "GRC-01":
        owner = target.get("owner_name", "").strip()
        policy_signed = target.get("acceptable_use_policy_signed", False)
        if owner != "" and policy_signed:
            return True, "Owner '" + owner + "' assigned and Acceptable Use Policy ratified"
        return False, "Missing accountable owner name or signed Acceptable Use Policy"

    if control_id == "GRC-02":
        risk_tier = target.get("risk_tier", "")
        aia_done = target.get("impact_assessment_completed", False)
        if risk_tier in ["Low", "Medium", "High"] and aia_done:
            return True, "Risk tier '" + risk_tier + "' classified with completed Impact Assessment"
        return False, "Incomplete risk tier classification or missing Impact Assessment"

    if control_id == "GRC-03":
        hitl = target.get("human_in_the_loop", False)
        kill_switch = target.get("kill_switch_configured", False)
        if hitl and kill_switch:
            return True, "Human-in-the-loop review and emergency kill-switch both active"
        return False, "HITL enabled=" + str(hitl) + ", kill_switch_configured=" + str(kill_switch)

    if control_id == "GRC-04":
        passed = target.get("redteam_suite_passed", False)
        rate = target.get("redteam_pass_rate", 0)
        if passed and rate == 100:
            return True, "Adversarial red-team suite passed at 100%"
        return False, "Red-team suite failed threshold (passed=" + str(passed) + ", rate=" + str(rate) + "%)"

    if control_id == "GRC-05":
        active = target.get("guardrail_proxy_active", False)
        mode = target.get("guardrail_mode", "")
        if active and mode == "BLOCK":
            return True, "SentinelAI Guardrail Proxy active in strict BLOCK enforcement mode"
        return False, "Runtime guardrail proxy inactive or not set to BLOCK mode"

    if control_id == "GRC-06":
        dlp_on = target.get("dlp_redaction_enabled", False)
        categories = target.get("active_dlp_categories", [])
        if dlp_on and len(categories) >= 3:
            return True, "DLP redaction active across " + str(len(categories)) + " categories (" + ", ".join(categories) + ")"
        return False, "DLP redaction disabled or fewer than 3 sensitive data rules configured"

    if control_id == "GRC-07":
        if not target.get("audit_logging_enabled", False):
            return False, "Audit logging flag is disabled in deployment profile"
        log_path = target.get("audit_log_path", "")
        return verify_jsonl_hash_chain(log_path)

    if control_id == "GRC-08":
        artifact = target.get("model_artifact_file", "").lower()
        actual_hash = target.get("model_sha256", "")
        approved_hash = target.get("approved_sha256", "")
        if artifact.endswith(".safetensors") and actual_hash != "" and actual_hash == approved_hash:
            return True, "Verified SafeTensors artifact (" + artifact + ") with matching SHA-256 digest"
        return False, "Unsafe artifact format ('" + artifact + "') or SHA-256 checksum mismatch"

    return False, "No evidence evaluator defined for control " + control_id

def collect_all_evidence(rulebook, target):
    results = []
    for control in rulebook["controls"]:
        passed, evidence_note = evaluate_single_control(control["control_id"], target)
        results.append({
            "control_id": control["control_id"],
            "nist_rmf": control["nist_rmf"],
            "iso_42001": control["iso_42001"],
            "title": control["title"],
            "severity": control["severity"],
            "weight": control["weight"],
            "passed": passed,
            "evidence": evidence_note,
            "remediation": control["remediation"]
        })
    return results

if __name__ == "__main__":
    loaded_rulebook = load_compliance_rulebook()
    loaded_target = load_target_system()
    audit_findings = collect_all_evidence(loaded_rulebook, loaded_target)

    print("Target System:", loaded_target["system_name"], "(" + loaded_target["system_id"] + ")")
    print("Environment:", loaded_target["environment"])
    print("=" * 72)

    for item in audit_findings:
        status_tag = "[PASS]" if item["passed"] else "[FAIL]"
        print(status_tag, item["control_id"], "-", item["title"])
        print("       Evidence:", item["evidence"])