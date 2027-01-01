"""Nonmelodic polyphony tests. Render calibration, withhold both query outcomes."""

import json
import wave
from pathlib import Path

import numpy as np

FS = 48000
T = np.arange(3 * FS) / FS
F = [260, 430, 730, 1130]
# Slots are ordered by pitch. Each tuple gives trigger order, quietest track, fading track.
probes = [([1, 3, 2], 2, 1), ([2, 1, 3], 3, 3), ([3, 2, 1], 1, 2), ([1, 3, 2], 2, 3)]


def victim(i, rule):
    order, quiet, tail = probes[i]
    return {"oldest": order[0], "quietest": quiet, "released": tail}[rule]


def ramp(start, duration):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip((T - start) / duration, 0, 1))


def render(i, rule=None):
    order, quiet, tail = probes[i]
    x = np.zeros_like(T)
    for tag, hz in enumerate(F[:3], 1):
        y = (0.037 if tag == quiet else 0.145) * ramp(
            0.3 + 0.46 * order.index(tag), 0.012
        )
        if tag == tail:
            y *= 1 - 0.48 * ramp(1.52, 0.57)
        if rule and tag == victim(i, rule):
            y *= 1 - ramp(2.1, 0.009)
        x += y * np.sin(2 * np.pi * hz * T + 0.83 * tag)
    if rule:
        x += 0.106 * ramp(2.1, 0.009) * np.sin(2 * np.pi * F[3] * T)
        x *= 1 - ramp(2.71, 0.04)
    else:
        x *= 1 - ramp(2.094, 0.006)
    assert np.max(abs(x)) < 0.95
    return np.rint(x * 32767).astype("<i2")


def readout(x, t):
    sub = x[round((t - 0.02) * FS) : round((t + 0.02) * FS)] / 32767.0
    w = np.hanning(len(sub))
    return (
        2
        * abs(np.exp(-2j * np.pi * np.outer(F, np.arange(len(sub)) / FS)) @ (sub * w))
        / w.sum()
    )


def infer(x):
    old = 1 + readout(x, 0.52)[:3].argmax()
    before = readout(x, 2.065)[:3]
    quiet = 1 + before.argmin()
    relative = before / readout(x, 1.45)[:3]
    fade = 1 + relative.argmin()
    assert np.sum(relative < 0.8) == 1
    assert np.sort(before)[1] / min(before) > 1.6
    after = readout(x, 2.37)
    lost = None
    if after[3] > 0.05:
        assert np.sum(after[:3] < 0.003) == 1
        lost = 1 + after[:3].argmin()
    return list(map(int, [old, quiet, fade])), None if lost is None else int(lost)


def solve(clips):
    observations = [infer(x) for x in clips]
    models = [
        [i for i in range(3) if rule[i] == lost] for rule, lost in observations[:2]
    ]
    shared = set(models[0]) & set(models[1])
    assert len(shared) == 1
    rule_id = next(iter(shared))
    return observations, models, [obs[0][rule_id] for obs in observations[2:]]


def reproduce():
    bank = ["oldest", "quietest", "released"]
    x = np.concatenate([render(i, "released" if i < 2 else None) for i in range(4)])
    with wave.open("input.wav", "wb") as f:
        f.setparams((2, 2, FS, 0, "NONE", "not compressed"))
        f.writeframes(np.repeat(x, 2).astype("<i2").tobytes())
    with wave.open("input.wav", "rb") as f:
        clips = list(
            np.split(np.frombuffer(f.readframes(f.getnframes()), "<i2")[::2], 4)
        )
    obs, models, answer = solve(clips)
    assert all(len(s) == 2 for s in models)
    controls = {}
    for rule in bank:
        pack = [render(i, rule) for i in [0, 1]] + clips[2:]
        pred = solve(pack)[2]
        measured = [infer(render(i, rule))[1] for i in [2, 3]]
        assert pred == measured
        controls[rule] = pred
    assert len(set(map(tuple, controls.values()))) == 3
    report = dict(
        hz=F,
        probes=probes,
        measured_order_weak_release_and_loss=obs,
        compatible=[[bank[i] for i in m] for m in models],
        same_queries_different_calibration=controls,
        answer=answer,
    )
    print(report)
    Path("record.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    import os
    import tempfile

    # Rebuild in isolation. Never overwrite a task input or the verification record.
    ref = Path(__file__).resolve().parents[2] / "environment/assets/input.wav"
    start = os.getcwd()
    with tempfile.TemporaryDirectory() as wd:
        try:
            os.chdir(wd)
            reproduce()
            with wave.open(str(ref), "rb") as a, wave.open("input.wav", "rb") as b:
                assert a.getparams() == b.getparams()
                delta = np.frombuffer(a.readframes(a.getnframes()), "<i2").astype(
                    int
                ) - np.frombuffer(b.readframes(b.getnframes()), "<i2")
                assert np.max(np.abs(delta)) <= 1
        finally:
            os.chdir(start)
