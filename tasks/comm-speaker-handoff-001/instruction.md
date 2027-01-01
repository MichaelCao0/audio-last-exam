# Auditory reasoning

Listen to the stereo recording in `/workspace/input.wav`. Contestants A, B and C try the microphone in order, three seconds each.

Two games follow, starting at 9 and 13 seconds. Each has two 2-second rounds. The same two contestants play both rounds of a game, each calling out one digit at the same time. They may switch sides.

In each game, who was on your left in round one? What did that person call out in round two, and from which side?

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Return two arrays in game order, each containing the contestant letter, the digit as an integer and "L" or "R" from the listener's perspective. All entries must be correct.
