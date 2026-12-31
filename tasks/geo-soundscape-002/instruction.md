# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

The possible locations are the Okawa riverbank in Osaka, a residential garden in London and a street in Tampere, Finland. Identify the location, season and time of day.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three strings. Give the city name in English, the season ("spring", "summer" or "winter") and the time of day ("morning", "afternoon" or "night"), in that order.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
