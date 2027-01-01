#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [["D", "B", 2], ["A", "C", 1], ["A", "C", 1], ["B", "C", 2]]}
EXPECTED
