# Auditory reasoning

Listen to `/workspace/input.wav`.

A steel ball rolls inside the hollow walls of a wooden box. Reconstruct the internal partitions. Unfolding the four faces around the box and merging the shared corner cells yields a grid of 14 rows and 6 columns. The bottom wraps back to the top. The left and right edges are closed. Movement is orthogonal only.

Encode each row as "xxxxx/yyyyyy". From left to right, the five bits before the slash describe walls between adjacent columns within the row. The six bits after it describe walls between this row and the next, in column order. Use 1 for blocked and 0 for open. Mark all four sides of a solid cell as blocked. The row below the last row is the first row.

For example, "10001/001000" blocks movement between columns 1 and 2 and between columns 5 and 6 within the row. Only column 3 is blocked toward the next row. This example illustrates the format only.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return an array of 14 row strings in order. You may start at any row and reflect the entire layout horizontally, vertically or both.

Every required part must be correct. Missing items, extra fields and incorrect types fail.
