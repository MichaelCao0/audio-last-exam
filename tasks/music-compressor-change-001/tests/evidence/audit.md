# Controls changed between exports

The source in each pair is a single original render of synthesized drums and bass. Only one numeric compressor control differs between the two passes. Each pass begins with zero gain reduction. The peak detector is stereo-linked. Both prints are matched to the same RMS after processing. That normalization is outside the compressor.

Compare the two dictionaries in each event record. Attack and release are in milliseconds. Threshold is signed dBFS, so a move from −15 to −24 dBFS is down. The ratio value is the number before the colon in conventional ratio notation. There is no constraint that a setting must occur exactly once in a response.

Run `python reproduce.py` with NumPy. The ground truth comes from the logged interventions. Different compressor designs can produce similar perceptual effects, so this is an exploratory item.
