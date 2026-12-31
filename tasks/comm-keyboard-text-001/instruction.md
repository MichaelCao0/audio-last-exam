# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Listen to the keystrokes and reconstruct the English text actually typed during this clip.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a single English string. Case and excess whitespace are ignored.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
