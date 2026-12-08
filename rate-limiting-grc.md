# AI Security & GRC Note: AI API Rate-Limiting & Unbounded Consumption Governance

- Financial & Availability Risk (OWASP Top 10 for LLMs - Unbounded Consumption): Without per-user and per-API-key rate limits, attackers can flood inference endpoints with automated prompts, causing Denial of Wallet (DoW) cloud billing spikes, GPU resource exhaustion, and model extraction.
- Technical Controls (NIST AI RMF - Safe, Secure, and Resilient): Enforce sliding-window request rate limits (returning HTTP `429 Too Many Requests`), maximum input/output token caps, and per-key spending quotas at the AI gateway layer.
- Audit Evidence: Automated burst testing verifies that production AI routes enforce throttling thresholds before public exposure.