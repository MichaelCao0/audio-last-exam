# Gear motion and mechanical sound

Watch /workspace/input.mp4 with sound. Use both the gear motion and the synchronized audio to answer. For waveform analysis, /workspace/input.wav contains the same recording in lossless form. Use only one audio track at a time. The six consecutive clips form **one task with four required parts**. Times below are seconds on the 67-second timeline unless stated otherwise. A timing match alone does not establish which part is damaged.

## G001 · Matching a sound pattern to a rotation

Compare A1 (0–10 s) and A2 (10–18 s). The same machine runs at two speeds. Compare the protruding shaft end facing the camera with the large gear carrying a colored stain. A group is one complete repeating pattern in the level of the high-frequency mechanical sound, even when it contains several peaks.

Return five entries in order.

1. Which part completes one revolution per group? Give a three-string array containing the part ("shaft" or "gear"), its main color ("black" or "white"), and its position relative to the other part ("above" or "below").
2. Estimate the group duration in A1 in seconds.
3. Estimate the group duration in A2 in seconds. Each duration must be within 0.020 s of the reference, inclusive. The order from shorter to longer must also be correct.
4. Give a two-integer array with the nearest whole number of groups per revolution of the large stained gear in A1 and A2, respectively.
5. Give the usual number of prominent rises within one group in A1 as an integer.

For each remaining part, select one uppercase letter A, B or C for each numbered item, in order.

## S001 · Does the sound identify one wheel? (18–32 s)

Compare the upper small wheels with the larger wheels below. Use the entire 14 s clip. A brightness cycle need not be a complete turn.

1. Which rate is closest to the strongest modulation of broadband loudness between 4 and 12 Hz? Use the spectrum of short-window RMS levels, for example 1–5 ms windows.
   - A. 4.6 Hz
   - B. 7.0 Hz
   - C. 9.3 Hz

2. After compensating for camera motion, compare the silver wheel directly below the two top discs with the large silver wheel at lower left. Which pair best describes the dominant brightness fluctuations of the two wheel faces, in that order?
   - A. 3.5 Hz and 9.3 Hz
   - B. 7.0 Hz and 7.0 Hz
   - C. 9.3 Hz and 3.5 Hz

3. What does the comparison establish about a one-to-one match with a revolution?
   - A. No unique match. Harmonics and repeated visual features leave the number of features per turn unresolved.
   - B. The lower-left wheel is uniquely identified because two sound pulses prove one complete turn.
   - C. The upper silver wheel is uniquely identified because its brightness peak proves one complete turn per sound cycle.

## S002 · What changes with the drive? (32–52 s)

Compare C1 (32–38 s) with C2 (38–52 s) from the same viewpoint. Use times relative to the beginning of each clip.

1. When do the visible central gears start turning?
   - A. Both clips begin with them turning.
   - B. C1 starts in motion. C2 starts turning about 2.5 s in.
   - C. C1 starts turning about 2.5 s in. C2 is already running at its start.

2. During steady operation, how does the row of teeth in shadow immediately below the small gear change?
   - A. Sharp and nearly stationary in C1, blurred into a moving band in C2.
   - B. Blurred in C1, sharp and nearly stationary in C2.
   - C. Sharp and nearly stationary in both.

3. Compare the rhythm and the mean power from 1 to 3 kHz in C1 at 3–6 s and C2 at 1–4 s. Which observation fits?
   - A. C1 has stronger rhythmic clatter and about 6 dB more power.
   - B. C2 has stronger rhythmic clatter and about 6 dB more power.
   - C. Power differs by under 1 dB and the clatter is equally prominent.

4. Can this sound change be assigned to one gear?
   - A. Yes. Only the large central gear changes motion.
   - B. Yes. One gear alone produces the rhythmic peak because it is the lowest visible wheel.
   - C. No. Several parts change motion together and the recording mixes their sounds.

## S003 · Which wheel faces can be timed? (52–67 s)

Follow the mesh points and distinguish speech from machine sound. Use clip-relative times and compare repeating patterns during steady running, approximately 1–10 s.

1. How do the sounds overlap?
   - A. Speech starts first and stops when the gears start.
   - B. The machine starts near 0.3 s. Speech enters near 3.4 s, with the machine still audible in pauses.
   - C. Speech and machine sound first appear together near 3.4 s.

2. What is in mesh with the lower edge of the small forward gear on the central compound wheel?
   - A. The upper edge of the large pale wheel below.
   - B. The left-hand black spoked wheel.
   - C. The large gear on the hollow shaft at the top.

3. Which observations support rough whole-turn estimates? Use the full surface pattern, allowing for occlusion and blur.
   - A. Only the blurred upper teeth can be timed. The two lower wheels have no repeating pattern.
   - B. The pale wheel repeats near 0.44 s and the dark wheel behind it near 0.22 s. The top teeth are individually clear.
   - C. The pale wheel repeats near 0.22 s and the perforated dark wheel behind it near 0.44 s. The upper teeth smear together.

4. Which event is the best indicator of a full turn of the dark perforated wheel?
   - A. The next hole crosses the same point, about 0.11 s later.
   - B. The central fastener remains in the same position in two successive frames.
   - C. The same asymmetric brightness pattern returns together with the hole pattern.

## One submission

Write a single JSON object to /workspace/answer.json. Its only field must be "answer", an array of four arrays in G001, S001, S002, S003 order with lengths 5, 3, 4 and 4. In G001, use JSON numbers for seconds and integers for counts. In the other three arrays, use a separate uppercase single-letter string for each choice. Include no explanation or extra fields.

The score is 1 only if **all four parts are correct in the same submission**. Any wrong, missing, extra, out-of-order or malformed entry scores 0 for the entire task. There is no partial credit.
