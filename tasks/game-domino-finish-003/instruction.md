# Auditory reasoning

Listen to `/workspace/input.wav`.

Order the branches by when they finish falling. Identify each by its distance from the recorder using "near", "middle" or "far". A branch finishes when its last tipping domino has fallen completely. Ignore sliding after a domino lies flat.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of strings in completion order, one position per branch.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
