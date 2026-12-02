#!/bin/bash

REPORT_FILE="week2_health_report.txt"
ENDPOINTS=(
    "http://scanme.nmap.org/index.html"
    "https://httpbin.org/status/200"
    "https://httpbin.org/status/403"
    "https://httpbin.org/status/503"
)

echo "WEEK 2 DAY 5: AI GATEWAY AVAILABILITY & SECURITY HEALTH CHECK" > "$REPORT_FILE"
echo "=============================================================" >> "$REPORT_FILE"

for url in "${ENDPOINTS[@]}"; do
    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$url")
    CURL_EXIT=$?

    if [ "$CURL_EXIT" -ne 0 ]; then
        echo "CRITICAL: $url unreachable (Exit Code: $CURL_EXIT)" >> "$REPORT_FILE"
    elif [ "$HTTP_CODE" -eq 200 ]; then
        echo "HEALTHY (200): $url is online" >> "$REPORT_FILE"
    elif [ "$HTTP_CODE" -eq 403 ]; then
        echo "PROTECTED (403): $url blocked unauthorized access" >> "$REPORT_FILE"
    else
        echo "DEGRADED ($HTTP_CODE): $url returned service error" >> "$REPORT_FILE"
    fi
done

cat "$REPORT_FILE"