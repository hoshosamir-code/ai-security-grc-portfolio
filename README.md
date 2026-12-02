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