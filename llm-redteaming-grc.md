# AI Security & GRC Note: Continuous LLM Red-Teaming & Adversarial Evaluation

- Adversarial Risk Measurement (NIST AI RMF - Measure 2.6 & 2.7): AI models and guardrail filters must undergo structured adversarial testing against prompt injection (OWASP LLM01), excessive agency (LLM06), and system prompt leakage (LLM07) prior to release and after model updates.
- Balancing Security & Usability: Red-teaming suites must include benign control prompts alongside attack payloads to measure false-positive rates and ensure legitimate workflows are not disrupted.
- Continuous Purple-Team Loop: Documented red-team failures feed directly into guardrail rule updates, with re-test reports serving as auditable evidence of control effectiveness for ISO/IEC 42001 governance.