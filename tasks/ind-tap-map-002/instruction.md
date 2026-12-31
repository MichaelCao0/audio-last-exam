# Auditory reasoning

Predict the sound class of every cell on a 7 × 7 panel, including all cells that are never tapped. A fixed hidden pattern determines whether a tap sounds like the inside or outside reference. This is a simulated scan using recorded taps from a composite panel.

Start the silent video /workspace/input.mp4 and the recording /workspace/input.wav together. There are 25 taps at one-second intervals. The first two are reference sounds for inside and outside, respectively. The remaining 23 taps probe distinct cells. The highlighted cell in the right-hand diagram gives the simulated coordinates. The left view shows the physical hammer and does not define these coordinates.

Use the observations to infer the spatial pattern and make your best prediction for all 26 unobserved cells as well as the 23 observed cells. Some predictions may be uncertain. Commit to one sound class for each of the 49 cells.

## Submission

Write a UTF-8 JSON object to /workspace/answer.json with exactly one field, "answer". Its value must be an array of seven strings ordered from top to bottom. Each string must have exactly seven digits ordered from left to right. Use 1 for a sound like the inside reference and 0 for a sound like the outside reference. Use only 0 and 1. No blanks or placeholders are allowed. All 49 cells must match the hidden pattern to earn a point.
