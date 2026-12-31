# Auditory reasoning

Listen to `/workspace/input.wav`.

Clips A and B each last 3.25 s, separated by 0.35 s of silence. Both were recorded from the same fixed position. The same person walks up the same flight of stairs in one clip and down in the other. Identify the direction in each clip.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of two strings in A, B order. Use only "upstairs" or "downstairs" for each.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
