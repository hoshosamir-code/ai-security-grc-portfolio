#!/bin/bash

LOG_FILE="ai_gateway.log"

echo "[Step 1/3] Collecting telemetry from $LOG_FILE..."
UNAUTH=$(grep -c "STATUS: 401" "$LOG_FILE")
INJECTIONS=$(grep -c "Prompt Injection" "$LOG_FILE")
RATELIMITS=$(grep -c "STATUS: 429" "$LOG_FILE")

echo "[Step 2/3] Verifying repository secrets hygiene..."
if [ -f ".gitignore" ] && grep -q "\.env" ".gitignore"; then
    HYGIENE="PASS"
else
    HYGIENE="FAIL"
fi

echo "[Step 3/3] Handing metrics to Python GRC Risk Scorer..."
echo ""
python grc_risk_scorer.py "$UNAUTH" "$INJECTIONS" "$RATELIMITS" "$HYGIENE"

if [ $? -eq 0 ]; then
    echo ""
    echo "Pipeline complete. Evidence saved to week2_capstone_compliance_report.txt"
else
    echo "ERROR: Python risk scorer failed."
fi