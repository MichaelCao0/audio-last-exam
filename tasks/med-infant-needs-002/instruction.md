# Why is each baby crying?

Watch the three clips in /workspace/input.mp4 and listen to /workspace/input.wav from the same start time. Each video shows a real infant with the original sound from that recording. Treat each episode independently.

For each baby, which need was most likely recorded by the caregiver or supported by what happened next?

- **A** — Hungry, wants to feed
- **B** — Tired, wants to sleep
- **C** — Wants to be picked up and comforted

The clips run from 0.00 to 3.20 s, 3.68 to 6.88 s and 7.36 to 10.56 s. Short silent black gaps separate them. Choices may repeat. Give one best estimate per clip in playback order.

## Submission

Write a UTF-8 JSON object to /workspace/answer.json with exactly one field named "answer". Its value must be a string of three letters from A, B and C, without separators. Case and surrounding whitespace are ignored. All three letters must be correct for a score of 1. Otherwise the score is 0.
