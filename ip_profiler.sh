#!/bin/bash

LOG_FILE="ai_gateway.log"
REPORT_FILE="week2_attacker_ips.txt"

echo "Profiling suspicious IP addresses from $LOG_FILE..."

echo "WEEK 2 DAY 2: TOP ATTACKER IP REPORT" > "$REPORT_FILE"
echo "====================================" >> "$REPORT_FILE"
echo "Count | IP Address" >> "$REPORT_FILE"
echo "--------------------" >> "$REPORT_FILE"

grep -v "STATUS: 200" "$LOG_FILE" | awk '{print $5}' | sort | uniq -c | sort -nr >> "$REPORT_FILE"

cat "$REPORT_FILE"