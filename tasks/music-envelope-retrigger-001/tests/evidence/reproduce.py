"""Original mono lead synth. Score key overlap from the event log, independent of audio."""

import numpy as np

SR = 48000
NOTES = [57, 64, 60, 66, 69, 62, 65, 59, 64]
START = [180, 590, 1060, 1380, 1990, 2420, 2860, 3180, 3720]
# Signed duration from next note-on to previous note-off, in milliseconds.
GATES = [[-46, 64, 32, -35, -51, 48, -43, -28], [52, -44, 43, -31, 66, -38, -52, 42]]
VELOCITY = [
    [97, 86, 113, 94, 106, 96, 114, 79, 109],
    [101, 96, 90, 114, 88, 107, 89, 116, 96],
]


def events(i, gates):
    return [
        dict(
            midi=p,
            velocity=VELOCITY[i][j],
            on_ms=t,
            off_ms=START[j + 1] + gates[j] if j < len(gates) else 4290,
        )
        for j, (p, t) in enumerate(zip(NOTES, START))
    ]


def truth(log):
    return [
        j + 1 for j, (a, b) in enumerate(zip(log, log[1:])) if b["on_ms"] < a["off_ms"]
    ]


def render(log):
    t = np.arange(5 * SR) / SR
    on = np.array([e["on_ms"] for e in log]) / 1000
    off = np.array([e["off_ms"] for e in log]) / 1000
    key = np.searchsorted(on, t, side="right") - 1
    pitch = np.array([e["midi"] for e in log])[np.maximum(0, key)]
    level = np.array([e["velocity"] for e in log])[np.maximum(0, key)] / 105
    # Last-key priority. The amplitude and filter EG restart only on a new gate.
    start = np.maximum.accumulate(np.where(np.r_[True, off[:-1] <= on[1:]], on, 0))
    age = np.maximum(t - start[key], 0)
    vel = np.convolve(level**0.85, np.hanning(385) / 192, mode="same")
    a = (1 - np.exp(-age / 0.009)) * (0.75 + 0.25 * np.exp(-age / 0.091))
    a *= np.exp(-np.maximum(t - off[key], 0) / 0.135)
    bright = 0.34 + 0.60 * np.exp(-age / 0.088) + 0.042 * np.sin(2 * np.pi * 3.1 * t)
    f = 440 * 2 ** ((pitch - 69 + 0.046 * np.sin(2 * np.pi * 5.1 * t)) / 12)
    phase = 2 * np.pi * np.cumsum(f) / SR
    y = sum(
        bright ** (k - 1)
        * (np.sin(k * phase) + 0.42 * np.sin(k * phase * 1.0032 + 0.32))
        / (k**0.79)
        for k in range(1, 13)
    )
    y = np.tanh(y * a * vel * 0.76)
    y[-4800:] *= np.linspace(1, 0, 4800)
    return y


def build():
    logs = [events(i, g) for i, g in enumerate(GATES)]
    x = np.concatenate([render(log) for log in logs])
    pcm = np.rint(x * 0.39 * 32767 / np.max(abs(x))).astype("<i2")
    return np.repeat(pcm[:, None], 2, axis=1), dict(
        notes=logs, answer=[truth(log) for log in logs]
    )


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
