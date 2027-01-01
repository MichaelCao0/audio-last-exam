# Can overall loudness or one probe reveal the repair?

The detector patterns in Test 1 have matching aggregate output levels but different timing. Their stereo sides are identical, hiding the link setting. In Test 2 the two detectors are identical and each pulse is unilateral, exposing the link but hiding the selected detector. Neither test alone nor aggregate levels from both uniquely determine the required diagnosis and repair.

An independent block-RMS readout compared the outputs with the dry signal at 0.75 s in Test 1 and on the right channel at 0.27 s in Test 2. The ratio of the two attenuation values 100 ms apart after the initial pulse gives the release time. These measurements recover A, linked, 70 ms for the old preset and B, independent, 320 ms for the faulty one.

The three faulty bits happen to differ from the target. Toggling all three is a shortcut on this particular item, so the grader also requires the actual faulty settings. Of 32 subsets, exactly [1, 5] and [3, 4] are shortest. Both pass on two extra trigger patterns with overlapping release tails. The other subsets either leave an error or take more presses. See reproduce.py and record.json for the full enumeration.
