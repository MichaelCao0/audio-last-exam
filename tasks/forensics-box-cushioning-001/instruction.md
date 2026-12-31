# Which box has enough protective cushioning?

In each of four trials, two cardboard boxes land on the same table almost simultaneously. Each contains a glass cup. One cup is wrapped in cushioning material. The other is unwrapped.

Play `/workspace/input.mp4` and `/workspace/input.wav` together from the start. The MP4 contains the picture and the WAV contains the stereo sound. Each trial lasts 1.5 seconds, including a short black screen and silence at each end. The boxes hit the table near 0.65, 2.15, 3.65 and 5.15 seconds.

Use the motion of the boxes and the sounds of the impacts to identify the box with the wrapped cup in each trial. Choose the position as it appears on screen.

- `L` means the box on the left, closer to the camera.
- `R` means the box on the right, farther from the camera.

The letters refer to the positions of the boxes. The stereo channels retain their original order, and their orientation relative to the camera is uncalibrated.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field named `"answer"`. Its value must be an array of four uppercase strings in playback order, each either `"L"` or `"R"`. All four positions must be correct to score 1. Otherwise the score is 0. Do not include an explanation.
