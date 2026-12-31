# Estimate kinetic friction from five recordings

Listen to `/workspace/input.wav`. It contains five consecutive three-second clips. In each clip, a bare fingertip slides back and forth across a surface. Estimate the apparent coefficient of kinetic friction separately for each clip.

| Clip | Time in the recording |
| --- | --- |
| A | 0–3 s |
| B | 3–6 s |
| C | 6–9 s |
| D | 9–12 s |
| E | 12–15 s |

Each reference coefficient is the median of the tangential contact force magnitude divided by the normal force over valid sliding intervals. It is dimensionless and lies between 0.15 and 1.25.

Both channels carry the same microphone signal. Low-frequency noise was reduced and playback gain was adjusted for each clip. Use only the supplied recording as evidence.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of five finite JSON numbers in A, B, C, D, E order. Omit units and explanations.

You earn 1 point only if **all five** estimates are within 0.05 of their respective references, including the endpoints. A single out-of-tolerance estimate, a missing or extra answer, or an invalid submission scores 0.
