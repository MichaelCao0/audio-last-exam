# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

The possible locations are a riverside in Osaka, a garden in London and a street in Tampere, Finland. Identify the city. Is the recordist walking on a snow-covered road or an ordinary dry road? Was it morning or night?

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three strings in order. Give the city name in English, "snow-covered road" or "dry road", and "morning" or "night".

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
