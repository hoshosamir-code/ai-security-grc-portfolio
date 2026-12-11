# Project 1: SentinelAI Guardrail & Data Loss Prevention (DLP) Proxy

A modular, configuration-driven Python security gateway that inspects LLM ingress prompts and egress completions, blocks prompt injections and SSRF targets, redacts PII/API secrets, and records tamper-evident SHA-256 hash-chained JSON Lines audit logs.

## Architecture & Modules

1. **`policy_config.json` & `policy_loader.py`**: Externalized JSON security rulebook with fail-closed schema validation.
2. **`input_guard.py`**: 3-layer ingress filter blocking prompt injections (OWASP LLM01), internal/metadata SSRF URLs, and masking emails, national IDs, and API keys (OWASP LLM02).
3. **`output_guard.py`**: 2-layer egress filter blocking XSS/command injections (OWASP LLM05) and system prompt leaks (OWASP LLM07), plus outbound PII redaction.
4. **`audit_logger.py`**: Append-only SHA-256 hash-chained `.jsonl` logger (`proxy_audit_chain.jsonl`) with cryptographic tamper verification.
5. **`proxy_gateway.py`**: Interactive CLI gateway orchestrator with live session security telemetry.

## Governance & Framework Alignment

- **OWASP Top 10 for LLM Applications**: Mitigates LLM01 (Prompt Injection), LLM02 (Sensitive Information Disclosure), LLM05 (Improper Output Handling), and LLM07 (System Prompt Leakage).
- **NIST AI RMF (Manage & Measure)**: Enforces runtime technical guardrails, DLP controls, and immutable forensic audit trails.

## Quickstart

```bash
cd project1-ai-guardrail-proxy
python proxy_gateway.py