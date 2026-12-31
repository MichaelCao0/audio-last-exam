# How much does each walker weigh?

Play the silent video `/workspace/input.mp4` and the stereo recording `/workspace/input.wav` together from the start. The two clips show different people, one man and one woman. Use their movements and the sounds of their footsteps to estimate each person's body weight in kilograms.

| Clip | Playback time | Person to assess |
| --- | --- | --- |
| A | 0.0–6.2 s | The person walking down the stairs |
| B | 6.2–14.5 s | The person walking on a level floor |

## Submission

Write a JSON object to `/workspace/answer.json` with only the field `"answer"`. Its value must be an array of two finite JSON numbers in playback order, `[weight_A_kg, weight_B_kg]`. Give one number per person without units or ranges.

The score is 1 if **both** estimates are within ±2.5 kg of their respective reference weights, including the endpoints. Otherwise the score is 0. There is no partial credit.
