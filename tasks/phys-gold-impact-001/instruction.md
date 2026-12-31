# Auditory reasoning

Listen to the six impacts in `/workspace/input.wav`. Each impact comes from a bracelet or a piece of metal being worked into a bracelet. Using only the sound, identify the material of each piece.

- `G` means gold throughout, with no silver core.
- `S` means a silver core covered by a layer of gold.

There is no fixed number of examples of either material. The impacts occur at approximately 0.25, 1.45, 2.65, 3.85, 5.05 and 6.25 seconds.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of six uppercase strings in playback order. Each entry must be `"G"` or `"S"`. All six entries must be correct to receive credit. Do not include an explanation.
