# AI Security & GRC Note: LLM Output Validation & System Prompt Protection

- Downstream Execution Risk (OWASP Top 10 for LLMs - LLM05 Improper Output Handling): Treating LLM completions as trusted code or HTML enables Cross-Site Scripting (XSS), SQL injection, and remote command execution when outputs render in browsers or pass to automated agent tools.
- Confidentiality & IP Risk (OWASP LLM07 System Prompt Leakage): Unfiltered model responses can expose proprietary system instructions, internal API structures, and security bypass logic.
- Preventive Controls (NIST AI RMF - Manage & OWASP ASVS): Enforce zero-trust output validation before rendering or executing LLM responses, HTML-encode frontend outputs, and block known system-prompt markers from leaving the inference layer.
- Audit Evidence: Retaining blocked output telemetry provides measurable proof of active runtime guardrails for AI governance audits.