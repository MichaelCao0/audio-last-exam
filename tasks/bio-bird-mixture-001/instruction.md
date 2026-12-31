# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Which three of these six species can you hear in the mix? Choose from Pacific Wren, Red-breasted Nuthatch, Song Sparrow, Steller’s Jay, Varied Thrush and White-crowned Sparrow.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of three distinct English names from the list in any order.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
