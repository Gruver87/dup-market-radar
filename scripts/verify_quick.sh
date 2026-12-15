#!/usr/bin/env bash
# Cross-platform Quick verify (pytest + offline smoke). Windows: use verify.ps1 -Profile Quick.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
export PYTHONPATH="${PYTHONPATH:-}:src"
export RADAR_NATIVE_PREFER="${RADAR_NATIVE_PREFER:-0}"
export RADAR_NATIVE_FAIL_CLOSED="${RADAR_NATIVE_FAIL_CLOSED:-0}"
python -m pytest tests/ -q --tb=short
python scripts/radar_smoke_lab.py
echo "verify_quick: OK"
