# Will the next key make the sound swell again?

A keyboard player wants a smooth transition. They hold a key until the sound settles, then press another key without releasing the first. Will the sound get louder or softer? Will the tone get brighter or darker?

The player has only two earlier bench tests in `/workspace/input.wav`. The technician held pitch fixed so you can hear how the **level** and **brightness** controls respond.

| Time | What the technician did |
|---|---|
| 0–2 s | Pressed a key at 0.20 s. While the sound was still rising, pressed another at 0.28 s without releasing the first. |
| 2–4 s | Pressed a key at 2.20 s. Released it at 2.90 s. Pressed again at 3.10 s while the sound was fading. |

Each control independently follows one fixed rule.

- **Reset** starts from zero on every press.
- **Continue** starts rising from the current value on every press, at the original slope.
- **Legato** leaves the envelope alone if a key is still held. If all keys have been released, the next press starts from zero.

Each envelope normally rises linearly from 0 to 1 in 200 ms, falls to 0.60 over the next 200 ms and holds there. On release it falls from 0.60 to zero over 600 ms. A brief smoothing ramp suppresses clicks. Level controls RMS amplitude. Brightness controls the fraction of energy in the 1000 and 1600 Hz components relative to the total, including the 200 Hz fundamental.

**Predict a third test that is not played.** While the first key is still held at the settled value, the player presses a second key. Compare 50 ms after that press with just before it. Report the change in level first and brightness second. Use 1 for higher, 0 for unchanged and -1 for lower.

Write a JSON object with only the key `answer` to `/workspace/answer.json`. Its value must be an array of two integers. Both must be correct.
