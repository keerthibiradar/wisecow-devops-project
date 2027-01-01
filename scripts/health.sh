#!/bin/bash
# System health check with thresholds and alert logging.
# Alerts when CPU, memory or disk usage exceeds the threshold (default 80%).

CPU_THRESHOLD=${CPU_THRESHOLD:-80}
MEMORY_THRESHOLD=${MEMORY_THRESHOLD:-80}
DISK_THRESHOLD=${DISK_THRESHOLD:-80}
ALERT_LOG=${ALERT_LOG:-alerts.log}

log_alert() {
  local message="$1"
  echo "ALERT: $message" | tee -a "$ALERT_LOG"
}

echo "=== System Health ==="
date

echo "-- CPU --"
CPU_USAGE=$(top -bn1 | awk '/%Cpu/ {print 100 - $8}' | cut -d. -f1)
CPU_USAGE=${CPU_USAGE:-0}
echo "CPU usage: ${CPU_USAGE}% (threshold: ${CPU_THRESHOLD}%)"
if [ "$CPU_USAGE" -ge "$CPU_THRESHOLD" ]; then
  log_alert "$(date '+%F %T') CPU usage ${CPU_USAGE}% exceeds threshold ${CPU_THRESHOLD}%"
fi
top -bn1 | head -20

echo "-- Memory --"
MEMORY_USAGE=$(free | awk '/Mem:/ {printf "%d", $3/$2 * 100}')
MEMORY_USAGE=${MEMORY_USAGE:-0}
echo "Memory usage: ${MEMORY_USAGE}% (threshold: ${MEMORY_THRESHOLD}%)"
if [ "$MEMORY_USAGE" -ge "$MEMORY_THRESHOLD" ]; then
  log_alert "$(date '+%F %T') Memory usage ${MEMORY_USAGE}% exceeds threshold ${MEMORY_THRESHOLD}%"
fi
free -h

echo "-- Disk --"
df -h
df -P | awk 'NR>1 {gsub(/%/, "", $5); print $5, $6}' | while read -r usage mount; do
  if [ "$usage" -ge "$DISK_THRESHOLD" ]; then
    log_alert "$(date '+%F %T') Disk usage ${usage}% on ${mount} exceeds threshold ${DISK_THRESHOLD}%"
  fi
done

echo "Health check complete. Alerts (if any) written to ${ALERT_LOG}."
