# Audiovisual reasoning

Play the silent video `/workspace/input.mp4` and the recording `/workspace/input.wav` together from the start. Both tracks start as the cup closes over the dice and continue through the final reveal.

After the cup is lifted, the four dice show 4, 6, 6 and 6 on top. Which four values faced up immediately before the cup first covered the dice?

Use the motion of the cup and the timing of the impacts to make your best estimate.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of four integers from 1 to 6 in any order. Include each value as many times as it occurred. All four values must be correct.
