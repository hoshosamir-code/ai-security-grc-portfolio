#!/bin/bash

LOG_FILE="ai_gateway.log"
BLOCKLIST_FILE="week2_blocklist.txt"

check_and_block() {
    local hits=$1
    local target_ip=$2

    if [ "$hits" -ge 2 ]; then
        echo "DENY IN FROM $target_ip # Blocked ($hits violations)" >> "$BLOCKLIST_FILE"
    else
        echo "WATCHLIST: $target_ip ($hits violation - monitoring only)"
    fi
}

echo "WEEK 2 DAY 3: AUTOMATED FIREWALL BLOCKLIST" > "$BLOCKLIST_FILE"
echo "==========================================" >> "$BLOCKLIST_FILE"

grep -v "STATUS: 200" "$LOG_FILE" | awk '{print $5}' | sort | uniq -c | sort -nr | while read -r count ip; do
    check_and_block "$count" "$ip"
done

echo ""
cat "$BLOCKLIST_FILE"