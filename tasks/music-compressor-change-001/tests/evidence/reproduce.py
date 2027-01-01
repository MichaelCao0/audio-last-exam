"""Four original drum and bass tests through a stereo bus compressor with logged controls."""

import numpy as np

SR = 48000
KEYS = ("attack", "release", "threshold", "ratio")
# ms, ms, dBFS, ratio. Each pair shares one dry render and initial detector state.
PAIRS = [
    ((3, 135, -20, 5), (32, 135, -20, 5)),
    ((12, 238, -23, 4), (12, 56, -23, 4)),
    ((6, 115, -15, 4), (6, 115, -24, 4)),
    ((8, 98, -25, 2), (8, 98, -25, 7)),
]


def mix(i):
    rng = np.random.default_rng(27461 + i)
    x = np.zeros((3 * SR, 2))

    def add(step, y, pan):
        sample = round((0.085 + 0.16 * step) * SR)
        end = min(sample + len(y), len(x))
        x[sample:end] += y[: end - sample, None] * np.sqrt([1 - pan, 1 + pan])

    u = np.arange(round(0.42 * SR)) / SR
    for step in [
        [0, 3, 6, 10, 14],
        [0, 2, 7, 8, 13],
        [0, 5, 8, 11, 14],
        [0, 3, 7, 10, 12],
    ][i]:
        # A fast pitch drop followed by a damped membrane.
        kick = np.sin(2 * np.pi * ((49 + 2 * i) * u + 2.4 * (1 - np.exp(-u / 0.022))))
        click = rng.normal(size=len(u)) * 0.17 * np.exp(-u / 0.003)
        add(step, (kick * np.exp(-u / 0.102) + click) * rng.uniform(0.78, 1.0), 0.0)
    for step in [4, 9.75, 12]:
        noise = np.diff(rng.normal(size=len(u) + 1))
        body = (
            0.53
            * np.sin(2 * np.pi * (185 * u + 0.48 * (1 - np.exp(-u / 0.018))))
            * np.exp(-u / 0.067)
        )
        snare = body + 0.18 * noise * np.exp(-u / 0.055)
        add(step, snare * (0.31 if step == 9.75 else 1), -0.14)
    for step in range(16):
        noise = np.diff(rng.normal(size=len(u) + 1))
        hat = noise * np.exp(-u / (0.07 if step in (6, 14) else 0.021))
        add(
            step, hat * (0.063 if step % 2 == 0 else 0.036), 0.35 if step % 4 else -0.46
        )
    for step, note in zip(
        [0, 3, 6, 8, 11, 14],
        [
            [35, 42, 38, 40, 35, 33],
            [33, 36, 40, 35, 38, 31],
            [38, 41, 36, 33, 35, 36],
            [31, 38, 33, 34, 41, 33],
        ][i],
    ):
        t = np.arange(int(SR * 0.56)) / SR
        ph = 2 * np.pi * t * 440 * 2 ** ((note - 69) / 12)
        env = (
            (1 - np.exp(-t / 0.008))
            * np.exp(-t / 0.31)
            * np.minimum(1, (0.56 - t) / 0.11)
        )
        add(
            step,
            0.19 * (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.13 * np.sin(3 * ph)) * env,
            0,
        )
    x[-4800:] *= np.linspace(1, 0, 4800)[:, None]
    return x * 0.91 / np.max(abs(x))


def process(x, settings):
    attack, release, threshold, ratio = settings
    # Linked peak detection and first-order ballistics on gain reduction, in dB.
    peaks = np.max(abs(x.reshape(-1, 48, 2)), axis=(1, 2))
    target = (1 - 1 / ratio) * np.maximum(
        20 * np.log10(np.maximum(peaks, 1e-9)) - threshold, 0
    )
    rise, fall = np.exp(-1 / np.array([attack, release], float))
    reduction = np.zeros(len(peaks) + 1)
    for k, v in enumerate(target):
        coef = rise if v > reduction[k] else fall
        reduction[k + 1] = coef * reduction[k] + (1 - coef) * v
    curve = np.interp(np.arange(len(x)), np.arange(len(reduction)) * 48, reduction)
    y = x * 10 ** (-curve[:, None] / 20)
    return 0.063 * y / np.sqrt(np.mean(y * y))


def build():
    out = []
    changes = []
    rec = []
    for i, pair in enumerate([PAIRS[j] for j in [3, 2, 1, 0]]):
        x = mix(i)
        out.extend(process(x, params) for params in pair)
        (j,) = np.flatnonzero(np.array(pair[0]) != np.array(pair[1]))
        changes.append([KEYS[j], "up" if pair[1][j] > pair[0][j] else "down"])
        rec.append([dict(zip(KEYS, params)) for params in pair])
    z = np.concatenate(out)
    assert np.max(abs(z)) < 0.99
    return np.rint(z * 32767).astype("<i2"), dict(controls=rec, answer=changes)


if __name__ == "__main__":
    import json
    import wave
    from pathlib import Path

    folder = Path(__file__).resolve().parents[2]
    audio, record = build()
    with wave.open(str(folder / "environment/assets/input.wav")) as f:
        assert (f.getframerate(), f.getnchannels(), f.getsampwidth()) == (48000, 2, 2)
        y = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, 2)
    assert audio.shape == y.shape and np.max(abs(audio.astype(int) - y)) <= 1
    assert (
        record["answer"] == json.loads((folder / "tests/gt.json").read_text())["answer"]
    )
    print(record["answer"])
