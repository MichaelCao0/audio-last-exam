# Does the disappearing voice identify the rule?

The first demonstration eliminates quietest-first. The second eliminates oldest-first. Neither demonstration by itself determines the rule. In the two prediction clips, the earliest, weakest and fading tones are all different.

Keeping the query PCM fixed and replacing the demonstration policy yields three distinct answer pairs. An oldest-only heuristic gives [3, 1], a quietest-only heuristic [1, 2], and the fading heuristic [2, 3]. The last guess succeeds on the submitted instance even without calibration. Its success on one instance does not show that the policy was inferred.

Run reproduce.py with NumPy to verify the observed calibration losses, the held-out outcomes and the matched policies. A separate windowed Fourier check of the WAV recovered the same two predictions without using the event log. The task has a small hypothesis space.
