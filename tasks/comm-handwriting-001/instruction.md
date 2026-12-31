# Auditory reasoning

Listen to `/workspace/input.wav`. Time is measured from the start of the audio.

Using only the sound of the pencil moving against the paper, identify the single Chinese character completed during this recording.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return one character as a string. Preserve its exact written form. Traditional and simplified characters are distinct.

Every required part must be correct. Missing items, invalid formats or types, conflicting choices and values outside any specified tolerance fail.
