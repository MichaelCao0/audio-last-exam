# Does the recording support word-level attribution?

The source transcript and individual microphone checks are indexed in record.json. The first two target words overlap for 470 ms in the annotations. An independent open-vocabulary Vosk small English 0.15 pass on the individual microphones gives 420 ms of overlap. Both agree on the earlier word. The second occurrence of geometry comes from a third talker.

Use only the final room recording for the following diagnostic. Times here are relative to the start of that exchange. Channel 3 recognized both occurrences of geometry, while neither raw microphone transcribed different. To suppress the dominant talker, fit a 161-tap linear predictor of channel 3 from channel 0 over seconds 5–7, with 80 samples of context on each side at 16 kHz and a ridge term of 0.0001. Decode the residual. Different was recovered near 2.97 s. This uses only the supplied microphones.

For a separate, time-assisted attribution check, compare CAMPPlus embeddings of the reference samples with the room windows 3.48–4.26 s and 8.159–8.70 s and the residual window 2.97–3.51 s. The nearest references were D, A and B. On the raw mixture the last match was A. The residual similarity for B was only 0.129 vs 0.115 for the runner-up. The weaker word deserves a listening check.

On the submitted exchange, matching its first 0.77 s and last two seconds finds B and A, missing D. A shorter draft had only two targets, both identifiable at the edges. The final cut retains the second occurrence so that rule cannot recover all three names. Reference reordering alone is not evidence of generalization. No blind human evaluation was performed.
