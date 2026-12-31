# Audiovisual reasoning

Play the silent video `/workspace/input.mp4` and the recording `/workspace/input.wav` together from the start. Both tracks start as the cup closes over the dice and continue through the final reveal.

After the cup is lifted, the three white dice show 3, 3 and 6 on top, and the blue die shows 5. Which values faced up on the white dice and the blue die immediately before the cup first covered them?

Use the motion of the cup and the timing of the impacts to make your best estimate.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a two-element array. The first element must be an array of three integers for the white dice, in any order and with repeats preserved. The second must be a single integer for the blue die. Use integers from 1 to 6. Both color groups must be completely correct.
