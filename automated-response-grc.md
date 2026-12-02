# AI Security & GRC Note: Automated Containment & False-Positive Controls

- Automated Incident Containment (NIST AI RMF - Manage): Translating gateway log violations directly into firewall blocklists reduces attacker dwell time against exposed AI endpoints.
- Balancing Security & Availability: Enforcing a multi-violation threshold (such as blocking at >= 2 hits while watchlisting single rate-limit events) prevents accidental denial-of-service against legitimate users.
- Change Control Evidence: Saving generated blocklist rules with violation counts provides auditable justification for every network block applied.