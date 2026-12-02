# AI Security & GRC Note: AI Service Availability & Fail-Closed Controls

- Availability & Resilience (NIST AI RMF - Safe, Secure, and Resilient): Monitoring AI inference endpoints for downtime (503 errors or connection timeouts) ensures reliable service delivery and detects potential Denial-of-Service (DoS) attacks early.
- Fail-Closed Verification: Automated health checks should verify not only that public chat endpoints return `200 OK`, but also that restricted administrative routes enforce `401`/`403` access denials.
- SLA & Audit Evidence: Logging periodic HTTP health checks provides measurable uptime evidence for SOC 2 Availability controls and internal Service Level Agreements (SLAs).