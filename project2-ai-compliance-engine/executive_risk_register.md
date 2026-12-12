# Executive AI Governance & Compliance Risk Register

- **System Name:** Enterprise-Policy-Copilot (`AI-SYS-2026-04`)
- **Environment & Risk Tier:** Staging-PreProd | High
- **Audit Timestamp:** 2026-12-12 13:30:57
- **Weighted Compliance Score:** 80/130 pts (61.5%)
- **Release Gate Decision:** **BLOCKED - Critical Control Gaps Present**

## Prioritized Open Risks

| Risk ID | Control | Frameworks | Severity | Finding | Required Remediation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RISK-01 | GRC-03 | MAP 3.4 / ISO A.9.3 | **Critical** | HITL enabled=True, kill_switch_configured=False | Configure mandatory human approval workflows and an emergency kill-switch for high-impact decisions. |
| RISK-02 | GRC-04 | MEASURE 2.6 / ISO A.6.2.4 | **Critical** | Red-team suite failed threshold (passed=False, rate=85%) | Execute automated prompt-injection and excessive-agency red-team tests and achieve 100% defense pass rate. |
| RISK-03 | GRC-08 | MAP 4.1 / ISO A.10.2 | **Medium** | Unsafe artifact format ('copilot_embeddings_v2.pkl') or SHA-256 checksum mismatch | Replace unsafe pickle (.pkl/.pt) artifacts with .safetensors files verified against approved SHA-256 digests. |
