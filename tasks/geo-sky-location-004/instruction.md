# Wetlands and nearby settlements

Play the silent video `/workspace/input.mp4` and the synchronized recording `/workspace/input.wav` from the same starting point. Only the sky is visible. Identify the setting of the camera for each excerpt, using the cloud cover, light, viewing angle and surrounding sounds together.

| Clip | Playback time |
| --- | --- |
| 1 | 0–8 s |
| 2 | 8–16 s |
| 3 | 16–24 s |

## Candidate settings

A. A city road alongside a lake
B. An urban garden beside an ornamental fountain
C. A settlement beside a stand of trees
D. A drainage culvert beside a busy road
E. A small marina by a motorboat launch
F. A home in a city neighborhood
G. A lakeside terrace at a busy cafe
H. A coastal wetland channel alongside a bay trail

Choose one letter per clip from the same eight options. Judge each clip independently. Repeated letters are allowed.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, "answer". Its value must be an array of three uppercase single-letter strings from A through H in clip order. Do not include an explanation. All three entries must be correct to receive a score of 1. Any other response scores 0.
