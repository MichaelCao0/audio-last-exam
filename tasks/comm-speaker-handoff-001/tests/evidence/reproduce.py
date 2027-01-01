"""Rebuild from AudioMNIST clips and the two BRUDEX stereo IR arrays. See CREDITS.md."""

import hashlib
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

FS = 48000
REF = ["09", "04", "19"]
# left/right tuples (speaker, digit, time of first active 10 ms frame, relative dB)
ROUNDS = [
    [("19", 6, 0.68, -1.3), ("09", 4, 0.53, 1.3)],
    [("09", 2, 0.55, -1.3), ("19", 5, 0.70, 1.3)],
    [("09", 3, 0.53, 1.3), ("04", 6, 0.66, -1.3)],
    [("09", 9, 0.64, 1.3), ("04", 4, 0.52, -1.3)],
]


def truth(rounds):
    out = []
    for r, s in zip(rounds[::2], rounds[1::2]):
        assert {v[0] for v in r} == {v[0] for v in s} and len({v[0] for v in r}) == 2
        who = r[0][0]
        k = next(i for i, v in enumerate(s) if v[0] == who)
        out.append(["ABC"[REF.index(who)], s[k][1], "LR"[k]])
    return out


def build(folder):
    files = {}

    def clip(w, d):
        (p,) = folder.glob(f"digits/{d}_{w}_*.wav")
        y, rate = sf.read(p)
        assert rate == FS and y.ndim == 1
        y = sosfilt(butter(5, [90, 8700], btype="bandpass", fs=FS, output="sos"), y)
        m = np.sqrt(np.mean(y[: len(y) // 480 * 480].reshape(-1, 480) ** 2, axis=1))
        active = np.flatnonzero(m > m.max() * 0.04)
        a, b = 480 * active[0], 480 * (active[-1] + 1)
        # All isolated utterances get identical edges, even when the source
        # recording had little pre-roll. Keep the active speech, including fricatives.
        z = y[a:b].copy()
        u = np.sin(np.linspace(0, np.pi / 2, 576)) ** 2
        z[:576] *= u
        z[-576:] *= u[::-1]
        files[p.name] = dict(
            sha256=hashlib.sha256(p.read_bytes()).hexdigest(), samples=[int(a), int(b)]
        )
        return z / np.sqrt(np.mean(z * z))

    ir = [np.load(folder / f"{d}.npy") for d in ("neg", "pos")]
    for i, h in enumerate(ir):
        assert h.shape == (96000, 2) and np.argmin(np.argmax(abs(h), axis=0)) == i
    buf = np.zeros((17 * FS, 2))
    for j, w in enumerate(REF):
        for k, d in enumerate([0, 1, 8]):
            x = clip(w, d)
            offset = (3 * j + k) * FS + (FS - len(x)) // 2
            buf[offset : offset + len(x)] = x[:, None]
        ref = buf[j * 3 * FS : (j + 1) * 3 * FS]
        ref *= 0.69 / np.sqrt(np.mean(ref**2))
    for j, r in enumerate(ROUNDS):
        mix = buf[(9 + 2 * j) * FS : (11 + 2 * j) * FS]
        for i, (who, digit, start, db) in enumerate(r):
            x = clip(who, digit)
            at = round(start * FS)
            z = fftconvolve(x[:, None], ir[i], axes=0)[: len(mix) - at]
            z *= 10 ** (db / 20) / np.sqrt(np.sum(z * z) / (2 * len(x)))
            mix[at:] += z
        mix[-4800:] *= np.linspace(1, 0, 4800)[:, None]
    assert len(files) == 17
    pcm = np.rint(buf * 0.91 / np.max(abs(buf)) * 32767).astype("<i2")
    evidence = dict(
        reference_labels=REF,
        reference_digits=[0, 1, 8],
        source_files=files,
        ir_sha256=[
            hashlib.sha256((folder / f"{p}.npy").read_bytes()).hexdigest()
            for p in ("neg", "pos")
        ],
        round_columns=["participant", "digit", "onset_s_in_round", "gain_db"],
        rounds_L_R=ROUNDS,
        answer=truth(ROUNDS),
    )
    return pcm, evidence


if __name__ == "__main__":
    import json
    import sys

    pcm, rec = build(Path(sys.argv[1]))
    ref = Path(__file__).resolve().parents[2]
    published, sr = sf.read(ref / "environment/assets/input.wav", dtype="int16")
    assert sr == FS and np.max(abs(published.astype(int) - pcm)) <= 1
    assert rec["answer"] == json.loads((ref / "tests/gt.json").read_text())["answer"]
    print(rec["answer"])
