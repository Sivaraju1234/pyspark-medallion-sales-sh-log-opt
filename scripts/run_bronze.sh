#!/bin/bash
# run_bronze.sh — Runs the Bronze ingestion layer.
# Safe to call standalone or from run_all.sh.

set -e

# ✅ FIX: 'cd ..' was relative to wherever the caller was — breaks when scripts
#         are called in sequence from run_all.sh (each cd .. goes one level deeper).
#         Instead, resolve PROJECT_ROOT once from this script's own location.
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

export PYTHONPATH="$PROJECT_ROOT:$PYTHONPATH"

echo "[Bronze] Starting ingestion..."
cd "$PROJECT_ROOT"
python -m src.bronze.bronze_main
echo "[Bronze] Done."