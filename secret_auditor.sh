#!/bin/bash

REPORT_FILE="week2_secret_audit.txt"

echo "WEEK 2 DAY 4: AI SECRET & REPO HYGIENE AUDIT" > "$REPORT_FILE"
echo "============================================" >> "$REPORT_FILE"

echo "[1] Scanning folder for exposed API key patterns..." >> "$REPORT_FILE"
grep -rnE "(sk-|hf_)[A-Za-z0-9_-]+" . --exclude="secret_auditor.sh" --exclude="$REPORT_FILE" >> "$REPORT_FILE"

echo "" >> "$REPORT_FILE"
echo "[2] Checking .gitignore protection for .env files..." >> "$REPORT_FILE"
if [ -f ".gitignore" ] && grep -q "\.env" ".gitignore"; then
    echo "PASS: .env files are excluded from Git commits." >> "$REPORT_FILE"
else
    echo "FAIL: .env files are NOT protected in .gitignore!" >> "$REPORT_FILE"
fi

cat "$REPORT_FILE"