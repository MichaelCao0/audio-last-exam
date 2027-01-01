"""Reproduce the two switch tests and audit all nine state-machine pairs."""

import json
import wave
from itertools import product
from pathlib import Path

import numpy as np

FS = 48000
t = np.arange(2 * FS) / FS


def normal(u):
    return np.where(
        u < 0, 0, np.where(u < 0.2, 5 * u, np.maximum(0.60, 1 - 2 * (u - 0.2)))
    )


def env(rule, test):
    # Seconds from start of a 2 s take.
    base = normal(t - 0.2)
    event = {"held": 0.28, "tail": 1.1, "forecast": 0.9}[test]
    if test == "tail":
        base = np.where(t < 0.9, base, np.maximum(0, 0.6 - (t - 0.9)))
    if rule == "L" and test != "tail":
        out = base
    else:
        initial = 0.4 if test != "forecast" else 0.6
        offset = initial / 5 if rule == "C" else 0
        attack = normal(t - event + offset)
        ramp = np.clip((t - event) / 0.006, 0, 1)
        out = base * (1 - ramp) + attack * ramp
    return out * np.clip((1.85 - t) / 0.30, 0, 1)


def render(vol, bright, test):
    def shape(x):
        return np.convolve(x, np.hanning(241) / 120, "same")

    v, h = shape(env(vol, test)), shape(env(bright, test))
    share = 0.08 + 0.68 * h
    ph = 2 * np.pi * 200 * t
    low = np.sin(ph)
    high = (np.sin(5 * ph) + 0.6 * np.sin(8 * ph)) / np.sqrt(1 + 0.6**2)
    y = 0.26 * v * (np.sqrt(1 - share) * low + np.sqrt(share) * high)
    assert np.max(abs(y)) < 0.95
    return np.rint(y * 32767).astype("<i2")


def measure(y, time):
    k = round(time * FS)
    x = y[k - 480 : k + 480].astype(float) / 32767
    p = abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    share = sum(p[13:]) / sum(p)
    return np.array([np.sqrt(2 * np.mean(x * x)) / 0.26, (share - 0.08) / 0.68])


def reproduce():
    chosen = "LC"
    pcm = {
        a + b: {s: render(a, b, s) for s in ["held", "tail", "forecast"]}
        for a, b in product("RCL", repeat=2)
    }
    takes = pcm[chosen]
    path = Path("input.wav")
    with wave.open(str(path), "wb") as f:
        f.setparams((2, 2, FS, 0, "NONE", "not compressed"))
        f.writeframes(
            np.repeat(np.concatenate([takes["held"], takes["tail"]]), 2)
            .astype("<i2")
            .tobytes()
        )
    with wave.open(str(path), "rb") as f:
        z = np.frombuffer(f.readframes(f.getnframes()), "<i2")[::2]
    observed = dict(zip(["held", "tail"], np.split(z, 2)))
    options = {}
    expected = {"R": -1, "C": 1, "L": 0}

    def decide(m):
        return np.sign(np.round((m - 0.6) * 10)).astype(int).tolist()

    for pair, v in pcm.items():
        y = measure(v["forecast"], 0.95)
        assert decide(y) == [expected[x] for x in pair], (pair, y)
    for sel in [["held"], ["tail"], ["held", "tail"]]:
        choices = [
            pair
            for pair, v in pcm.items()
            if all(np.max(abs(v[s].astype(int) - observed[s])) <= 1 for s in sel)
        ]
        options["+".join(sel)] = choices
    assert (
        options["held+tail"] == [chosen]
        and min(len(options["held"]), len(options["tail"])) > 1
    )
    report = dict(
        rules={"R": "reset", "C": "continue attack from current", "L": "legato"},
        pair=chosen,
        compatible=options,
        measured_50ms={
            s: measure(observed[s], time).round(4).tolist()
            for s, time in [("held", 0.33), ("tail", 1.15)]
        },
        sustain_before=measure(takes["forecast"], 0.85).round(4).tolist(),
        unplayed_after=measure(takes["forecast"], 0.95).round(4).tolist(),
        answer=decide(measure(takes["forecast"], 0.95)),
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
