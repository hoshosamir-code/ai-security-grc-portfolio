# AI Security & GRC Note: DNS Spoofing & Lookalike AI Domain Governance

- Credential Harvesting & Supply-Chain Risk: Attackers register lookalike domains impersonating major AI providers (`openai`, `anthropic`, `huggingface`) to capture developer API keys, OAuth tokens, and sensitive prompts via phishing portals.
- Preventive & Detective Controls (NIST AI RMF - Govern & Manage): Maintain an approved allowlist of official AI API endpoints in enterprise DNS firewalls, block newly registered lookalike domains, and run automated typosquatting scans.
- Audit Evidence: Logging domain verification checks demonstrates proactive third-party and supply-chain risk monitoring for ISO/IEC 27001 and SOC 2 compliance.