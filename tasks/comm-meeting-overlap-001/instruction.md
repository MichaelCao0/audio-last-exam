# Auditory reasoning

Listen to `/workspace/input.wav`. Four people at a meeting speak individually for four seconds each, in order A through D. Three six-second exchanges follow.

For each overlapping pair, who said each word, and which word started first?

1. First exchange — credit, talking
2. Second exchange — taxes, first occurrence of five
3. Second exchange — different, geometry
4. Third exchange — middle, absolutely

Compare word onsets even if a sentence began earlier.

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Return four arrays in the order above. Each contains two speaker letters in the listed word order, then the integer 1 or 2 for the earlier word. All entries must be correct.
