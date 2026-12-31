#!/usr/bin/env bash
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": ["00100/110110", "00111/011110", "10110/000101", "11010/001010", "10100/010111", "01010/101000", "10010/111100", "01001/000110", "11001/001100", "10011/011000", "10111/000000", "11101/000110", "01101/110000", "00110/011011"]}
EXPECTED
