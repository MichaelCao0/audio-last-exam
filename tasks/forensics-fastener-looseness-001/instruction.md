# Auditory reasoning

Listen to `/workspace/input.wav`. The recording contains four clips of a mechanic tapping four different nuts on the same wheel. Each clip lasts 0.59 seconds. Exactly one nut was loosened before the test.

Which clip contains the taps on the loosened nut? Number the clips from 1 to 4 in playback order.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an integer from 1 to 4. Do not include an explanation.

Only the correct position earns a score of 1. Missing answers, extra fields and incorrect types fail.
