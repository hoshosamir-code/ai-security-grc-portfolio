# AI Security & GRC Note: Tamper-Evident AI Audit Trails & Non-Repudiation

- Log Integrity & Insider Threat Risk (NIST AI RMF - Govern & Manage & ISO/IEC 27001 A.8.15): Audit logs recording prompt-injection blocks, PII redactions, and model deployment approvals are prime targets for attackers or malicious insiders attempting to erase forensic evidence.
- Cryptographic Hash Chaining: Linking each log entry's SHA-256 digest to the previous entry's hash provides mathematical tamper evidence, immediately pinpointing any modified or deleted record during compliance audits.
- Audit Readiness: Exporting hash-chained audit logs alongside automated integrity verification reports establishes non-repudiation for SOC 2, ISO/IEC 42001, and regulatory incident investigations.