# Auditory reasoning

Listen to `/workspace/input.wav`.

Exclude the die made of a distinctly different material. Which values face up on the other dice once they have settled?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of integers, one per remaining die, in any order. Preserve repeated values.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
