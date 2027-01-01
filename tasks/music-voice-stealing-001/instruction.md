# Auditory reasoning

Listen to `/workspace/input.wav`. In each of five three-second clips a player presses five different keys in succession and holds them down. The synthesizer has only four voices.

When the fifth key is pressed, which earlier note gets cut off? Number the first four notes by the order in which they entered, starting at 1.

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Return five integers in one array in clip order. All five must be correct.
