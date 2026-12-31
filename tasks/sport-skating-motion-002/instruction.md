# Auditory reasoning

Listen to `/workspace/input.wav`. Play the silent `/workspace/input.mp4` from the same start time as the audio. The video covers the first 9.6 seconds only.

Watch the opening reference, which includes different parts of the trail. The audio continues without a break after the picture ends. For each of the following four windows, identify whether the skater is moving forward or backward and whether the path is straight or bends to the skater’s left or right. Use the skater’s own left and right based on which way they face. All times are measured from the start of the full recording.

1. 9.8–11.1 s
2. 12.0–14.6 s
3. 17.6–19.4 s
4. 21.4–25.0 s

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of four strings in chronological order. Each string must be one of "forward straight", "forward left", "forward right", "backward straight", "backward left" or "backward right". All four must be correct.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
