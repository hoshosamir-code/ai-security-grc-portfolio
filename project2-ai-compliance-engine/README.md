# Project 2: AegisGRC Automated NIST AI RMF & ISO/IEC 42001 Compliance Engine

A modular Python Governance, Risk, and Compliance (GRC) auditing engine that evaluates AI deployments against a Unified Control Framework mapping **NIST AI RMF 1.0** (`GOVERN`, `MAP`, `MEASURE`, `MANAGE`) to **ISO/IEC 42001:2023** Annex A controls, verifies live technical evidence, calculates weighted posture scores, and generates prioritized executive risk registers.

## Architecture & Modules

1. **`compliance_controls.json` & `control_loader.py`**: Weighted 8-control Unified Control Framework rulebook with fail-closed schema, duplicate-ID, and weight validation.
2. **`target_ai_deployment.json` & `evidence_collector.py`**: Automated evidence collector evaluating governance declarations, SafeTensors supply-chain hygiene, and live SHA-256 hash-chained `.jsonl` audit logs from Project 1.
3. **`risk_register.py`**: Weighted risk scorer enforcing fail-closed critical release gates and exporting structured `executive_risk_register.json` and `executive_risk_register.md` reports.
4. **`compliance_engine.py`**: Interactive CLI orchestrator featuring full compliance audits, prioritized risk views, and a non-destructive What-If Remediation Impact Simulator.

## Quickstart

```bash
cd project2-ai-compliance-engine
python compliance_engine.py