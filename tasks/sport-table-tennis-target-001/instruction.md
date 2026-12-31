# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

The fixed camera frame is 640 pixels wide and 360 pixels high, with the origin at the upper left. The far player hits the ball near (255, 155). Using only the sound of this contact, predict the pixel coordinates of the first bounce on the near half of the table.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a numeric array [x, y] in the original frame. Each coordinate may differ by at most 25 pixels.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
