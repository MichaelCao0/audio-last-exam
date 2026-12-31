# Audiovisual reasoning

Play the silent video `/workspace/input.mp4` and the recording `/workspace/input.wav` together from the start. Both tracks start as the cup closes over the die and continue through the final reveal.

After the cup is lifted, the die shows 5 on top. Which value faced up on the stationary die just before the cup covered it?

Use the motion of the cup and the timing of the impacts to make your best estimate.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a single integer from 1 to 6. Only the exact initial value earns credit.
