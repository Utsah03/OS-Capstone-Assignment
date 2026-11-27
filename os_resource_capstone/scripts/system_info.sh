#!/usr/bin/env bash
# Safe read-only host information used to demonstrate Bash integration.
set -u
echo "=== Bash System Information ==="
echo "Timestamp: $(date '+%Y-%m-%d %H:%M:%S')"
echo "Host: $(hostname)"
echo "Kernel: $(uname -sr)"
echo "Current user: $(whoami)"
echo "Working directory: $(pwd)"
if command -v df >/dev/null 2>&1; then
  echo "--- Filesystem usage ---"
  df -h . | head -n 2
fi
echo "=== End ==="
