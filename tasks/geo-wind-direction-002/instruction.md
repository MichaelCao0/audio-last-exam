# A run across a bridge

Start the silent video `/workspace/input.mp4` and the low-frequency recording `/workspace/input.wav` together. The camera faces forward during a morning run in the Northern Hemisphere. Parts of the view are masked. The two audio channels carry the same signal.

The runner crosses the same bridge in opposite directions. Clip 1 runs from 0 to 6 seconds and clip 2 from 6.5 to 12.5 seconds. Ignore the half-second gap. The recording gain is the same for both clips.

From which direction might the ambient wind have blown? Which way was the runner heading in each clip, and in which clip was the low rumble louder overall? Use the sun and shadows for orientation and compare the sound over each full six-second interval. The runner's own motion can affect the recording.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of four entries in this order.

1. Estimated wind origin, one of `"N"`, `"NE"`, `"E"`, `"SE"`, `"S"`, `"SW"`, `"W"`, `"NW"`, or JSON `null` if undetermined.
2. The runner's nearest cardinal heading in clip 1, one of `"N"`, `"E"`, `"S"` or `"W"`.
3. The runner's nearest cardinal heading in clip 2, using the same options.
4. The number of the louder clip, integer `1` or `2`. Loudness here means the higher root mean square level of the supplied recording.

There is no independent wind report for this run. Any permitted response for the first entry is accepted. Both headings and the louder clip must be correct for a score of 1. Other submissions score 0.
