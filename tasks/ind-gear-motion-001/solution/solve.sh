#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [[["shaft", "black", "above"], 0.306, 0.334, [4, 4], 2], ["B", "C", "A"], ["C", "A", "B", "C"], ["B", "A", "C", "C"]]}
EXPECTED
