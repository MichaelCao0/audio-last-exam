# Auditory reasoning

Reconstruct the hidden pattern on a 7 × 7 panel. This simulated scan uses recorded taps from a composite panel. The left side shows real hammer footage. The diagram on the right gives the simulated location of each tap. Use only the diagram for grid coordinates. The hammer position on the real panel does not encode a grid location. In controlled versions the taps may be paired with different footage.

Start the silent video `/workspace/input.mp4` and the recording `/workspace/input.wav` together. The first tap is a reference from inside the pattern. The second is a reference from outside it. Beginning at 2 seconds, the probe visits one cell per second in shuffled order. Each cell is visited once. Match the sound at each highlighted cell to the two reference tones.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of seven strings, one per row from top to bottom. Each string must contain exactly seven characters from left to right. Use `1` for a cell inside the pattern and `0` for a cell outside. All 49 cells must be correct.
