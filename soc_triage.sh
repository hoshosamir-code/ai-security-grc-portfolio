#!/bin/bash

LOG_FILE="ai_gateway.log"
TRIAGE_LOG="week2_triage_log.txt"

while true; do
    echo ""
    echo "=== AI SOC INCIDENT TRIAGE MENU ==="
    echo "1) Inspect Blocked Prompt Injections (403)"
    echo "2) Inspect Unauthorized API Key Attempts (401)"
    echo "3) Log Incident Escalation Ticket"
    echo "4) Exit"
    read -rp "Select an option [1-4]: " CHOICE

    case "$CHOICE" in
        1)
            echo "--- Blocked Prompt Injections ---"
            grep "STATUS: 403" "$LOG_FILE"
            ;;
        2)
            echo "--- Unauthorized API Key Attempts ---"
            grep "STATUS: 401" "$LOG_FILE"
            ;;
        3)
            read -rp "Enter target IP or incident note: " NOTE
            TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
            echo "[$TIMESTAMP] ESCALATED: $NOTE" >> "$TRIAGE_LOG"
            echo "Ticket saved to $TRIAGE_LOG"
            ;;
        4)
            echo "Exiting SOC Triage Menu."
            break
            ;;
        *)
            echo "Invalid option. Please enter 1, 2, 3, or 4."
            ;;
    esac
done