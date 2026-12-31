#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["plastic coins", "round beads", "buttons", "dried corn kernels", "walnut"]}
EXPECTED
