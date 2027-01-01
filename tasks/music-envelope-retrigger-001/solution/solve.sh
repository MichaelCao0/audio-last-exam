#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [[2, 3, 6], [1, 3, 5, 8]]}
EXPECTED
