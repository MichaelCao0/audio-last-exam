# Auditory reasoning

Listen to `/workspace/input.wav`.

Play the 4.3 s silent video at `/workspace/input.mp4` in sync with the recording, then keep listening. Reconstruct how the sack moves from handoff to unloading. Describe how it is carried, where the carrier steps in sequence when coming ashore, where the sack is unloaded and what the carrier does next.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of five short English phrases in order. Give the carrying method, first foothold, second foothold, unloading location and next action. Specify left or right for the unloading location and whether the carrier is still carrying anything afterward.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
