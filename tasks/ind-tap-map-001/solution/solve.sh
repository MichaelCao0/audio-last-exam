#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["0001000", "0011100", "1111111", "0111110", "0011100", "0110110", "0100010"]}
EXPECTED
