#!/usr/bin/env bash
# Hint
# 1. Watch how far a horizontal page divider moves per wheel detent.
# 2. Use the first two scrolls to estimate the distance between successive dividers in wheel steps. Account for perspective.
# 3. Follow the later wheel steps. A divider can cross near the start, middle or end of a finger stroke.
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [1350, 2017, 2717]}
EXPECTED
