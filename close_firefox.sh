#!/bin/bash
# Script to close all Firefox browser instances
# Triggered by Ctrl+Space hotkey

# Log file for debugging
LOG_FILE="$HOME/.firefox_closer.log"

# Function to log messages
log_message() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" >> "$LOG_FILE"
}

log_message "Hotkey triggered - attempting to close Firefox instances"

# Find all Firefox processes
FIREFOX_PIDS=$(pgrep -f firefox)

if [ -z "$FIREFOX_PIDS" ]; then
    log_message "No Firefox processes found"
    # Optional: Show notification if notify-send is available
    if command -v notify-send &> /dev/null; then
        notify-send "Firefox Closer" "No Firefox instances running"
    fi
    exit 0
fi

# Count the processes
PROCESS_COUNT=$(echo "$FIREFOX_PIDS" | wc -l)
log_message "Found $PROCESS_COUNT Firefox process(es)"

# First try graceful shutdown with SIGTERM
for pid in $FIREFOX_PIDS; do
    if kill -15 "$pid" 2>/dev/null; then
        log_message "Sent SIGTERM to process $pid"
    fi
done

# Wait a moment for graceful shutdown
sleep 1

# Check if any processes are still running and force kill if necessary
REMAINING_PIDS=$(pgrep -f firefox)
if [ -n "$REMAINING_PIDS" ]; then
    log_message "Some processes still running, force killing..."
    for pid in $REMAINING_PIDS; do
        if kill -9 "$pid" 2>/dev/null; then
            log_message "Force killed process $pid"
        fi
    done
fi

log_message "All Firefox instances closed"

# Optional: Show notification
if command -v notify-send &> /dev/null; then
    notify-send "Firefox Closer" "Closed $PROCESS_COUNT Firefox instance(s)"
fi

exit 0
