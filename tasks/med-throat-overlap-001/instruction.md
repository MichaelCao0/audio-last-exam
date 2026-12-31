# Recovering overlapping throat events

Use `/workspace/input.wav`. All intervals include their start and exclude their end.

The first ten seconds contain five isolated two-second reference signals in order. R1 is a liquid swallow, R2 a solid swallow, R3 a saliva swallow, R4 a cough and R5 a throat clear. The remaining nine seconds consist of three consecutive three-second test mixtures.

Each mixture contains one intact swallow reference and one intact non-swallow reference, at unknown start times and gains. A track may have inverted polarity. Each has a weaker delayed copy. Identify the two direct components and measure the start of the swallow minus the start of the other reference. Align the entire two-second waveforms, including their leading background. A reference may recur.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Do not include an explanation.

Return a flat array of three triples in mixture order. Give the integer swallow reference number, the integer non-swallow reference number and the signed lag in ms within 4 ms. Both IDs must be exact. All entries must be correct. Numeric tolerances include both endpoints.
