# Auditory reasoning

Listen to `/workspace/input.wav`.

You will hear two recordings of the same food chopper, separated by one second of silence. Each recording starts after loading and contains one ingredient. Which ingredient is processed in each recording? Identify both in playback order.

A. Potato

B. Kiwifruit

C. Chinese cabbage

D. Onion

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, "answer". Use an ordered JSON array of two choice letters, one per recording. Both entries must be correct and in the right order. Do not include an explanation.
