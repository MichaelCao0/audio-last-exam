# Auditory reasoning

Listen to `/workspace/input.wav`.

The writer first writes an English word, then adds punctuation and a small drawing. Identify all three in order.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three strings giving the word, the punctuation and the name of the drawing. The word is case-insensitive. Use either the punctuation symbol or its name.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
