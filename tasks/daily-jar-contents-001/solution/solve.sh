#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["buttons", "walnut", "tubular crimp beads", "dried corn kernels", "gold sequins"]}
EXPECTED
