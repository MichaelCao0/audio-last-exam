#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["pass bricks from outside the truck", "receive and stack bricks in the truck bed", "load bricks independently"]}
EXPECTED
