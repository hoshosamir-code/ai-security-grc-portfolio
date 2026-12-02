# AI Security & GRC Note: AI API Secrets Management & Pre-Commit Hygiene

- Credential Exposure Risk: Hardcoding LLM API keys (such as OpenAI `sk-` or Hugging Face `hf_` tokens) in source code or committing `.env` files exposes organizations to unauthorized model usage, billing fraud, and private data leaks.
- Preventive Controls (NIST AI RMF - Govern & Manage): Enforce `.gitignore` exclusions for environment files, restrict local file permissions (`chmod 600`), and run automated regex secret scans before pushing code to repositories.
- Audit Evidence: Retaining secret scan logs alongside remediation checks demonstrates active credential governance for SOC 2 and ISO/IEC 27001/42001 audits.