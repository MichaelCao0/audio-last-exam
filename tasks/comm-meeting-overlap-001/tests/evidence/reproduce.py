"""Reconstruct from the close-talk channels and timed transcript of MTG_32007."""

import hashlib
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

SR = 16000
REF = [("21", 86.76), ("20", 297.37), ("24", 229.73), ("22", 6.76)]
CUES = [
    (152.5, "credit", "talking"),
    (138, "taxes", "five"),
    (138, "different", "geometry"),
    (187, "middle", "absolutely"),
]


def build(folder):
    def sha(f):
        return hashlib.sha256(f.read_bytes()).hexdigest()

    def fade(z):
        z = z - z.mean()
        ramp = np.sin(np.linspace(0, np.pi / 2, 320)) ** 2
        z[:320] *= ramp
        z[-320:] *= ramp[::-1]
        return z

    transcript = folder / "gt_transcription.json"
    rows = json.loads(transcript.read_text())
    words = sorted(
        (s, e, w.lower(), p["ct_wav_file_name"][-6:-4])
        for p in rows
        for w, s, e in p["word_timing"]
    )
    signals = {}
    files = {}
    parts = []
    labels = {p: "ABCD"[i] for i, (p, _) in enumerate(REF)}
    for p, start in REF:
        filename = folder / f"close_talk/CT_{p}.wav"
        y, sr = sf.read(filename)
        assert sr == SR and np.isfinite(y).all()
        assert not any(
            a < start + 3.5 and b > start and who != p for a, b, w, who in words
        )
        ix = round(SR * start)
        ref = fade(y[ix : ix + int(3.5 * SR)])
        scale = 1 / np.sqrt(np.mean(ref**2))
        parts.append(np.pad(ref * scale, 4000))
        files[p] = dict(
            sha256=sha(filename),
            reference_s=[start, start + 3.5],
            gain=round(float(scale), 5),
        )
        signals[p] = y * scale
    cues = []
    ans = []
    rendered = set()
    for start, u, v in CUES:
        event = []
        for q in (u, v):
            hits = [
                (a, b, who)
                for a, b, w, who in words
                if w == q and start <= a < b <= start + 6
            ]
            assert len(hits) == (2 if q == "five" else 1)
            a, b, p = hits[0]
            event.append(dict(text=q, start=a, end=b, person=p, label=labels[p]))
        a, b = event
        overlap = min(a["end"], b["end"]) - max(a["start"], b["start"])
        assert (
            a["person"] != b["person"]
            and overlap > 0.12
            and abs(a["start"] - b["start"]) > 0.10
        )
        ans.append([a["label"], b["label"], 1 if a["start"] < b["start"] else 2])
        lo = round(start * SR)
        # Preserve synchronized headset timing. Only include people present in this excerpt.
        speakers = sorted({p for s, e, w, p in words if e > start and s < start + 6})
        z = fade(sum(signals[p][lo + 2400 : lo + 6 * SR - 2400] for p in speakers))
        if start not in rendered:
            parts.append(np.pad(z / np.sqrt(np.mean(z * z)), 2400))
            rendered.add(start)
        cues.append(
            dict(
                interval_s=[start + 0.15, start + 5.85],
                padding_per_side_s=0.15,
                speakers=speakers,
                words=event,
                overlap_s=round(overlap, 3),
            )
        )
    m = resample_poly(np.concatenate(parts), 3, 1)
    pcm = np.rint(0.91 * 32767 * m / abs(m).max()).astype("<i2")
    return np.repeat(pcm[:, None], 2, axis=1), dict(
        meeting="MTG_32007",
        transcript_sha256=sha(transcript),
        files=files,
        labels=labels,
        word_pairs=cues,
        answer=ans,
    )


if __name__ == "__main__":
    import sys

    pcm, rec = build(Path(sys.argv[1]))
    ref = Path(__file__).resolve().parents[2]
    published, sr = sf.read(ref / "environment/assets/input.wav", dtype="int16")
    assert sr == 48000 and np.max(abs(published.astype(int) - pcm)) <= 1
    assert rec["answer"] == json.loads((ref / "tests/gt.json").read_text())["answer"]
    print(rec["answer"])
