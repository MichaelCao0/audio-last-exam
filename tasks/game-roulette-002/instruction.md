# Where does the roulette ball settle?

Play the silent video `/workspace/input.mp4` and the stereo recording `/workspace/input.wav` in sync from time zero. The three consecutive spins of a single-zero roulette wheel occupy [0, 10), [10, 20) and [20, 30) seconds, in that order. The outer track is masked. In the last 0.40 seconds of each spin, only the two side arcs of the wheel remain visible. Use the timing of the impacts and the wheel motion to follow the ball through that interval. For each spin both the picture and sound end before the ball settles. A cut starts the next spin.

Which numbered pocket does the ball finally settle in on each spin? A pocket that the ball only touches or bounces out of does not count. Use the wheel motion and the sound of the rolling ball.

## Submission

Write a UTF-8 JSON object to `/workspace/answer.json` with exactly one field, `"answer"`. Its value must be an array of three integers from 0 through 36 in playback order. Do not include an explanation.

All three final pocket numbers must match in order for a score of 1. Any other answer scores 0.
