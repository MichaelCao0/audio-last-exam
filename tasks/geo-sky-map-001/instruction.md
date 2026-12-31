# Waterfront parks

Play the silent video `/workspace/input.mp4` and the synchronized recording `/workspace/input.wav` from the same starting point. Only the sky is visible. Which named place was the camera at in each clip? Use cloud shapes, layers, motion and lighting together with the synchronized local sounds. Select the most likely site, even if nearby alternatives look or sound similar. Identify the named site only. Exact camera coordinates are not required.

| Clip | Playback time |
| --- | --- |
| 1 | 0–8 s |
| 2 | 8–16 s |
| 3 | 16–24 s |

## Possible filming locations

A. Ruby Beach, Olympic National Park, Washington, USA
B. Leslie Beach, Presque Isle State Park, Pennsylvania, USA
C. Rialto Beach, Olympic National Park, Washington, USA
D. Lake Erie State Park, Brocton, New York, USA
E. Selkirk Shores State Park, Pulaski, New York, USA
F. Fair Haven Beach State Park, Sterling, New York, USA
G. Second Beach, Olympic National Park, Washington, USA
H. Evangola State Park, Irving, New York, USA

Choose one letter per clip from the same eight options. Judge each clip independently. Repeated letters are allowed.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, "answer". Its value must be an array of three uppercase single-letter strings from A through H in clip order. Do not include an explanation. All three entries must be correct to receive a score of 1. Any other response scores 0.
