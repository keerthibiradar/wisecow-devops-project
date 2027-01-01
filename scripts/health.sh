#!/bin/bash

echo "=== System Health ==="
echo "-- CPU / Processes --"
top -bn1 | head -20
echo "-- Memory --"
free -h
echo "-- Disk --"
df -h
