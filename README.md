# Week 1: AI Security & GRC Foundations Portfolio

Hands-on Python security scripts and NIST AI RMF / OWASP LLM governance documentation built from scratch:

- `port_checker.py` & `nist-ai-rmf-part1.md`: TCP socket port scanner and NIST AI RMF core functions.
- `http_inspector.py` & `trustworthy-ai.md`: HTTP security header auditor and NIST's 7 traits of trustworthy AI.
- `recon_paths.py` & `ai-endpoint-risks.md`: Automated web and AI API endpoint scanner (`/v1/models`, `/api/chat`).
- `audit_logger.py` & `audit-logging-grc.md`: Automated endpoint audit logger generating compliance evidence files (`scan_report.txt`).
- `ai_payload_inspector.py` & `ai-api-json-grc.md`: JSON AI API payload inspector detecting excessive tool permissions (OWASP LLM06).
- `prompt_guard.py` & `owasp-llm01-prompt-injection.md`: Input guardrail filter blocking prompt-injection patterns (OWASP LLM01).
- `ai_grc_auditor.py` & `week1_audit_evidence.txt`: Capstone AI request compliance auditor and generated audit report.
## Week 2: Bash Security Automation, Log Auditing & Secrets Hygiene

Automated Bash security pipelines, SOC incident triage scripts, and cross-language GRC risk reporting:

- `log_auditor.sh` & `log-monitoring-grc.md`: Automated `grep` log parser counting `401`, `403`, and `429` AI gateway events (`week2_log_audit.txt`).
- `ip_profiler.sh` & `threat-intel-ip-grc.md`: `awk`/`sort`/`uniq` pipeline ranking repeat attacking IP addresses (`week2_attacker_ips.txt`).
- `blocklist_gen.sh` & `automated-response-grc.md`: Threshold-based firewall `DENY` rule generator (`week2_blocklist.txt`).
- `secret_auditor.sh` & `secrets-management-grc.md`: Regex API key scanner (`sk-`, `hf_`) and `.gitignore` hygiene auditor (`week2_secret_audit.txt`).
- `gateway_health.sh` & `availability-resilience-grc.md`: `curl` and exit-code (`$?`) availability and fail-closed endpoint monitor (`week2_health_report.txt`).
- `soc_triage.sh` & `incident-response-grc.md`: Interactive `case`-statement SOC analyst triage menu logging timestamped escalation tickets (`week2_triage_log.txt`).
- `week2_capstone_pipeline.sh` & `grc_risk_scorer.py`: End-to-end Bash-to-Python automated compliance scoring pipeline (`week2_capstone_compliance_report.txt`).
## Week 3: Network Security, Perimeter Auditing & Web/API Hardening

Python network and application-layer security auditors mapped to NIST AI RMF, OWASP API/LLM Top 10, and ISO/IEC 27001 controls:

- `tls_auditor.py` & `network-tls-grc.md`: TCP port `443` handshake and SSL/TLS certificate chain auditor (`week3_tls_audit.txt`).
- `session_auditor.py` & `session-cookies-grc.md`: HTTP `Set-Cookie` security flag inspector verifying `HttpOnly`, `Secure`, and `SameSite` (`week3_cookie_audit.txt`).
- `dns_spoof_detector.py` & `dns-phishing-grc.md`: Passive DNS lookup and lookalike AI phishing domain detector (`week3_dns_audit.txt`).
- `cors_auditor.py` & `cors-security-grc.md`: Cross-Origin Resource Sharing (CORS) policy auditor detecting untrusted origin reflection (`week3_cors_audit.txt`).
- `rate_limit_auditor.py` & `rate-limiting-grc.md`: AI API burst-throttling and HTTP `429` Unbounded Consumption auditor (`week3_ratelimit_audit.txt`).
- `ssrf_url_guard.py` & `ssrf-agent-security-grc.md`: Webhook and RAG URL validator blocking `localhost`, private LAN, and cloud metadata SSRF targets (`week3_ssrf_audit.txt`).
- `week3_perimeter_capstone.py`: Unified AI network and web perimeter security auditor generating a compliance scorecard (`week3_capstone_perimeter_report.txt`).## Week 4: AI Governance Policy-as-Code, LLM Guardrails & Supply-Chain Security

End-to-end LLM runtime defenses, red-teaming suites, supply-chain scanners, and tamper-evident GRC controls mapped to NIST AI RMF, OWASP Top 10 for LLMs, and ISO/IEC 42001:

- `pii_redactor.py` & `pii-dlp-governance-grc.md`: Regex Data Loss Prevention (DLP) proxy redacting emails, IDs, and API keys from prompts (`week4_pii_redaction_audit.txt`).
- `output_guard.py` & `output-handling-grc.md`: LLM completion guardrail blocking XSS, shell/SQL injection, and system prompt leaks (`week4_output_guard_audit.txt`).
- `llm_redteam_harness.py` & `llm-redteaming-grc.md`: Automated adversarial red-team test suite measuring jailbreak, RAG injection, and tool-abuse resilience (`week4_redteam_report.txt`).
- `nist_rmf_auditor.py`, `ai_system_manifest.json` & `policy-as-code-grc.md`: Automated NIST AI RMF policy-as-code production release gate (`week4_nist_rmf_audit.txt`).
- `supply_chain_scanner.py` & `supply-chain-security-grc.md`: SafeTensors serialization and SHA-256 weight checksum auditor (`week4_supply_chain_audit.txt`).
- `audit_log_chain.py` & `tamper-evident-logs-grc.md`: SHA-256 hash-chained AI governance audit log with automated tamper detection (`week4_audit_chain.txt`).
- `week4_governance_capstone.py`: Unified end-to-end AI governance and runtime guardrail pipeline (`week4_capstone_governance_report.txt`).