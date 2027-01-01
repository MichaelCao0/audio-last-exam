# Held keys and occupied voices

Each clip is an original five-key polyphony test. A controlled voice dropout simulates a four-voice instrument. All key-up times are identical within a clip. At the fifth attack, one occupied voice enters a short release and its slot is reassigned. The other three original voices continue. Each of the four positions is affected at least once across the five clips.

The answer is the entry index of the prematurely ended voice. Voices have different levels, non-monotone pitch order and overlapping harmonics. Reversing the playback order of the five clips must reverse the five entries. The task does not require assuming a specific manufacturer's allocator.

Run `python reproduce.py` with NumPy to verify the event log against the audio and the answer.
