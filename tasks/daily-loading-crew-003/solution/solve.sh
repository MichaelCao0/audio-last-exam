#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["carry on the shoulder", "gunwale", "grass", "right-hand loading platform", "return to the boat empty-handed"]}
EXPECTED
