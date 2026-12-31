#!/usr/bin/env bash
# Hint
# 1. Watch the paired sacs through several visible swelling and collapse cycles. Note which sounds recur with those movements.
# 2. When the target is hidden, use the visible frog to rule out some competing calls. Compare timing, pitch contour and stereo cues with the opening, allowing for a delay between inflation and maximum loudness.
# 3. Count one maximum per full inflation, not the pulses inside a call. Keep times relative to the start of the recording.
set -euo pipefail
workspace="${ALE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EXPECTED'
{"answer": [11, 11, 12, 14, 14, 15, 17, 17, 18]}
EXPECTED
