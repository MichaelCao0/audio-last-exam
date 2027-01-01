# Auditory reasoning

Listen to `/workspace/input.wav`. Each of four drum and bass mixes plays twice, three seconds per playback.

Between the two exports of each mix, the engineer changed one compressor setting. Which setting changed, and did its value increase or decrease? The exports have been level matched.

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Return four pairs in mix order. Each pair must contain "attack", "release", "threshold" or "ratio", followed by "up" or "down". Use the time in milliseconds for attack and release and the signed dB value for threshold. All pairs must be correct.
