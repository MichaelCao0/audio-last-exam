# Auditory reasoning

Listen to `/workspace/input.wav`.

Clips A, B and C each last 10 s and are separated by 0.45 s of silence. The same monitor is connected to a simulator. Groups of alarms overlap the short beeps for individual beats. One clip periodically skips a beep. Use the beat tones to recover the stable HR reading displayed in each clip in beats per minute.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three numbers in A, B, C order. Each reading has an inclusive tolerance of ±2 bpm.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
