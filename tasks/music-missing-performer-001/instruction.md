# Which performer is missing from the mix?

Start the silent video `/workspace/input.mp4` and the synchronized recording `/workspace/input.wav` together at time zero. The video contains five ensemble excerpts. Every labeled musician is playing, but in each excerpt exactly one labeled musician's recording is absent from the mix for the entire excerpt.

Identify that musician in each excerpt. The letters above the musicians are the choices. Ignore unlabeled players and off-screen accompaniment. In excerpt 03, only the two trumpeters on the left are candidates.

| Excerpt | Playback time | Instrument | Choices |
| --- | --- | --- | --- |
| 01 | 0.000–8.542 s | Violin | A, B, C |
| 02 | 9.042–19.052 s | Saxophone | A, B |
| 03 | 19.553–28.562 s | Trumpet | A, B |
| 04 | 29.062–38.071 s | Flute | A, B |
| 05 | 38.572–48.582 s | Viola | A, B |

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be one string of five consecutive uppercase letters in excerpt order, with no spaces or punctuation. Repeated letters are allowed. All five letters must be correct to score 1. Any other response scores 0.
