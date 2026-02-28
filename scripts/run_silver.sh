#!/bin/bash
# run_silver.sh — Runs the Silver transformation layer.
# Safe to call standalone or from run_all.sh.

set -e

# ✅ FIX: same cd .. issue as run_bronze.sh — resolve PROJECT_ROOT independently.
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

export PYTHONPATH="$PROJECT_ROOT:$PYTHONPATH"

echo "[Silver] Starting transformation..."
cd "$PROJECT_ROOT"
python -m src.silver.silver_main
echo "[Silver] Done."