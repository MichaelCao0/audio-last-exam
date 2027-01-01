#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [["ratio", "up"], ["threshold", "down"], ["release", "down"], ["attack", "up"]]}
EXPECTED
