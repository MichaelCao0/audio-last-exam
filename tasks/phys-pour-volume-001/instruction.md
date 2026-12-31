# Auditory reasoning

Listen to `/workspace/input.wav`.

How many milliliters of water were poured in this recording?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a number in milliliters without the unit. The absolute error relative to the recorded volume may be at most 10 mL.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
