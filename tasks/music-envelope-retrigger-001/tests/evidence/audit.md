# Separating release tails from held keys

The two takes use the same pitch sequence and note-on times. Key velocities vary. A transition counts if the second key goes down strictly before the first comes up. The note log records millisecond times. Compare adjacent events within each take. A release tail can be audible after key-up and is insufficient evidence on its own.

The monophonic synth gives the most recently pressed key priority. A continuous gate preserves the filter envelope, while a fresh gate starts a new attack. Both takes contain adjacent notes with and without overlap. Some transitions are played alike in both takes, so a simple difference between the two takes cannot label them all.

Run `python reproduce.py` with NumPy to check the render and key timings.
