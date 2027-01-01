# Fix the automatic volume dip in a broadcast mix

A broadcast mixer automatically lowers a stereo background feed when a microphone is active. After a settings change, the feed ducks at the wrong times and recovers differently. Diagnose the faulty preset, then restore the old behavior in as few button presses as possible.

The engineer replaced the background feed and microphone signals with test tones. Listen to `/workspace/input.wav`. Each row below has 2.4 seconds of audio followed by 0.1 seconds of silence.

| Signal | Test 1 starts | Test 2 starts |
|---|---:|---:|
| Original background feed | 0 s | 12.5 s |
| Microphone A test signal | 2.5 s | 15 s |
| Microphone B test signal | 5 s | 17.5 s |
| Output with the old preset | 7.5 s | 20 s |
| Output with the faulty preset | 10 s | 22.5 s |

Each preset is fixed across both tests. Only three settings can differ.

- **Detector** selects microphone A or B. Only that microphone triggers the dip.
- **Stereo link** is either off (0), so each side responds to its own trigger, or on (1), so activity on either side lowers both sides.
- **Release** is either 70 or 320 milliseconds. A trigger sets attenuation to 12 dB. In each subsequent silent 10 ms block, the remaining attenuation in dB is multiplied by exp(−10 / release). Each test starts with no attenuation. The microphone signals are not mixed into the outputs.

The following buttons toggle settings. Each costs one press. A combined button reverses both settings together.

| Button | Settings toggled |
|---|---|
| 1 | Detector |
| 2 | Stereo link |
| 3 | Release |
| 4 | Detector and stereo link |
| 5 | Stereo link and release |

**Report the faulty preset and a shortest repair that restores the old response on any input.** Write a JSON object with the single key `answer` to `/workspace/answer.json`. Its value must be an array of four entries, in order.

1. Faulty detector, the letter A or B.
2. Faulty stereo link, integer 0 or 1.
3. Faulty release, integer 70 or 320.
4. An array of button numbers in increasing order, without repeats.

All settings must be correct. Any shortest valid repair earns full credit.
