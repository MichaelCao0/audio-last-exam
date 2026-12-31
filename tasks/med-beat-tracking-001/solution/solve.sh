#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [8, 6.2, 29.78, 68.99, 108.58, 161.55, 175.5, 182.82, 190.15]}
EXPECTED
