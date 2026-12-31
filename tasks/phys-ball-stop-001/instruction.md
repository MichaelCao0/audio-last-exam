# Auditory reasoning

Listen to `/workspace/input.wav`. Play the silent `/workspace/input.mp4` from the same start time as the audio. The video covers the entire excerpt and ends before the camera pans to the result.

Use the release and subsequent sounds to estimate the final position of the center of the ball on the tabletop. Use the table corner nearest the camera operator as the origin. In the opening view, positive x runs parallel to the short edge toward the door, and positive y runs parallel to the long edge to the right.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return [x, y] as an array of two numbers in centimeters. The absolute error must be strictly less than 3 cm on each axis.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
