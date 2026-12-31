#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["first bounce rises above the backboard", "bounces again after coming down", "rests or rolls briefly on top of the backboard", "goes through the hoop and net", "caught directly by a player"]}
EXPECTED
