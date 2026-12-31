# Auditory reasoning

Listen to `/workspace/input.wav`.

This 23.35 s recording contains four 5.50 s chest auscultation clips separated by 0.45 s pauses. Match each clip to the publisher's sound categories. Use 1 for wet crackles, 2 for rhonchi, 3 for a pleural friction rub and 4 for a wheeze.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of four integer category codes in playback order. Use each code exactly once.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
