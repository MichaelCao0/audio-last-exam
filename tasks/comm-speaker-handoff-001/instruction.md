# Who started on the left, and what did they call out next?

You are checking the score sheet for a quiz show. Two contestants call out their answers at the same time. They may switch places between rounds. **Follow the contestant you hear on the left in round one.**

Listen to the 14-second stereo recording in `/workspace/input.wav`. Left and right are from the listener’s perspective.

| Time | What you hear |
|---|---|
| 0–9 s | Three contestants try the microphone individually. Label them A, B and C in order, three seconds each. |
| 9–11.5 s | Round one. Two of the contestants each say one digit in English, one on the left and one on the right. |
| 11.5–14 s | Round two. The same two people call out another pair of digits. |

The two digits in each round are different. Report the following in order.

1. Which contestant was on the left in round one?
2. What digit did **that contestant** say in round two?
3. What digit came from **the left** in round two?

If the contestants stayed in place, the last two answers will match. Write a JSON object with only the key `answer` to `/workspace/answer.json`. Its value must be an array containing the contestant letter (A, B or C) followed by two integers from 0 to 9. All three entries must be correct.
