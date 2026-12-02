import sys
from datetime import datetime

# 1. Read metrics passed from the Bash pipeline
unauth_hits = int(sys.argv[1])
injection_hits = int(sys.argv[2])
ratelimit_hits = int(sys.argv[3])
gitignore_status = sys.argv[4]

# 2. Calculate weighted GRC risk score
risk_score = (unauth_hits * 5) + (injection_hits * 15) + (ratelimit_hits * 3)
if gitignore_status != "PASS":
    risk_score += 25

if risk_score >= 40:
    risk_level = "HIGH RISK - Immediate Remediation Required"
elif risk_score >= 20:
    risk_level = "MEDIUM RISK - Review Controls & Blocklists"
else:
    risk_level = "LOW RISK - Controls Operating Normally"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

report_lines = [
    "WEEK 2 CAPSTONE: EXECUTIVE AI SECURITY & GRC COMPLIANCE REPORT",
    "==============================================================",
    "Generated At: " + timestamp,
    "Unauthorized API Attempts (401): " + str(unauth_hits),
    "Prompt Injection Attempts (403): " + str(injection_hits),
    "Rate Limit Violations (429): " + str(ratelimit_hits),
    "Secrets Hygiene (.gitignore): " + gitignore_status,
    "Calculated Risk Score: " + str(risk_score),
    "Overall GRC Posture: " + risk_level
]

with open("week2_capstone_compliance_report.txt", "w") as report:
    for line in report_lines:
        print(line)
        report.write(line + "\n")