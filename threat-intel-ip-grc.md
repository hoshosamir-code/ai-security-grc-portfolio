# AI Security & GRC Note: Attacker IP Profiling & Abuse Prevention

- Threat Identification (NIST AI RMF - Measure): Aggregating failed authentication (401), prompt injection (403), and rate-limit (429) events by source IP reveals repeat automated attackers targeting AI endpoints.
- Incident Mitigation (NIST AI RMF - Manage): Security teams use ranked IP reports to apply Web Application Firewall (WAF) blocks, API gateway throttling, and temporary IP bans.
- Audit Traceability: Retaining ranked attacker summaries provides clear incident-response evidence for SOC 2 and ISO/IEC 27001/42001 compliance reviews.