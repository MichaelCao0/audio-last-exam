# Which sound will the keyboard cut off?

An older keyboard can play only three sounds at once. A key that has been released can still occupy a slot while its sound fades. When a fourth key is pressed, the keyboard has to cut one of the three sounds short.

Listen to the four tests in `/workspace/input.wav`. In every test, the original three tones are numbered by pitch, **1 for low (260 Hz), 2 for middle (430 Hz), 3 for high (730 Hz)**. They enter in different orders. Exactly one starts fading before the fourth key is due. The other two hold steady, though one may be very quiet.

The keyboard always uses the same rule. It cuts either the earliest sound to start, the quietest sound just before the new key, or the sound already fading after release.

| Time | What you hear |
|---|---|
| 0–3 s | Demonstration 1. A fourth tone enters at 2.10 s. |
| 3–6 s | Demonstration 2. A fourth tone enters at 5.10 s. |
| 6–9 s | Test 1. Playback stops just before the fourth tone would enter at 8.10 s. |
| 9–12 s | Test 2. Playback stops just before the fourth tone would enter at 11.10 s. |

The fourth tone is at 1130 Hz. Judge quietness by each tone’s RMS in the 40 ms ending 15 ms before the fourth key. Ignore the brief fade applied to all tones at each playback cutoff.

**Predict which original tone the keyboard would cut in Test 1 and Test 2.** Write a JSON object with only the key `answer` to `/workspace/answer.json`. Its value must be an array of two tone numbers in test order. Both must be correct.
