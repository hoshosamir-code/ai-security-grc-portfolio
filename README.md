# AI Security & Governance, Risk, and Compliance (GRC) Portfolio

**Author:** Hossam Amir (`@hoshosamir-code`)  
**Focus Areas:** AI Runtime Security, LLM Guardrails, Automated GRC Auditing, Shadow AI Discovery, Policy-as-Code  
**Frameworks & Standards:** NIST AI RMF 1.0 | ISO/IEC 42001:2023 | OWASP Top 10 for LLM Applications

A hands-on engineering and governance portfolio demonstrating how high-level AI risk frameworks translate into modular, testable Python security tooling, automated compliance evidence collectors, and tamper-evident audit trails.

---

## Featured End-to-End Security & GRC Projects

| Project | Folder | Core Capabilities | Governance & Threat Alignment |
| :--- | :--- | :--- | :--- |
| **1. SentinelAI Guardrail & DLP Proxy** | [`project1-ai-guardrail-proxy/`](./project1-ai-guardrail-proxy) | Config-driven ingress/egress LLM gateway blocking prompt injections and SSRF URLs, redacting PII/API keys via regex DLP, and writing SHA-256 hash-chained `.jsonl` audit logs. | **OWASP** LLM01, LLM02, LLM05, LLM07<br>**NIST AI RMF** Manage & Measure |
| **2. AegisGRC Compliance Engine** | [`project2-ai-compliance-engine/`](./project2-ai-compliance-engine) | Unified Control Framework auditing 8 weighted controls across NIST AI RMF and ISO/IEC 42001, verifying live cryptographic logs, generating executive risk registers, and simulating remediation impact. | **NIST AI RMF 1.0** (Govern, Map, Measure, Manage)<br>**ISO/IEC 42001:2023** Annex A |
| **3. ShadowLens AI Discovery Scanner** | [`project3-shadow-ai-scanner/`](./project3-shadow-ai-scanner) | Two-stage TCP socket and HTTP route prober detecting unauthorized local LLM engines (Ollama, vLLM, LM Studio, LocalAI, TGI, Triton), auditing auth/rate-limit posture, and exporting asset inventories. | **NIST AI RMF** MAP 1.1<br>**ISO/IEC 42001** A.4.2<br>**OWASP** LLM10 & API9 |

---

## Repository Architecture

```text
ai-security-portfolio/
├── project1-ai-guardrail-proxy/      # Multi-file LLM DLP & runtime guardrail gateway
│   ├── policy_config.json            # Externalized security signatures & regex DLP rules
│   ├── policy_loader.py              # Fail-closed JSON schema & configuration validator
│   ├── input_guard.py                # 3-layer ingress filter (LLM01, SSRF, LLM02 DLP)
│   ├── output_guard.py               # 2-layer egress filter (LLM05 XSS/shell, LLM07, DLP)
│   ├── audit_logger.py               # Append-only SHA-256 hash-chained JSONL audit logger
│   └── proxy_gateway.py              # Interactive CLI proxy orchestrator & telemetry
├── project2-ai-compliance-engine/    # Automated NIST AI RMF & ISO 42001 GRC engine
│   ├── compliance_controls.json      # Weighted 8-control Unified Control Framework
│   ├── control_loader.py             # Rulebook schema, weight, and duplicate-ID validator
│   ├── target_ai_deployment.json     # Target AI deployment system & control manifest
│   ├── evidence_collector.py         # Automated manifest, SafeTensors & log chain auditor
│   ├── risk_register.py              # Weighted risk scorer & JSON/Markdown report exporter
│   └── compliance_engine.py          # Interactive GRC CLI with What-If remediation simulator
├── project3-shadow-ai-scanner/       # Purple-team Shadow AI network & HTTP scanner
│   ├── ai_signatures.json            # Port, route, and payload signatures for 6 LLM engines
│   ├── signature_loader.py           # Signature schema & TCP port range validator
│   ├── endpoint_prober.py            # Two-stage TCP socket & HTTP route fingerprinter
│   ├── exposure_auditor.py           # Auth (401/403), rate-limit (429), and risk escalator
│   └── shadow_scanner.py             # Interactive CLI scanner with multi-threaded mock lab
└── [Weeks 1–4 Foundational Labs]     # 28 standalone Python/Bash scripts & GRC notes
```

---

## Foundational Engineering & GRC Progression (Weeks 1–4)

- **Week 1 — Python Security Fundamentals & Risk Scoring:** Built automated GRC risk calculators, security log parsers, password/secret strength auditors, and structured governance documentation.
- **Week 2 — Network Perimeter & Endpoint Auditing:** Built TCP port scanners, service banner grabbers, HTTP security header analyzers, and Bash automation workflows.
- **Week 3 — Cryptographic Integrity & Threat Modeling:** Implemented SHA-256 file integrity monitors, API authentication auditors, and STRIDE/OWASP threat-modeling scripts.
- **Week 4 — AI Governance Policy-as-Code & Runtime Defenses:** Built regex PII/secret DLP redactors (`pii_redactor.py`), LLM output sanitizers (`output_guard.py`), adversarial red-team harnesses (`llm_redteam_harness.py`), NIST AI RMF manifest gates (`nist_rmf_auditor.py`), SafeTensors model supply-chain scanners (`supply_chain_scanner.py`), and hash-chained audit logs (`audit_log_chain.py`).

---

## Quickstart

Each project is self-contained and runs with standard Python 3:

```bash
# Run Project 1: SentinelAI Guardrail & DLP Proxy
cd project1-ai-guardrail-proxy && python proxy_gateway.py

# Run Project 2: AegisGRC NIST AI RMF & ISO 42001 Compliance Engine
cd project2-ai-compliance-engine && python compliance_engine.py

# Run Project 3: ShadowLens Shadow AI Discovery Scanner
cd project3-shadow-ai-scanner && python shadow_scanner.py
```