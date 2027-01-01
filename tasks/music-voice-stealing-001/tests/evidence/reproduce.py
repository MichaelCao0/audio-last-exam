"""Voice dropout fixtures. All five keys remain down. Mute one occupied slot at note five."""

import numpy as np

SR = 48000
# MIDI note numbers in key-down order, velocities, and the key whose voice is taken.
CASES = [
    ([57, 64, 60, 71, 67], [104, 87, 109, 96, 105], 60),
    ([70, 58, 65, 62, 74], [84, 108, 96, 91, 106], 70),
    ([63, 72, 55, 67, 60], [107, 96, 83, 101, 92], 67),
    ([65, 53, 60, 69, 72], [99, 109, 92, 84, 97], 53),
    ([66, 62, 69, 59, 73], [83, 92, 96, 104, 108], 62),
]


def events(i, case):
    p, v, lost = case
    assert len(set(p)) == 5 and lost in p[:4]
    t = [160, 477 + 13 * i, 890 - 11 * i, 1210 + 8 * i, 1750 + 17 * i]
    return [
        dict(
            midi=n,
            on_ms=s,
            off_ms=2640,
            velocity=a,
            voice_end_ms=t[-1] if n == lost else 2640,
        )
        for n, s, a in zip(p, t, v)
    ]


def render(log):
    t = np.arange(SR * 3) / SR
    out = np.zeros_like(t)
    for e in log:
        u = np.maximum(t - e["on_ms"] / 1000, 0)
        v = e["velocity"] / 110
        env = (1 - np.exp(-u / 0.012)) * (0.76 + 0.24 * np.exp(-u / 0.43))
        release = 0.009 if e["voice_end_ms"] < e["off_ms"] else 0.075
        env *= np.exp(-np.maximum(t - e["voice_end_ms"] / 1000, 0) / release)
        ph = 2 * np.pi * 440 * 2 ** ((e["midi"] - 69) / 12) * u
        # Detuned reeds with a softer third harmonic and a decaying attack spectrum.
        osc = np.sin(ph) + 0.33 * np.sin(ph * 1.0027 + 0.35)
        osc += sum(
            np.sin(k * ph + 0.19 * k)
            * (0.45 + 0.45 * np.exp(-u / 0.16)) ** (k - 1)
            / k**0.64
            for k in range(2, 9)
        )
        out += osc * v * env
    y = np.tanh(out * 0.32)
    y[-2400:] *= np.linspace(1, 0, 2400)
    return y


def build():
    logs = [events(i, case) for i, case in enumerate(CASES)]
    x = np.concatenate([render(z) for z in logs])
    pcm = np.rint(x * 0.49 * 32767 / np.max(abs(x))).astype("<i2")
    answer = []
    for log in logs:
        (j,) = [i + 1 for i, e in enumerate(log) if e["voice_end_ms"] < e["off_ms"]]
        answer.append(j)
    return np.repeat(pcm[:, None], 2, axis=1), dict(notes=logs, answer=answer)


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
