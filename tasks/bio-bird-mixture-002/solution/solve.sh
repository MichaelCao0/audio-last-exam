#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["Pacific Wren", "Song Sparrow", "Red-breasted Nuthatch"]}
EXPECTED
