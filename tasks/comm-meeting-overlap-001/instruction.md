# Who said “geometry” each time?

You're checking the minutes of a discussion about what schools should teach. The transcript contains **geometry** twice. Someone says **different** over the first occurrence. The transcript has lost the speaker labels.

Listen to `/workspace/input.wav`. The first four clips are voice samples from elsewhere in the meeting. Use them to identify the speakers in the final room recording.

| Time | Recording |
|---|---|
| 0–4 s | Speaker A |
| 4–8 s | Speaker B |
| 8–12 s | Speaker C |
| 12–16 s | Speaker D |
| 16–28.3 s | The exchange to check |

Answer the following in order.

1. Who said **geometry** the first time?
2. Who said **geometry** the second time?
3. Who said **different**?
4. Which word **started** first in the overlap? Use 1 for the first **geometry** or 2 for **different**. Compare word onsets, regardless of who started their sentence first.

Write a JSON object with only the key `answer` to `/workspace/answer.json`. Its value must be an array of three speaker letters (A, B, C or D) followed by one integer. Letters may repeat. All four entries must be correct.
