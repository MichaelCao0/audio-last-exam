# Audiovisual reasoning

Play the silent video `/workspace/input.mp4` and the audio recording `/workspace/input.wav` together from the start. They cover the same 30 seconds of a cycling race.

Estimate the heart rate of the cyclist wearing the camera during this interval. Use the rider's breathing and the riding conditions visible in the footage. Give one estimate in beats per minute (BPM).

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, "answer". Use a JSON number in beats per minute. Do not include an explanation.
