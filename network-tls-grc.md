# AI Security & GRC Note: Data-in-Transit Encryption & TLS Governance

- Man-in-the-Middle (MitM) Risk: Sending AI prompts, RAG documents, or API bearer tokens over unencrypted HTTP or accepting expired TLS certificates allows network attackers to intercept sensitive data and hijack model sessions.
- Cryptographic Standards (NIST AI RMF - Manage & ISO/IEC 27001 A.8.24): AI gateways must enforce TLS 1.2 or TLS 1.3 with valid, trusted X.509 certificates and disable legacy SSL/TLS versions.
- Audit Evidence: Automated TCP/TLS handshake scans verify that production AI endpoints maintain valid certificate chains before expiration causes outages or security warnings.