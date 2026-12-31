# Sunrise and sunset viewpoints

Play the silent video `/workspace/input.mp4` and the synchronized recording `/workspace/input.wav` from the same starting point. Only the sky is visible. Which named place was the camera at in each clip? Use cloud shapes, layers, motion and lighting together with the synchronized local sounds. Select the most likely site, even if nearby alternatives look or sound similar. Identify the named site only. Exact camera coordinates are not required.

| Clip | Playback time |
| --- | --- |
| 1 | 0–8 s |
| 2 | 8–16 s |
| 3 | 16–24 s |

## Possible filming locations

A. Shwesandaw Pagoda, Bagan, Myanmar
B. Hunter Peak, Guadalupe Mountains, Texas, USA
C. Mount Kita summit, Yamanashi, Japan
D. Guadalupe Peak, Guadalupe Mountains, Texas, USA
E. Pyathada Pagoda, Bagan, Myanmar
F. Mount Fuji summit area, Shizuoka and Yamanashi, Japan
G. Bush Mountain, Guadalupe Mountains, Texas, USA
H. Bulethi Pagoda, Bagan, Myanmar

Choose one letter per clip from the same eight options. Judge each clip independently. Repeated letters are allowed.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, "answer". Its value must be an array of three uppercase single-letter strings from A through H in clip order. Do not include an explanation. All three entries must be correct to receive a score of 1. Any other response scores 0.
