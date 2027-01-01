# Tracking the left contestant

Both games use independent utterances from AudioMNIST, with the listener facing the contestants. The first nine seconds are three level-matched voice checks. Each source is band-limited, trimmed and given the same 12 ms edge treatment before rendering. The two spatial filters are the left and right BRUDEX directions. The first voice to enter is on the right twice and on the left twice. The first-round target switches sides in one game and stays in place in the other.

To reproduce, put the 17 files in the source manifest in `digits/`. For each angle (−60 for neg, +60 for pos), read `rir/rev_low/RIR_low_eMicRun_1_DOA_{angle}deg.mat` in the cited BRUDEX archive, using the signed integer without a plus sign. With h5py, save `f["data"][4:6,:].T` using np.save as `neg.npy` and `pos.npy`. Run `python reproduce.py FOLDER` with NumPy, SciPy and SoundFile. Source indices are 48 kHz sample offsets with an exclusive end.

Swapping the two channels independently in each of the four rounds gives 16 versions. All have exactly the same mono sum but 16 different answer arrays. A single version alone cannot exclude a lucky position guess.
