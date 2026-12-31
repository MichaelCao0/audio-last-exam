# Auditory reasoning

Listen to `/workspace/input.wav`. It contains four separate crying episodes from the same infant, each lasting 10 seconds.

Use the first episode (0–10 s) as your reference. The recorded cause was **B**, a need for contact or companionship. Compare each of the other episodes with this reference. Which cause was most likely recorded for each one?

- **A** — Hunger (the infant wanted to feed)
- **B** — A need for contact or companionship
- **C** — Physical discomfort

Give one label for each interval in playback order: 10–20 s, 20–30 s, then 30–40 s. Labels may repeat and may match the reference. Do not include the reference in your answer.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be a single string of three letters from A, B and C without separators. Do not include an explanation.

All three positions must match. Missing items, extra fields and incorrect types fail.
