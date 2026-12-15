#!/usr/bin/env bash
# Lean ops gate for Linux/macOS (pytest + offline smoke).
# Full PreSoak / live path remains on Windows via go_ready.ps1 until parity.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
bash scripts/verify_quick.sh
echo "go_ready.sh: Quick OK — for live money still follow docs/LIVE_MONEY.md"
