# Locating repeated impacts on two passing trains

The silent video in `/workspace/input.mp4` and the stereo recording in `/workspace/input.wav` start together. They contain two train passes with a cut at 9.50 seconds. Count cars in the order they pass the camera. Restart the count for the second clip.

**Clip A (0.00–9.50 s).** A rapid, nearly evenly spaced series of heavy impacts stands out from the running noise. Which car produces these impacts? Count the leading car as 1. Give its position and the four-digit number printed on its side.

**Clip B (9.50–45.50 s).** A series of extra knocks overlaps the usual wheel sounds at the rail joint. Which car and which of its two bogies most likely produce the extra knocks? Count the first double-decker car with a row of low windows as 1, then count every subsequent car. The first bogie of a car to pass the camera is `front` and the second is `rear`.

## Submission

Write one JSON object to `/workspace/answer.json` with only the field `"answer"`. Its value must be `[[position_A, number_A], [position_B, bogie_B]]` in clip order. Both positions are positive JSON integers. Use a four-digit string for `number_A` and either `"front"` or `"rear"` for `bogie_B`.

The score is 1 only if both pairs are completely correct. A missing, extra, swapped or incorrect item scores 0.
