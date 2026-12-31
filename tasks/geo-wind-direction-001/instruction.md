# A run along a wooden pier

Start the silent video `/workspace/input.mp4` and the low-frequency recording `/workspace/input.wav` together. The camera faces forward during a morning run in the Northern Hemisphere. Parts of the view are masked. The two audio channels carry the same signal.

The runner moves straight ahead for six seconds. From which compass direction did the ambient wind most likely come, and which way was the runner heading? Use the sound together with the morning light and the geometry of the pier. Account for the airflow created by running.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of two uppercase strings in this order.

1. Give your best estimate of the direction the wind blew **from**, using `"N"`, `"NE"`, `"E"`, `"SE"`, `"S"`, `"SW"`, `"W"` or `"NW"`.
2. Give the runner's nearest cardinal heading, using `"N"`, `"E"`, `"S"` or `"W"`.

This exploratory task compares the wind estimate with the weather reported for the whole run. Local wind during these six seconds was not measured and may have differed. Both the reported wind origin and the running heading must match for a score of 1. Other submissions score 0.
