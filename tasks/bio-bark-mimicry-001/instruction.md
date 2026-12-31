# Auditory reasoning

Listen to `/workspace/input.wav`. The 48-second file contains 16 separate recordings in playback order. Each occupies a three-second interval, including quiet padding. The first interval is 0–3 seconds, the second is 3–6 seconds, and the last is 45–48 seconds.

For each interval, identify the animal making the main bark-like sounds. Several barks in the same interval count as one item.

- `A` — A dog barking
- `B` — A parrot imitating a dog

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be a single string of 16 uppercase letters, each either `A` or `B`, in playback order. Do not include separators, spaces, or an explanation.

All 16 positions must be correct to earn 1 point. Any error, omission, extra field, or invalid format scores 0.
