# Auditory reasoning

Listen to `/workspace/input.wav`.

Using only this recording of a train pulling away, identify the city, line and train model. Choose between Tokyo's Yamanote Line E235, Tokyo's Chuo Line E233 and the Osaka Loop Line 323.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three strings in the order city, line, model. Use the model code alone for the last item.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
