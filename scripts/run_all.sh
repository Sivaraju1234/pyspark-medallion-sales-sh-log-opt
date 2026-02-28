#!/bin/bash
# run_all.sh — Orchestrates the full Bronze → Silver → Gold pipeline.
# Run from anywhere: bash scripts/run_all.sh

set -e  # Exit immediately on any error

# ✅ FIX: Resolve the directory this script lives in so sub-scripts are always
#         found regardless of where the user calls run_all.sh from.
SCRIPTS_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Starting Full Medallion Pipeline 🚀"

bash "$SCRIPTS_DIR/run_bronze.sh"
bash "$SCRIPTS_DIR/run_silver.sh"
bash "$SCRIPTS_DIR/run_gold.sh"

echo "Pipeline Completed Successfully 🎉"