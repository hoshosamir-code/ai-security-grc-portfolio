#!/bin/bash

LOG_FILE="ai_gateway.log"
REPORT_FILE="week2_log_audit.txt"

echo "Auditing AI Gateway logs..."

UNAUTH_COUNT=$(grep -c "STATUS: 401" "$LOG_FILE")
INJECTION_COUNT=$(grep -c "Prompt Injection" "$LOG_FILE")
RATELIMIT_COUNT=$(grep -c "STATUS: 429" "$LOG_FILE")

echo "WEEK 2 DAY 1: AI GATEWAY LOG AUDIT" > "$REPORT_FILE"
echo "==================================" >> "$REPORT_FILE"
echo "Unauthorized API Key Attempts (401): $UNAUTH_COUNT" >> "$REPORT_FILE"
echo "Blocked Prompt Injections (403): $INJECTION_COUNT" >> "$REPORT_FILE"
echo "Rate Limit Violations (429): $RATELIMIT_COUNT" >> "$REPORT_FILE"

if [ "$INJECTION_COUNT" -gt 0 ]; then
    echo "ALERT: Active prompt injection attempts detected!" >> "$REPORT_FILE"
fi

cat "$REPORT_FILE"