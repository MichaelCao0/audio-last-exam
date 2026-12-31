# Auditory reasoning

Listen to `/workspace/input.wav`. Play the silent `/workspace/input.mp4` from the same start time as the audio. The video covers the entire excerpt and ends before the camera pans to the result.

Use the release and subsequent sounds to decide which ball rolled farther, the larger ball or the smaller ball.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return either "larger ball" or "smaller ball" as a string.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
