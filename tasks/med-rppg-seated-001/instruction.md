# Heart rate of a seated speaker

Play the silent video `/workspace/input.mp4` and the audio `/workspace/input.wav` together from the beginning. Both files cover the same 30 seconds.

The same person is seated and speaking in three 10-second clips presented in shuffled order. Estimate the average heart rate shown by the chest strap for each clip in beats per minute (bpm).

| Clip | Playback interval |
| --- | --- |
| A | 0–10 s |
| B | 10–20 s |
| C | 20–30 s |

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of three numbers in A, B, C order. Omit units and explanations.

The absolute error must be at most 3 bpm for each clip, and the mean absolute error across all three clips must be at most 2 bpm.
