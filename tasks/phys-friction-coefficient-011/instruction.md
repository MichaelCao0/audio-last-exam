# Estimate kinetic friction from motion and sound

A person slides a bare fingertip across a surface. The marker is attached to the fingernail. Watch the overhead video in `/workspace/input.mp4` and listen to the matching recording in `/workspace/input.wav`. Both files cover the same three seconds. The video is silent. Both audio channels carry the same microphone signal, with low-frequency noise reduced and gain adjusted.

Estimate the **apparent coefficient of kinetic friction** for this trial. Use the movement of the finger and the sound of sliding as your only evidence.

The reference is the median of the tangential force magnitude divided by the normal force over valid sliding intervals. It is dimensionless and lies between 0.15 and 1.25. An absolute error of at most 0.05 is accepted, including both endpoints.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be a single finite JSON number. Do not include units, an interval or an explanation.
