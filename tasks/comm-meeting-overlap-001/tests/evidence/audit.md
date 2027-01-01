# Who spoke first?

The three exchanges come from unshifted, synchronized close-talk tracks of the same meeting. Each speaker receives one fixed gain derived from the reference sample. The second exchange supplies two separate word pairs. In the first, the earlier utterance contains the earlier word. In the second, the order reverses. The headset mix retains the original overlap. The prompt asks for word onsets because a speaker can be mid-sentence when the other word starts. No inference about intent or interruption etiquette is scored.

The timed transcript and headset IDs give the labels. The onset differences are 120, 260, 530 and 200 ms. An independent unconstrained Vosk small English 0.15 pass over the individual six-second headset clips gives 150, 270, 510 and 180 ms, in the same directions. The recognizer spells absolutely as absolutly. Absolute recording times in the evidence refer to the original meeting.

Run `python reproduce.py MTG_32007` with the pinned meeting directory, NumPy, SciPy and SoundFile. Each exchange uses 5.7 seconds of speech with 150 ms padding on each side. Reference windows and exchange windows do not intersect.
