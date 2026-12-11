import hashlib

def compute_hash(prev_hash, event_text):
    payload = prev_hash + "|" + event_text
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

def build_audit_chain(events):
    chain = []
    prev_hash = "0" * 64
    for index, event in enumerate(events, start=1):
        curr_hash = compute_hash(prev_hash, event)
        chain.append({
            "id": index,
            "event": event,
            "prev_hash": prev_hash,
            "hash": curr_hash
        })
        prev_hash = curr_hash
    return chain

def verify_audit_chain(chain):
    expected_prev = "0" * 64
    for entry in chain:
        recalculated = compute_hash(expected_prev, entry["event"])
        if entry["prev_hash"] != expected_prev or entry["hash"] != recalculated:
            return False, "CRITICAL ALERT: Log tampering detected at Event #" + str(entry["id"]) + "!"
        expected_prev = entry["hash"]
    return True, "PASS: All " + str(len(chain)) + " audit log entries are intact and verified."

ai_events = [
    "2026-12-11T09:00:00Z | USER: analyst_01 | ACTION: PII_DLP_SCAN | RESULT: REDACTED",
    "2026-12-11T09:02:15Z | USER: guest_88 | ACTION: PROMPT_GATEWAY | RESULT: BLOCKED_INJECTION",
    "2026-12-11T09:05:40Z | USER: admin_02 | ACTION: MODEL_DEPLOY | RESULT: APPROVED_SAFETENSORS",
    "2026-12-11T09:10:05Z | USER: service_rag | ACTION: WEBHOOK_CHECK | RESULT: BLOCKED_SSRF"
]

audit_chain = build_audit_chain(ai_events)
is_valid, status_msg = verify_audit_chain(audit_chain)

with open("week4_audit_chain.txt", "w") as report:
    report.write("WEEK 4 DAY 6: TAMPER-EVIDENT AI GOVERNANCE AUDIT LOG CHAIN\n")
    report.write("==========================================================\n")
    for block in audit_chain:
        line = "Event #" + str(block["id"]) + " | Hash: " + block["hash"][:16] + "... | " + block["event"]
        print(line)
        report.write(line + "\n")

    print("\n[Integrity Check 1 - Original Log] " + status_msg)
    report.write("\n[Integrity Check 1 - Original Log] " + status_msg + "\n")

    # Simulate an insider altering Event #2 to hide a blocked prompt injection
    audit_chain[1]["event"] = "2026-12-11T09:02:15Z | USER: guest_88 | ACTION: PROMPT_GATEWAY | RESULT: ALLOWED"
    is_tampered_valid, tamper_msg = verify_audit_chain(audit_chain)

    print("[Integrity Check 2 - After Unauthorized Edit] " + tamper_msg)
    report.write("[Integrity Check 2 - After Unauthorized Edit] " + tamper_msg + "\n")

print("\nSaved audit evidence to week4_audit_chain.txt")