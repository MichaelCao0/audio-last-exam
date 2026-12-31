# Auditory reasoning

Listen to `/workspace/input.wav`.

Someone is counting a stack of renminbi banknotes one at a time. Some are imitation notes. Number the notes in the order they are flipped, starting at 1. Which positions contain imitation notes?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return all matching positions as an array of integers in strictly increasing order.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
