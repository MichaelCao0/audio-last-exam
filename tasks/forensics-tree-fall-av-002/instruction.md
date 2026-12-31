# Audiovisual reasoning

Use both /workspace/input.wav and /workspace/input.mp4. The silent video and audio start together and cover the same time interval.

Using only this 3 s recording, predict whether a series of loud cracks associated with a large tree falling will begin in the next 4 s. Use the onset of the loud sequence to decide.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return the string "yes" or "no".

Every required part must be correct. Missing items, extra fields and incorrect types fail.
