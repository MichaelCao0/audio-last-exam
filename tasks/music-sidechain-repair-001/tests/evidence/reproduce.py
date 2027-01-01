"""Dual detector test. Reconstruct the PCM, enumerate settings and verify shortest repairs."""

import itertools
import json
import math
import wave
from pathlib import Path

import numpy as np

FS = 48000
N = 240
states = list(itertools.product([0, 1], repeat=3))
normal = (0, 1, 0)
fault = (1, 0, 1)
switches = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)]
actions = [a for n in range(6) for a in itertools.combinations(range(1, 6), n)]


def apply(state, action):
    z = np.array(state)
    for i in action:
        z ^= switches[i - 1]
    return tuple(map(int, z))


def gates(case):
    # Each bit is a 10 ms detector block. Case 0 compares trigger sources.
    # Case 1 compares stereo link. The other two cases are never in the input.
    patterns = [
        [
            [(20, 35, 2), (71, 83, 2), (158, 174, 2)],
            [(20, 35, 2), (110, 122, 2), (158, 174, 2)],
        ],
        [[(18, 39, 0), (83, 99, 1), (137, 151, 0)]] * 2,
        [
            [(17, 36, 1), (54, 62, 0), (179, 207, 2)],
            [(17, 36, 1), (98, 111, 0), (167, 180, 0)],
        ],
        [
            [(24, 38, 0), (44, 61, 1), (67, 73, 0), (133, 174, 2)],
            [(43, 62, 0), (80, 98, 1), (133, 174, 2)],
        ],
    ]
    out = np.zeros((2, N, 2), dtype=bool)
    for src, pulses in enumerate(patterns[case]):
        for a, b, ch in pulses:
            out[src, a:b, slice(None) if ch == 2 else ch] = True
    return out


def curve(state, case):
    src, link, slow = state
    trig = gates(case)[src]
    if link:
        trig = np.repeat(trig.any(1)[:, None], 2, 1)
    decay = math.exp(-0.01 / (0.32 if slow else 0.07))
    result = np.zeros((N, 2))
    for i, v in enumerate(trig):
        result[i] = np.where(v, -12.0, result[i - 1] * decay)
    return result


def signal(f):
    t = np.arange(480 * N)[:, None] / FS
    return 0.156 * np.sin(2 * np.pi * np.array(f) * t)


def pcm(z):
    return np.rint(np.clip(z, -0.95, 0.95) * 32767).astype("<i2")


def demo(case):
    dry = signal([300, 500])
    a, b = gates(case)
    play = lambda k: dry * np.repeat(10 ** (curve(k, case) / 20), 480, axis=0)
    return [
        pcm(x)
        for x in [
            dry,
            signal([800, 800]) * a.repeat(480, 0),
            signal([1000, 1000]) * b.repeat(480, 0),
            play(normal),
            play(fault),
        ]
    ]


def decode(block):
    power = lambda x: np.mean(x.astype(float).reshape(N, 480, 2) ** 2, 1)
    dry, A, B, ref, bad = map(power, block)
    return [(A > 1), (B > 1)], 10 * np.log10(ref / dry), 10 * np.log10(bad / dry)


def distance(x, y):
    return float(np.max(np.abs(x - y)))


def level(z):
    return 10 * np.log10(np.mean(10 ** (z / 10), axis=0))


def shortest(start, goal, indices):
    res = []
    for a in actions:
        end = apply(start, a)
        if all(distance(curve(end, i), curve(goal, i)) <= 0.2 for i in indices):
            res.append(a)
    return [q for q in res if len(q) == len(res[0])]


def reproduce():
    blank = np.zeros((4800, 2), dtype="<i2")
    x = np.concatenate(
        [part for case in [0, 1] for s in demo(case) for part in [s, blank]]
    )
    with wave.open("input.wav", "wb") as f:
        f.setparams((2, 2, FS, 0, "NONE", "not compressed"))
        f.writeframes(x.tobytes())
    with wave.open("input.wav", "rb") as f:
        raw = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(2, 5, -1, 2)
    obs = [decode(x[:, : 480 * N]) for x in raw]
    assert all(np.array_equal(v[0], gates(i)) for i, v in enumerate(obs))
    summary = {}
    for label, idx in [
        ("first", [0]),
        ("second", [1]),
        ("both", [0, 1]),
        ("aggregate_rms", [0, 1]),
    ]:
        value = level if label == "aggregate_rms" else lambda z: z
        possible = [
            [
                s
                for s in states
                if all(
                    distance(value(curve(s, i)), value(obs[i][channel])) <= 0.2
                    for i in idx
                )
            ]
            for channel in [1, 2]
        ]
        repairs = [
            set(shortest(b, a, range(4))) for a, b in itertools.product(*possible)
        ]
        summary[label] = dict(
            possible_normal_fault=possible,
            common_minimal=sorted(set.intersection(*repairs)),
        )
    assert summary["both"]["possible_normal_fault"] == [[normal], [fault]]
    solutions = shortest(fault, normal, range(4))
    assert (
        solutions
        == summary["both"]["common_minimal"]
        == shortest(fault, normal, [2, 3])
    )
    assert all(
        not summary[k]["common_minimal"] for k in ["first", "second", "aggregate_rms"]
    )
    assert all(
        distance(curve(fault, i) - curve(normal, i), 0) > 1 for i in [0, 1, 2, 3]
    )
    control = [
        dict(
            action=a,
            max_error_db=round(
                max(
                    distance(curve(apply(fault, a), i), curve(normal, i))
                    for i in [2, 3]
                ),
                3,
            ),
        )
        for a in actions
    ]
    report = dict(
        order=["detector B", "link on", "slow"],
        target=normal,
        fault=fault,
        accepted=solutions,
        inference=summary,
        hidden_checks=control,
    )
    Path("record.json").write_text(json.dumps(report, indent=2) + "\n")
    print(solutions, summary)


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
