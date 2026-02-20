#!/usr/bin/env bash
set -euo pipefail

# Startup script for Outreach Pilot
# Used by launchd (see launch/com.outreach-pilot.plist)

cd "$(dirname "$0")"

# Activate virtualenv if present
if [ -f .venv/bin/activate ]; then
  # shellcheck source=/dev/null
  source .venv/bin/activate
fi

echo "[outreach] Starting Outreach Pilot at $(date)" >> outreach.log

# Exec Python in foreground so launchd can supervise the process.
exec python main.py >> outreach.log 2>&1
