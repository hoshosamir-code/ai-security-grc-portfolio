import hashlib
import json
import os
from datetime import datetime

def compute_entry_hash(entry_id, timestamp, stage, action, findings, prev_hash):
    findings_text = ",".join(findings)
    raw_payload = str(entry_id) + "|" + timestamp + "|" + stage + "|" + action + "|" + findings_text + "|" + prev_hash
    return hashlib.sha256(raw_payload.encode("utf-8")).hexdigest()

def append_audit_event(stage, action, findings, log_path="proxy_audit_chain.jsonl"):
    prev_hash = "0" * 64
    next_id = 1

    if os.path.exists(log_path):
        with open(log_path, "r", encoding="utf-8") as existing_file:
            lines = [line.strip() for line in existing_file if line.strip() != ""]
            if len(lines) > 0:
                last_entry = json.loads(lines[-1])
                prev_hash = last_entry["hash"]
                next_id = last_entry["entry_id"] + 1

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry_hash = compute_entry_hash(next_id, timestamp, stage, action, findings, prev_hash)

    record = {
        "entry_id": next_id,
        "timestamp": timestamp,
        "stage": stage,
        "action": action,
        "findings": findings,
        "prev_hash": prev_hash,
        "hash": entry_hash
    }

    with open(log_path, "a", encoding="utf-8") as log_file:
        log_file.write(json.dumps(record) + "\n")

    return record

def verify_audit_log(log_path="proxy_audit_chain.jsonl"):
    if not os.path.exists(log_path):
        return False, "Audit log file not found: " + log_path

    expected_prev = "0" * 64
    verified_count = 0

    with open(log_path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            clean_line = line.strip()
            if clean_line == "":
                continue
            entry = json.loads(clean_line)
            recalculated = compute_entry_hash(
                entry["entry_id"],
                entry["timestamp"],
                entry["stage"],
                entry["action"],
                entry["findings"],
                expected_prev
            )
            if entry["prev_hash"] != expected_prev or entry["hash"] != recalculated:
                return False, "CRITICAL ALERT: Tampering detected at audit entry #" + str(entry["entry_id"]) + "!"
            expected_prev = entry["hash"]
            verified_count += 1

    return True, "PASS: Verified " + str(verified_count) + " SHA-256 hash-chained JSON log entries."

if __name__ == "__main__":
    test_log = "test_audit_chain.jsonl"
    if os.path.exists(test_log):
        os.remove(test_log)

    append_audit_event("INPUT", "ALLOWED", [], test_log)
    append_audit_event("INPUT", "REDACTED", ["OWASP LLM02 - Redacted EMAIL"], test_log)
    append_audit_event("OUTPUT", "BLOCKED", ["OWASP LLM05/LLM07 - Blocked Output Token ('<script>')"], test_log)

    is_valid, message = verify_audit_log(test_log)
    print(message)
    with open(test_log, "r", encoding="utf-8") as f:
        for row in f:
            print("  ", row.strip())