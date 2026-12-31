# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Using only the original audio, reconstruct what the basketball does from release to the end of the clip.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of strings containing the events that occurred in chronological order. Choose from "caught directly by a player", "first bounce rises above the backboard", "rolls onto the ground", "rests or rolls briefly on top of the backboard", "bounces again after coming down", "misses", "goes through the hoop and net" and "hits the ground before being caught".

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
