# AI Security & GRC Note: AI API Payloads & Excessive Agency

- JSON API Auditing: AI applications send prompts, system instructions, and tool permissions inside structured JSON objects.
- Security Risk (OWASP LLM06 - Excessive Agency): Enabling unnecessary external tools or database permissions in an AI API request lets a manipulated model perform unauthorized actions.
- NIST AI RMF Connection (Govern & Map): Security teams must review AI API configurations and disable high-risk tool permissions by default before launch.