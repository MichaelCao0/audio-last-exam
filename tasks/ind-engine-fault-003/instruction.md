# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Consider the entire recording and the engine bay photos at `/workspace/image1.jpg`, `/workspace/image2.jpg` and `/workspace/image3.jpg`. Which specific part of which mechanism did the creator later repair?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a single string naming the mechanism and part together.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
