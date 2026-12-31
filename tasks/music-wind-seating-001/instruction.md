# Auditory reasoning

Listen to the 80-second stereo recording in `/workspace/input.wav` and use the seating diagram in `/workspace/image1.jpg`. The diagram shows all nine musicians from the audience’s perspective. Left and right follow the listener facing the stage. The contrabassoon player is in seat E.

Which two seats are occupied by each of the following instruments, in this order?

1. Clarinets
2. Bassoons (excluding the contrabassoon)
3. Oboes

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of three pairs in the instrument order above. Each pair must be an array of two seat letters as strings. Use six distinct seats, excluding E. The order within each pair does not matter. All three pairs must be correct for credit. Do not include an explanation.
