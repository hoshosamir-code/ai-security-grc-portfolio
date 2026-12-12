import json
import os

def load_compliance_rulebook(rulebook_path="compliance_controls.json"):
    if not os.path.exists(rulebook_path):
        raise FileNotFoundError("Missing compliance rulebook: " + rulebook_path)

    with open(rulebook_path, "r", encoding="utf-8") as rule_file:
        rulebook = json.load(rule_file)

    required_top_keys = ["engine_name", "version", "frameworks", "controls"]
    for key in required_top_keys:
        if key not in rulebook:
            raise ValueError("Invalid rulebook - missing top-level section: " + key)

    required_control_keys = [
        "control_id",
        "nist_rmf",
        "iso_42001",
        "title",
        "severity",
        "weight",
        "remediation"
    ]

    seen_ids = []
    for control in rulebook["controls"]:
        for req_key in required_control_keys:
            if req_key not in control:
                raise ValueError("Control entry missing required field: " + req_key)

        cid = control["control_id"]
        if cid in seen_ids:
            raise ValueError("Duplicate control_id detected: " + cid)
        seen_ids.append(cid)

        if not isinstance(control["weight"], int) or control["weight"] <= 0:
            raise ValueError("Invalid weight for control " + cid + ": must be a positive integer")

    return rulebook

if __name__ == "__main__":
    data = load_compliance_rulebook()
    total_weight = sum(item["weight"] for item in data["controls"])
    print("Loaded Engine:", data["engine_name"], "v" + data["version"])
    print("Mapped Frameworks:", ", ".join(data["frameworks"]))
    print("Total Controls Loaded:", len(data["controls"]))
    print("Total Compliance Score Weight:", total_weight, "points")
    print("-" * 65)
    for item in data["controls"]:
        print(
            item["control_id"]
            + " | NIST: " + item["nist_rmf"]
            + " | ISO 42001: " + item["iso_42001"]
            + " | " + item["severity"] + " (" + str(item["weight"]) + " pts)"
        )