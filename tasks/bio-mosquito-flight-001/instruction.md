# Auditory reasoning

Listen to `/workspace/input.wav`. You will hear six separate recordings of six different mosquitoes in flight. They may be from different species. Each recording lasts 0.22 seconds and starts at 0.20, 1.00, 1.80, 2.60, 3.40 or 4.20 seconds, in that order.

Determine the sex of each mosquito from its flight sound. Use `F` for female and `M` for male. There is no fixed number of males or females.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a single string of six letters in playback order, with no spaces or separators. All six positions must be correct to receive 1 point. Otherwise the score is 0.
