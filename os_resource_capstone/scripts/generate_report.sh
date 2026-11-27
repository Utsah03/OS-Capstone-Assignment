#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -c "from modules.analysis import run_analysis; run_analysis()"
