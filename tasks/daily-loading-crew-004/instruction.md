# Auditory reasoning

Listen to `/workspace/input.wav`.

Three people are loading bricks. How do they divide the work? Identify who works together and what each person does at their location.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three short English phrases, one per person, in any order. Describe the cooperating workers by location and action. Specify when a person works independently. Omit names and numbers.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
