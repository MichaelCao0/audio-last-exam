#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [83.9, 74, 83.7]}
EXPECTED
