# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

A violin sustains A. The piano score has four notes, one beat per second, in the order C4, D4, E4, F4. One note is played incorrectly and one is omitted. Identify the beat with the incorrect note, the note actually played and the beat with the omission. Middle C is C4. Count beats from 1.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three items in order. Give the incorrect beat as an integer, the actual note name with octave as a string and the omitted beat as an integer.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
