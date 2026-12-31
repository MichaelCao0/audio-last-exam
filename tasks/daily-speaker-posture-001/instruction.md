# Auditory reasoning

Listen to the six clips of the same speaker in `/workspace/input.wav`. For each clip, decide whether the speaker is standing or sitting. No description of the activity is needed.

The clips start at 0, 6, 12, 18, 24 and 30 seconds. Each lasts 4.70 seconds, with 1.30 seconds of silence between clips.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of six strings in playback order. Use `"standing"` or `"sitting"` for each clip. Do not include an explanation.

All six positions must be correct for a score of 1. Any other result scores 0.
