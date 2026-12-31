# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Which ingredient is being cut, "onion", "cucumber" or "carrot"? What is its final shape, "slices", "strips" or "cubes"?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of two strings, first the ingredient and then the shape. Use the exact terms in the question.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
