# Check assets, grading scripts and task isolation without starting a container.
import csv
import math
import re
import statistics
from collections import Counter
import concurrent.futures as cf
import json, os, sys, subprocess, shutil, tempfile, wave, hashlib, tomllib, runpy
from pathlib import Path
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
BASH = os.environ.get("ALE_BASH") or shutil.which("bash")


def read(path):
    return json.loads(path.read_text("utf8"))


def ensure(condition, message):
    if not condition:
        raise RuntimeError(str(message))


def verify_friction_trace(path, evidence, target):
    with path.open(encoding="utf8", newline="") as trace:
        rows = list(csv.DictReader(trace))
    ratios = [math.hypot(float(r["Fx_N"]), float(r["Fy_N"])) / -float(r["Fz_N"])
              for r in rows if r["valid"] == "1"]
    ensure(len(rows) == evidence["total_bins"] and len(ratios) == evidence["valid_bins"], path)
    ensure(round(statistics.median(ratios), 6) == target, path)


def verify(row):
    folder = Path("tasks") / row["task"]
    config = tomllib.loads((folder / "task.toml").read_text("utf8"))
    meta = read(folder / "metadata.json")
    ensure(config["schema_version"] == "1.4" and config["environment"]["network_mode"] == "no-network", folder)
    ensure(meta["classification"]["chapter"] == row["chapter"], folder)
    ensure(row["task"] == meta["task_id"] and config["task"]["name"] == "ale/" + row["task"], folder)
    for attr in ("domain", "chapter", "l1", "l2", "abilities", "ability_names", "skill"):
        ensure(meta["classification"][attr] == row[attr], (folder, attr))
    config_meta = config["metadata"]
    ensure(meta["review_id"] == config_meta["review_id"] == row["id"] == row["task"], folder)
    ensure(config_meta["domain"] == row["domain"] and config_meta["abilities"] == row["abilities"], folder)
    ensure(config_meta["taxonomy_l1"] == row["l1"] and config_meta["taxonomy_l2"] == row["l2"], folder)
    ensure(meta["source"]["id"] == row["source"], folder)
    ensure(config_meta["modality"] == meta["modality"] == row["mode"], folder)
    ensure(config_meta["exploratory"] == meta["exploratory"] == row["explore"], folder)
    ensure(sorted(row["media"]) == sorted(Path(a["path"]).name for a in meta["assets"]), folder)
    processing = meta["processing"]
    ensure(processing["sample_rate_hz"] == config_meta["sample_rate"] == 48000, folder)
    ensure(processing["channels"] == 2, folder)
    for kind, key in (("audio", "duration"), ("video", "visible")):
        seconds = config_meta[f"{kind}_duration_sec"]
        ensure(abs(seconds - row[key]) < .001, (folder, kind, "catalog duration"))
        ensure(abs(seconds - processing[f"{kind}_duration_s"]) < .001, (folder, kind, "metadata duration"))
    if "input.mp4" in row["media"]:
        embedded = row["task"] == "ind-gear-motion-001"
        ensure(processing["video_audio_streams"] == int(embedded), (folder, "MP4 audio track count"))
        if embedded:
            ensure(row["duration"] == row["visible"] and processing["native_sync"], folder)
            if shutil.which("ffprobe"):
                streams = json.loads(subprocess.check_output([
                    "ffprobe", "-v", "error", "-of", "json", "-show_entries",
                    "stream=codec_type,start_time,duration,sample_rate,channels",
                    str(folder / "environment/assets/input.mp4")
                ]))["streams"]
                ensure(sorted(s["codec_type"] for s in streams) == ["audio", "video"], folder)
                ensure(all(float(s["start_time"]) == 0 and
                           abs(float(s["duration"]) - row["duration"]) < .001 for s in streams), folder)
                track = next(s for s in streams if s["codec_type"] == "audio")
                ensure(int(track["sample_rate"]) == 48000 and track["channels"] == 2, folder)
    names = {"environment/Dockerfile", *(a["path"] for a in meta["assets"])}
    found = {p.relative_to(folder).as_posix() for p in (folder / "environment").rglob("*") if p.is_file()}
    ensure(found == names, (folder, found - names))
    for entry in meta["assets"] + meta["ground_truth_check"]["frames"]:
        file = folder / entry["path"]
        ensure(hashlib.sha256(file.read_bytes()).hexdigest() == entry["sha256"], file)
    evidence = meta["ground_truth_check"]
    for entry in evidence.get("files", []):
        file = folder / entry["path"]
        ensure(file.stat().st_size == entry["bytes"], file)
        ensure(hashlib.sha256(file.read_bytes()).hexdigest() == entry["sha256"], file)
    if "record" in evidence:
        record = folder / evidence["record"]
        ensure(hashlib.sha256(record.read_bytes()).hexdigest() == evidence["record_sha256"], record)
    with wave.open(str(folder / "environment/assets/input.wav"), "rb") as audio:
        ensure((audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) == (2, 2, 48000), folder)
        ensure(abs(audio.getnframes() / 48000 - row["duration"]) < .001, folder)
    judge = runpy.run_path(str(folder / "tests/evaluate.py"))["judge"]
    rule = read(folder / "tests/gt.json")
    with tempfile.TemporaryDirectory(prefix="ale-") as tmp:
        pred = Path(tmp) / "answer.json"
        logs = Path(tmp) / "logs"
        env = dict(os.environ, PATH=str(Path(BASH).parent) + os.pathsep + os.environ["PATH"],
                   ALE_WORKSPACE_DIR=Path(tmp).as_posix(), ALE_LOG_DIR=logs.as_posix(),
                   ALE_PYTHON=Path(sys.executable).as_posix())

        def run(script):
            subprocess.run([BASH, (folder / script).as_posix()], env=env, check=True, timeout=90)

        def reward(expected):
            run("tests/test.sh")
            ensure((logs / "reward.txt").read_text().strip() == str(expected), (folder, expected))
            report = read(logs / "report.json")
            ensure(report["reward"] == expected, folder)
            ensure(report["result"] == ("pass" if expected else "fail"), (folder, report))

        reward(0)
        run("solution/solve.sh")
        reward(1)
        value = rule["answer"]
        ensure(read(pred) == {"answer": value}, folder)
        if type(value) is list:
            wrong = value[:-1]
        elif type(value) is bool:
            wrong = not value
        elif type(value) is str:
            wrong = value + "_wrong"
        else:
            wrong = value + 1000
        pred.write_text(json.dumps({"answer": wrong}), encoding="utf8")
        reward(0)
        probes = [("", False), ("{}", False), ("[]", False), ("null", False), ('{"answer":null}', False),
                  ('{"answer":NaN}', False), ('{"answer":1,"answer":1}', False),
                  (json.dumps({"answer": value, "extra": 1}), False)]
        if type(value) in (bool, int):
            probes.append((json.dumps({"answer": int(value) if type(value) is bool else bool(value)}), False))
        walking = row["task"].startswith("daily-walking-weight-")
        cushioning = row["task"].startswith("forensics-box-cushioning-")
        bark = row["task"] == "bio-bark-mimicry-001"
        friction = row["task"].startswith("phys-friction-coefficient-")
        friction_set = friction and row["mode"] == "Audio only"
        if walking or cushioning or bark or friction_set or row["task"] == "ind-train-impact-001":
            clips = read(record)["input_clips"]
            ensure([c["source_id"] for c in clips] == row["sources"], folder)
            with wave.open(str(folder / "environment/assets/input.wav"), "rb") as wav:
                for clip in clips:
                    start, end = clip["input_audio_sample_frames"]
                    ensure(wav.tell() == start and [start, end] ==
                           [round(s * 48000) for s in clip["input_interval_s"]], folder)
                    ensure(hashlib.sha256(wav.readframes(end - start)).hexdigest() ==
                           clip["pcm_sha256"], folder)
                ensure(wav.tell() == wav.getnframes(), folder)
        if row["task"] == "bio-watermelon-ripeness-001":
            from itertools import product
            clips = read(record)["input_clips"]
            ensure(len(clips) == len(value) == 4 and [c["source_id"] for c in clips] == row["sources"], folder)
            with wave.open(str(folder / "environment/assets/input.wav"), "rb") as wav:
                for i, clip in enumerate(clips):
                    melons = clip["melons"]
                    target = clip["target_side"]
                    ensure([k for k, m in melons.items() if m["sound_shift_s"] == 0] == [target], folder)
                    ensure(melons[target]["label"] == value[i] == clip["answer"], folder)
                    start, end = clip["input_audio_sample_frames"]
                    ensure([start, end] == [round(t * 48000) for t in clip["input_interval_s"]], folder)
                    wav.setpos(start)
                    ensure(hashlib.sha256(wav.readframes(end - start)).hexdigest() == clip["pcm_sha256"], folder)
            for guess in product(("ripe", "unripe"), repeat=4):
                probes.append((json.dumps({"answer": guess}), list(guess) == value))
            for bad in [value + ["ripe"], " ".join(value), [1] * 4, ["RIPE"] * 4]:
                probes.append((json.dumps({"answer": bad}), False))
        if bark:
            ensure(len(clips) == len(set(row["sources"])) == 16, record)
            ensure([c["source_interval_s"] for c in clips] == processing["source_intervals_s"], record)
            ensure("".join(c["label"] for c in clips) == value and re.fullmatch("[AB]{16}", value), record)
            for i, clip in enumerate(clips):
                ensure(clip["position"] == i + 1 and clip["input_interval_s"] == [3 * i, 3 * i + 3], record)
                flipped = "B" if value[i] == "A" else "A"
                probes.append((json.dumps({"answer": value[:i] + flipped + value[i + 1:]}), False))
            for bad in [value.lower(), list(value), value[:-1], value + "A", " ".join(value), value + " "]:
                probes.append((json.dumps({"answer": bad}), False))
        if cushioning:
            from itertools import product
            ensure(len(clips) == 4 and [c["padded_box"] for c in clips] == value, folder)
            ensure([c["source_interval_s"] for c in clips] == processing["source_intervals_s"], folder)
            ensure(set(row["media"]) == {"input.wav", "input.mp4"} and
                   row["mode"] == "Audio with full video" and row["visible"] == row["duration"], folder)
            ensure(processing["video_source_ids_in_playback_order"] == row["sources"] and
                   processing["video_source_intervals_s"] == processing["source_intervals_s"], folder)
            fps = processing["frame_rate"]
            for clip in clips:
                for key in ("input", "content"):
                    ensure(clip[f"{key}_video_frames"] ==
                           [round(s * fps) for s in clip[f"{key}_interval_s"]], folder)
            for sequence in product("LR", repeat=4):
                probes.append((json.dumps({"answer": sequence}), list(sequence) == value))
            for bad in ["".join(value), value + ["L"], ["l"] * 4, [True] * 4]:
                probes.append((json.dumps({"answer": bad}), False))
        if walking:
            weights = {1: 97, 2: 44}
            ensure(sorted(c["participant"] for c in clips) == [1, 2], folder)
            ensure(value == [weights[c["participant"]] for c in clips] ==
                   [c["reference_kg"] for c in clips], folder)
            ensure(rule["axis_tolerances"] == {"0": 2.5, "1": 2.5}, folder)
            for c in clips:
                ensure(c["source_id"] == f"local-walk-p{c['participant']}-t{c['take']}", folder)
                ensure(c["input_video_frames"] == [round(s * 30) for s in c["input_interval_s"]], folder)
            a, b = value
            for da in (-2.5, 2.5):
                for db in (-2.5, 2.5):
                    probes.append((json.dumps({"answer": [a + da, b + db]}), True))
            for bad in [[a, a], [b, b], [a, b, a], [str(a), b], [a, True], [None, b]]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "ind-train-impact-001":
            # One ordered response for the two passes. Neither pass earns partial credit.
            ensure(value == [[2, "8506"], [4, "rear"]], folder)
            ensure([c["input_interval_s"] for c in clips] == [[0, 9.5], [9.5, 45.5]], folder)
            a, b = value
            for bad in [
                [[3, a[1]], b], [[a[0], "8456"], b], [a, [5, b[1]]], [a, [b[0], "front"]],
                [a], [b], [b, a], [a, b, a], a + b, [a[:1], b], [a, b[:1]],
                [[2.0, a[1]], b], [[a[0], 8506], b], [a, ["4", b[1]]], [a, [4.0, b[1]]],
                [a, [4, "rear", "front"]], [[2, "8506", "8456"], b],
            ]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "ind-gear-motion-001":
            # A single error anywhere in the four subanswers must zero the entire task.
            from copy import deepcopy
            ensure([len(part) for part in value] == [5, 3, 4, 4], folder)
            ensure([c["input_interval_s"] for c in read(record)["input_clips"]] ==
                   [[0, 10], [10, 18], [18, 32], [32, 38], [38, 52], [52, 67]], folder)

            def gear_probe(path, replacement, accepted=False):
                candidate = deepcopy(value)
                target = candidate
                for pos in path[:-1]:
                    target = target[pos]
                target[path[-1]] = replacement
                probes.append((json.dumps({"answer": candidate}), accepted))

            for i, part in enumerate(value):
                gear_probe([i], part[:-1])
                gear_probe([i], part + [part[-1]])
                probes.append((json.dumps({"answer": value[:i] + value[i+1:]}), False))
                for j, entry in enumerate(part):
                    if isinstance(entry, list):
                        for k, token in enumerate(entry):
                            gear_probe([i, j, k], token + 1 if type(token) is int else "invalid")
                    elif i:
                        gear_probe([i, j], "A" if entry != "A" else "B")
                    else:
                        gear_probe([i, j], entry + 1)
            for j, center in enumerate(value[0][1:3], start=1):
                for sign in (-1, 1):
                    for offset, ok in [(0.020, True), (0.02001, False)]:
                        gear_probe([0, j], round(center + sign * offset, 5), ok)
            for pair in ([0.32, 0.32], [0.325, 0.315]):
                gear_probe([0], [value[0][0], *pair, *value[0][3:]])
            gear_probe([0, 4], 2.0)
            gear_probe([0, 3, 0], True)
            gear_probe([0, 1], "0.306")
            gear_probe([1, 0], value[1][0].lower())
            gear_probe([3, 0], None)
            probes.append((json.dumps({"answer": value + value[:1]}), False))
        if row["task"] in {"ind-tap-map-001", "ind-tap-map-002", "ind-tap-map-003", "ind-tap-map-004"}:
            ensure(evidence["files"], folder)
            scan = read(record)
            events = scan["events"]
            ensure(len(events) == row["duration"] and len(value) == 7, folder)
            ensure(all(re.fullmatch("[01]{7}", line) for line in value), folder)
            cells = events[2:] + scan.get("withheld", [])
            ensure(len(cells) == 49 and {tuple(e["position"]) for e in cells} ==
                   {(r, c) for r in range(1, 8) for c in range(1, 8)}, folder)
            if row["task"] != "ind-tap-map-001":
                parent = Path("tasks/ind-tap-map-001")
                ensure(value == read(parent / "tests/gt.json")["answer"], folder)
                original = read(parent / "tests/evidence/observations.json")["events"]
                ensure(scan["parent_slots"] == [e["parent_slot"] for e in events], folder)
                ensure(sorted(e["parent_slot"] for e in cells) == list(range(3, 52)), folder)
                for event in events + scan["withheld"]:
                    source = original[event["parent_slot"] - 1]
                    for key in ("position", "spectral_centroid_hz"):
                        ensure(event[key] == source[key], (folder, key))
            inside, outside = (e["spectral_centroid_hz"] for e in events[:2])
            for event in cells:
                r, c = event["position"]
                f = event["spectral_centroid_hz"]
                ensure((value[r-1][c-1] == "1") == event["inside"] ==
                       (abs(f-inside) < abs(f-outside)), (folder, r, c))
                changed = value.copy()
                line = value[r-1]
                changed[r-1] = line[:c-1] + str(1-int(line[c-1])) + line[c:]
                probes.append((json.dumps({"answer": changed}), False))
                changed[r-1] = line[:c-1] + "?" + line[c:]
                probes.append((json.dumps({"answer": changed}), False))
            for bad in ["".join(value), [list(s) for s in value], value + value[:1],
                        [True, *value[1:]], [value[0]+" ", *value[1:]]]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "ind-component-detachment-001":
            windows = evidence["forecast_windows_s"]
            sources = meta["processing"]["source_ids_in_playback_order"]
            ensure(len(value) == len(set(sources)) == len(sources) == 8, folder)
            ensure(row["sources"] == sources == [w["source_id"] for w in windows], folder)
            intervals = meta["processing"]["source_intervals_s"]
            ensure([w["interval_s"] for w in windows] == [[end, end + 1] for _, end in intervals], folder)
        if evidence.get("record") == "tests/evidence/locations.json":
            locations = read(record)
            episodes = locations["episodes"]
            ensure([e["label"] for e in episodes] == value, record)
            ensure(all(e["setting"] == locations["options"][e["label"]] for e in episodes), record)
        if row["task"] == "med-rppg-seated-001":
            # A and C are within tolerance of each other, so a reversal also passes.
            windows = read(record)["windows"]
            ensure([sum(w["hr_bpm"]) / len(w["hr_bpm"]) for w in windows] == value, folder)
            for answer, ok in [
                (value[::-1], True), ([74, 83.9, 83.7], False),
                ([86.9, 71, 83.7], True), ([86.9, 71, 83.71], False),
                ([81.9, 76, 81.7], True), ([81.9, 76, 81.6999], False),
                ([83.9, 74, "83.7"], False), ([83.9, 74, True], False),
                ([83.9, 74, 83.7, 0], False),
            ]:
                probes.append((json.dumps({"answer": answer}), ok))
        elif type(value) is list:
            probes.append((json.dumps({"answer": list(reversed(value))}), rule.get("unordered", False)))
        if rule.get("unordered"):
            probes.append((json.dumps({"answer": value[:-1] + value[:1]}), False))
        # Each alias for an array entry must work in its intended position.
        for index, aliases in rule.get("labels", {}).items():
            for alias in aliases:
                variant = list(value)
                variant[int(index)] = alias
                probes.append((json.dumps({"answer": variant}), True))
        if friction_set:
            ensure(len(clips) == len(value) == len(set(row["sources"])) == 5, folder)
            ensure(rule["axis_tolerances"] == {str(i): 0.05 for i in range(5)}, folder)
            ensure([c["source_interval_s"] for c in clips] == processing["source_intervals_s"], folder)
            ensure([c["force_trace"] for c in clips] == [f["path"] for f in evidence["files"]], folder)
            for i, clip in enumerate(clips):
                ensure(clip["clip"] == "ABCDE"[i] and clip["input_interval_s"] == [3 * i, 3 * i + 3], folder)
                verify_friction_trace(folder / clip["force_trace"], clip, value[i])
                # Four correct answers cannot compensate for a single miss.
                for sign in (-1, 1):
                    miss = Decimal(str(value[i])) + sign * Decimal("0.050001")
                    bad = value[:i] + [float(miss)] + value[i+1:]
                    probes.append((json.dumps({"answer": bad}), False))
                probes.append((json.dumps({"answer": value[:i] + value[i+1:]}), False))
            for bad in (value[0], value + value[:1], [str(v) for v in value], [True] + value[1:]):
                probes.append((json.dumps({"answer": bad}), False))
        elif friction:
            ensure(rule["tolerance"] == 0.05, folder)
            verify_friction_trace(record, evidence, value)
        if row["task"].startswith("med-infant-cry-"):
            labels = read(record)
            episodes = labels["episodes"]
            ensure(len(episodes) == 4 and len({e["baby"] for e in episodes}) == 1, record)
            for e in episodes:
                ensure(e["cause_parents"] == e["cause_stop"], record)
                ensure(labels["mapping"][e["cause_stop"]] == e["label"], record)
            ensure("**" + episodes[0]["label"] + "**" in (folder / "instruction.md").read_text("utf8"), folder)
            ensure("".join(e["label"] for e in episodes[1:]) == value, record)
        if row["task"].startswith("bio-mosquito-flight-"):
            records = read(record)["records"]
            ensure(len(records) == len({r["source"]["individual_id"] for r in records}) == 6, record)
            ensure("".join(r["published_row"]["Sex"] for r in records) == value, record)
        if row["task"] == "music-missing-performer-001":
            import itertools
            segments = read(record)["segments"]
            choices = ["ABC", "AB", "AB", "AB", "AB"]
            ensure(len(segments) == len(value) == 5, folder)
            for part, letters, expected in zip(segments, choices, value):
                players = part["candidates"]
                ensure("".join(p["label"] for p in players) == letters, folder)
                missing = [p["label"] for p in players if not p["included"]]
                ensure(missing == [part["omitted_label"]] == [expected], folder)
            for letters in itertools.product(*choices):
                code = "".join(letters)
                probes.append((json.dumps({"answer": code}), code == value))
            for bad in [list(value), value[:-1], value.lower(), " ".join(value), value + " "]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "music-wind-seating-001":
            for mask in range(8):
                pairs = [pair[::-1] if mask & (1 << i) else pair for i, pair in enumerate(value)]
                probes.append((json.dumps({"answer": pairs}), True))
            for wrong in ([value[1], value[0], value[2]], [["H", "H"], *value[1:]], [*value[:2], ["A", "E"]]):
                probes.append((json.dumps({"answer": wrong}), False))
        if row["task"] == "bio-chopper-pair-001":
            for invalid in (["onion", "potato"], ["洋葱", "土豆"], ["D. Onion", "A. Potato"],
                            ["D.", "A"], ["D", "potato"], ["DA"], ["D", 1]):
                probes.append((json.dumps({"answer": invalid}), False))
        if row["task"] == "geo-metro-identify-001":
            for model in ("E235 series", "series E235", "E233"):
                probes.append((json.dumps({"answer": [*value[:2], model]}), False))
        if row["task"] == "comm-keyboard-text-002":
            probes.append((json.dumps({"answer": value.upper()}), True))
            for invalid in (value + ".", value + "!!!", value + " ", " " + value, "thi\u017f", "thi", "thiss"):
                probes.append((json.dumps({"answer": invalid}), False))
        if row["task"] in {"daily-jar-contents-001", "daily-jar-contents-002"}:
            # Only the seven listed English names are valid, including in unordered submissions.
            translations = ["纽扣", "核桃", "管形压珠", "干玉米粒", "金色亮片"]
            if rule["unordered"]:
                translations = ["塑料硬币", "串珠", "纽扣", "干玉米粒", "核桃"]
            for invalid in (translations, [translations[0], *value[1:]], [value[1], *value[1:]],
                            ["unlisted", *value[1:]], [None, *value[1:]]):
                probes.append((json.dumps({"answer": invalid}), False))
        if row["task"] == "daily-loading-crew-003":
            for index, phrase, accepted in [
                (0, "carry it on the shoulder", True),
                (3, "the right-hand loading platform", True),
                (3, "the platform on the right", True),
                (4, "return to the boat without it", True),
                (3, "the left-hand loading platform", False),
                (3, "the right-hand or left-hand loading platform", False),
                (4, "return to the boat with the sack", False),
            ]:
                variant = value.copy()
                variant[index] = phrase
                probes.append((json.dumps({"answer": variant}), accepted))
        if row["task"] == "daily-loading-crew-004":
            with_articles = ["pass the bricks from outside the truck",
                             "receive and stack the bricks in the truck bed", "load the bricks independently"]
            probes.append((json.dumps({"answer": with_articles[::-1]}), True))
            for index, phrase in enumerate(with_articles):
                variant = value.copy()
                variant[index] = phrase
                probes.append((json.dumps({"answer": variant}), True))
            for invalid in ("pass the bricks from inside the truck", "do not pass the bricks from outside the truck",
                            with_articles[1], "pass the bricks"):
                probes.append((json.dumps({"answer": [invalid, *value[1:]]}), False))
        if row["task"] == "sport-skating-motion-002":
            for invalid in ("straight forward", "forward-straight", "forward straight."):
                probes.append((json.dumps({"answer": [invalid, *value[1:]]}), False))
            for index, label in enumerate(value):
                direction, path = label.split()
                for alternative in (("backward" if direction == "forward" else "forward") + " " + path,
                                    direction + " right", direction, path):
                    variant = value.copy()
                    variant[index] = alternative
                    probes.append((json.dumps({"answer": variant}), False))
            probes.append((json.dumps({"answer": ["backward", "left"]}), False))
        if row["task"] == "forensics-tree-fall-001":
            for prediction, accepted in [
                ("The tree is about to topple over.", True),
                ("The tree comes down.", True),
                ("A tree is going to come down.", True),
                ("The tree came down.", True),
                ("A large tree is coming down.", True),
                ("A tree comes crashing down.", True),
                ("The tree will not come down.", False),
                ("A branch comes down.", False),
                ("The tree comes down or stays up.", False),
                ("The tree comes.", False),
                ("A large tree trunk will snap and fall to the ground.", True),
                ("The tree will not fall.", False),
                ("A branch will fall.", False),
                ("The tree may fall or stay upright.", False),
                ("There is a strange sound.", False),
            ]:
                probes.append((json.dumps({"answer": prediction}), accepted))
        if row["task"] in {"game-dice-face-014", "game-dice-face-015", "game-dice-face-016"}:
            faces = read(record)
            ensure(faces["source_id"] == row["source"] and faces["initial"] == value, folder)
            ensure(row["visible"] == row["duration"] and "input.mp4" in row["media"], folder)
            ensure(faces["initial_evidence"] == evidence["frames"][0]["path"], folder)
            ensure(faces["final_evidence"] == evidence["frames"][-1]["path"], folder)
            probes.append((json.dumps({"answer": faces["final"]}), False))
        if row["task"] == "game-dice-face-014":
            import itertools
            for perm in itertools.permutations(value):
                probes.append((json.dumps({"answer": perm}), True))
            for bad in [[2, 3, 4, 4], [2, 3, 4, 5, 5], [2, "3", 4, 5], [2, 3, 4, 5.0]]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "game-dice-face-015":
            # Only the three white dice may be permuted.
            for answer, ok in [([[5, 4, 5], 3], True), ([[5, 5, 4], 3], True),
                               ([[4, 4, 5], 3], False), ([[4, 5], 3], False),
                               ([[3, 5, 5], 4], False), ([[4, 5, 5], 5], False),
                               ([[4, 5, 5], [3]], False), ([4, 5, 5, 3], False)]:
                probes.append((json.dumps({"answer": answer}), ok))
        if row["task"] == "game-dice-face-016":
            for bad in ["6", 6.0, [6], 1, 2, 3, 4]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] == "med-snoring-posture-001":
            for left in [value[0], *rule["labels"]["0"]]:
                for right in [value[1], *rule["labels"]["1"]]:
                    probes.append((json.dumps({"answer": [left, right]}), True))
                    probes.append((json.dumps({"answer": [right, left]}), False))
        if row["task"] == "game-dice-material-face-002":
            for answer, ok in [([3, 6, 3], True), ([3, 6, 6], False), ([3, 6], False),
                               ([3, 3, 6, 6], False), (12, False), ([3, 3, "6"], False)]:
                probes.append((json.dumps({"answer": answer}), ok))
        for index, tol in enumerate(rule.get("strict_axis_tolerances", [])):
            for sign in (-1, 1):
                for delta, expected in [(tol - .001, True), (tol, False), (tol + .001, False)]:
                    variant = list(value)
                    variant[index] = value[index] + sign * delta
                    probes.append((json.dumps({"answer": variant}), expected))
        for index, tol in rule.get("axis_tolerances", {}).items():
            for delta, ok in [(tol, True), (-tol, True), (tol + .01, False), (-tol - .01, False)]:
                other = list(value)
                center = Decimal(str(value[int(index)]))
                other[int(index)] = float(center + Decimal(str(delta)))
                probes.append((json.dumps({"answer": other}), ok))
        for alias in rule.get("aliases", []):
            probes.append((json.dumps({"answer": alias}), True))
        if "tolerance" in rule:
            center = Decimal(str(value if "position" not in rule else value[rule["position"]]))
            for sign in (-1, 1):
                for margin, expected in [(0, True), (Decimal("0.00001"), False)]:
                    number = center + sign * (Decimal(str(rule["tolerance"])) + margin)
                    out = float(number)
                    if "position" in rule:
                        out = list(value)
                        out[rule["position"]] = float(number)
                    probes.append((json.dumps({"answer": out}), expected))
        if row["task"] == "game-maze-route-001":
            # All 56 diagrams equivalent under a shift or global reflection.
            for mirror in (False, True):
                layout = [r[:5][::-1] + "/" + r[6:][::-1] for r in value] if mirror else value
                rev = list(reversed(layout))
                flipped = [r[:6] + rev[(i + 1) % 14][6:] for i, r in enumerate(rev)]
                for variant in (layout, flipped):
                    for shift in range(14):
                        probes.append((json.dumps({"answer": variant[shift:] + variant[:shift]}), True))
            for j, bits in enumerate(value):
                for k, char in enumerate(bits):
                    if char == "/":
                        continue
                    changed = list(value)
                    changed[j] = bits[:k] + str(1 - int(char)) + bits[k + 1:]
                    probes.append((json.dumps({"answer": changed}), False))
            for bad in [value[1:], value * 2, [None] * 14, ["00000/00000x"] * 14]:
                probes.append((json.dumps({"answer": bad}), False))
        if row["task"] in {"bio-bird-mixture-003", "daily-loading-crew-004"}:
            import itertools
            for names in itertools.permutations(range(3)):
                for key in (0, 2):
                    other = [rule["labels"][str(i)][key] for i in names]
                    probes.append((json.dumps({"answer": other}), True))
            probes.append((json.dumps({"answer": [value[0], rule["labels"]["0"][0], value[2]]}), False))
        for text, expected in probes:
            pred.write_text(text, encoding="utf8")
            ensure(judge(pred, rule)[0] == expected, (folder, text, expected))
        return 3 + len(probes)


def verify_forecast_pair(name, original, metadata):
    variant, audio = metadata[name], metadata[original]
    ensure(variant["original_task_id"] == original, name)
    ensure(original in variant["overlapping_tasks"] and name in audio["overlapping_tasks"], name)
    ensure(variant["split_group"] == audio["split_group"] and variant["source"]["id"] == audio["source"]["id"], name)
    wav = "environment/assets/input.wav"
    assets = {a["path"]: a["sha256"] for a in variant["assets"]}
    ensure(set(assets) == {wav, "environment/assets/input.mp4"}, name)
    ensure({a["path"]: a["sha256"] for a in audio["assets"]} == {wav: assets[wav]}, name)
    intervals = variant["processing"]["source_intervals_s"]
    ensure(intervals == audio["processing"]["source_intervals_s"], name)
    window = variant["ground_truth_check"]["forecast_window_s"]
    ensure(window == audio["ground_truth_check"]["forecast_window_s"] and window[0] == intervals[-1][1], name)
    ensure(read(Path("tasks") / name / "tests/gt.json") == read(Path("tasks") / original / "tests/gt.json"), name)


def verify_catalog(catalog):
    friction_sets = [r for r in catalog if r["task"].startswith("phys-friction-coefficient-")
                     and r["mode"] == "Audio only"]
    ensure(len(friction_sets) == 2 and len({s for r in friction_sets for s in r["sources"]}) == 10,
           "audio-only friction trial coverage")
    walking = [r for r in catalog if r["task"].startswith("daily-walking-weight-")]
    ensure(sorted(s for r in walking for s in r["sources"]) ==
           [f"local-walk-p{p}-t{t}" for p in (1, 2) for t in (1, 2, 3)], "walking clip coverage")
    taxonomy = read(Path("taxonomy.json"))
    domains = {s["prefix"]: s for s in taxonomy["domains"]}
    codes = {s["code"]: s for s in taxonomy["abilities"]}
    folders = {p.name for p in Path("tasks").iterdir() if p.is_dir() and not p.name.startswith(".")}
    ensure(len(catalog) == len({r["id"] for r in catalog}) == len(folders), "duplicate or missing task")
    ensure(folders == {r["task"] for r in catalog}, "catalog does not match tasks/")
    counts = Counter()
    labels = Counter()
    metadata = {name: read(Path("tasks") / name / "metadata.json") for name in folders}
    for row in catalog:
        name, prefix = row["task"], row["domain"]
        ensure(re.fullmatch(r"[a-z]+(?:-[a-z0-9]+)+-[0-9]{3}", name) and name.startswith(prefix + "-"), name)
        domain = domains[prefix]
        ensure(row["l1"] == domain["name"] and row["chapter"] == domain["chapter"], name)
        ensure(row["abilities"] and len(set(row["abilities"])) == len(row["abilities"]), name)
        ensure(row["ability_names"] == [codes[c]["name"] for c in row["abilities"]], name)
        meta = metadata[name]
        referenced = set(meta["overlapping_tasks"])
        ensure(name not in referenced and referenced <= folders, (name, referenced - folders))
        for peer in meta.get("same_source_tasks", []):
            ensure(peer in folders and peer != name, (name, peer))
            ensure(name in metadata[peer]["same_source_tasks"], (name, peer))
            ensure(metadata[peer]["source"]["id"] == meta["source"]["id"], (name, peer))
            ensure(metadata[peer]["split_group"] == meta["split_group"], (name, peer))
        counts[prefix] += 1
        labels.update(row["abilities"])
    for forecast in ("tree-fall", "iced-branch"):
        verify_forecast_pair(f"forensics-{forecast}-av-002", f"forensics-{forecast}-002", metadata)
    for k, d in domains.items():
        regular = sum(r["domain"] == k and not r["explore"] for r in catalog)
        ensure(d["count"] == counts[k] == d["regular"] + d["exploratory"] and regular == d["regular"], k)
    for c, label in codes.items():
        ensure(label["count"] == labels[c], c)
    for group in taxonomy["ability_groups"]:
        number = sum(any(codes[c]["group"] == group["id"] for c in r["abilities"]) for r in catalog)
        ensure(group["count"] == number, group)


if __name__ == "__main__":
    catalog = read(Path("catalog.json"))
    ensure(BASH, "Install Bash or set ALE_BASH.")
    verify_catalog(catalog)
    if "--harbor" in sys.argv:
        from harbor.models.task.task import Task
        for entry in catalog:
            Task(Path("tasks") / entry["task"])
        print("Harbor loaded", len(catalog), "tasks", flush=True)
    with cf.ThreadPoolExecutor(6) as pool:
        print("PASS", len(catalog), "tasks,", sum(pool.map(verify, catalog)), "grading checks")
