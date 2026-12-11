import hashlib

trusted_sources = ["internal-registry", "verified-hf-hub"]
unsafe_extensions = (".pkl", ".pickle", ".pt", ".bin")

approved_hash = hashlib.sha256(b"CLEAN_MODEL_WEIGHTS_V1").hexdigest()

model_artifacts = [
    {
        "name": "enterprise-embedder-v1",
        "filename": "embedder_v1.safetensors",
        "source": "internal-registry",
        "raw_bytes": b"CLEAN_MODEL_WEIGHTS_V1"
    },
    {
        "name": "community-sentiment-bot",
        "filename": "sentiment_weights.pkl",
        "source": "verified-hf-hub",
        "raw_bytes": b"CLEAN_MODEL_WEIGHTS_V1"
    },
    {
        "name": "hr-resume-ranker",
        "filename": "resume_ranker.safetensors",
        "source": "unknown-public-mirror",
        "raw_bytes": b"CLEAN_MODEL_WEIGHTS_V1"
    },
    {
        "name": "finance-summarizer-v2",
        "filename": "finance_v2.safetensors",
        "source": "internal-registry",
        "raw_bytes": b"TAMPERED_MODEL_WEIGHTS_V1"
    }
]

def audit_model_artifact(artifact):
    name = artifact["name"]
    filename = artifact["filename"].lower()
    source = artifact["source"].lower()
    actual_hash = hashlib.sha256(artifact["raw_bytes"]).hexdigest()

    if source not in trusted_sources:
        return "FAIL [Untrusted Source '" + source + "']: " + name

    if filename.endswith(unsafe_extensions):
        return "CRITICAL FAIL [Unsafe Pickle Format '" + filename + "' - RCE Risk]: " + name

    if actual_hash != approved_hash:
        return "CRITICAL FAIL [SHA-256 Checksum Mismatch - Tampered Weights]: " + name

    return "PASS [Verified SafeTensors + SHA-256 Match]: " + name + " (" + actual_hash[:12] + "...)"

with open("week4_supply_chain_audit.txt", "w") as report:
    report.write("WEEK 4 DAY 5: AI MODEL SUPPLY-CHAIN & SERIALIZATION AUDIT\n")
    report.write("=========================================================\n")
    for item in model_artifacts:
        result = audit_model_artifact(item)
        print(result)
        report.write(result + "\n")

print("\nSaved audit evidence to week4_supply_chain_audit.txt")