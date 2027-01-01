#!/usr/bin/env bash
set -euo pipefail
tests_dir="$(cd "$(dirname "$0")" && pwd)"
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
logs="${ALE_LOG_DIR:-/logs/verifier}"
mkdir -p "$logs"
"${ALE_PYTHON:-python3}" -I "$tests_dir/evaluate.py" "$workspace/answer.json" "$logs"
