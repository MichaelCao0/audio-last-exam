#!/usr/bin/env bash
# Hint
# 1. Use the visible part of the clip to identify the sound of the ball rolling across the board.
# 2. Listen for the change as the ball leaves the rim. Its center passes the rim before the ball lands on the level below.
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": 8967}
EXPECTED
