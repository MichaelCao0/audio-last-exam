# Auditory reasoning

Listen to `/workspace/input.wav`. A keyboard player plays the same nine notes twice on a monophonic synthesizer. Each take lasts five seconds.

In each take, when did the player press the next key before releasing the previous one? Number the eight transitions from 1 to 8 in playback order. Count overlapping key presses, even though only one pitch sounds at a time.

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Return two arrays in take order, each listing all matching transition numbers as integers in ascending order. Both lists must be exact.
