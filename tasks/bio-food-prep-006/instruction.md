# Auditory reasoning

Listen to `/workspace/input.wav`.

Clips A and B play consecutively for 5.82 s each. Image 1 is at `/workspace/image1.jpg` and image 2 at `/workspace/image2.jpg`. Each shows the ingredient being cut in one clip. Which image matches each clip?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of two strings in A, B order. Give the matching image label ("image 1" or "image 2") or the ingredient name.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
