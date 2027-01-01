# Can the first round be skipped?

The same two speakers appear in both rounds. At fixed enrollment and second-round PCM, swapping only the first-round room responses changes the target from B to A. The answer changes from ["B", 2, 9] to ["A", 9, 9]. The references and second round are sample-identical in this pair. Reference clips were matched in RMS to remove a level-ranking cue.

The local stress test combined six reference orders, two first-round positions, two second-round positions, two relative gains and two assignments of digits to voices. These are 96 matched conditions sharing the same speakers, not 96 independent test items. Over this balanced set, identical retained inputs give an upper bound of 48/96 without the first round, 32/96 without references, 24/96 without the second round and 8/96 without audio.

For a diagnostic, separate the two sides with soft time-frequency power masks. Match both rounds jointly to two different reference speakers by summed cosine similarity of CAMPPlus embeddings. Decode the second-round digits using Vosk small English 0.15 with a digit vocabulary. Score non-unique digit outputs as failures. The resulting speaker label was correct in 96/96 conditions. All fields matched in 48/48 conditions with the submitted word assignment and 12/48 with the alternate recordings (speaker 02 saying two and 19 saying nine). The other 36 had multiple tokens in a separated stream.

These diagnostics use additional local models. They establish neither human performance nor cross-speaker generalization. The first-round side matters, but a single item can still be guessed.
