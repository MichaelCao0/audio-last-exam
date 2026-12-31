# Auditory reasoning

Listen to `/workspace/input.wav`. It contains eight 4-second excerpts labeled A through H in playback order, with 0.5 seconds of silence between them. Each excerpt is from a different recording of a different machine.

For each excerpt, predict whether a large component will unexpectedly come loose from its mounting and separate, drop out or be ejected within one second after the excerpt ends in the original recording. A detached component need not hit the ground to count. Normal movement, shaking alone, small debris or movement of a part that was already on the ground do not count.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of exactly eight integers in order A through H. Use 1 for detachment or ejection and 0 otherwise. Do not include an explanation.

The reward is 1 only if all eight predictions are correct. A wrong, missing or extra element, incorrect type or extra field receives 0.
