#!/bin/bash
# run_gold.sh — Runs the Gold aggregation layer.
# Safe to call standalone or from run_all.sh.

set -e

# ✅ FIX: same cd .. issue as run_bronze.sh — resolve PROJECT_ROOT independently.
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

export PYTHONPATH="$PROJECT_ROOT:$PYTHONPATH"

echo "[Gold] Starting aggregation..."
cd "$PROJECT_ROOT"
python -m src.gold.gold_main
echo "[Gold] Done."