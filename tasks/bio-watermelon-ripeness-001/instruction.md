# Which watermelons were ripe?

Play /workspace/input.mp4 and /workspace/input.wav from the same starting time. Each of the four clips shows two watermelons side by side. In each pair, one was classified as ripe and one as unripe based on the presenter's assessment and the cut fruit. You see only the tapping.

Each melon is tapped twice. The two sounds from one melon line up with the visible taps on it. The other melon's sounds have been shifted together in time. **Judge only the melon whose taps and sounds are in sync.** For that melon, predict the classification from the original demonstration. Use what you see and hear. Give one best estimate even if you are unsure.

| Clip | Time in seconds |
| --- | --- |
| 1 | 0.00–9.60 |
| 2 | 10.00–19.60 |
| 3 | 20.00–29.60 |
| 4 | 30.00–39.60 |

Each clip repeats its first 4.80 seconds once. Brief black, silent gaps separate the clips. Any number of the four target melons, including zero or four, may be ripe.

## Submission

Write a UTF-8 JSON object to /workspace/answer.json with exactly one field named "answer". Its value must be an array of four strings in clip order. Each string must be exactly "ripe" or "unripe". Only a correct answer to all four clips earns 1. Every other submission earns 0.
