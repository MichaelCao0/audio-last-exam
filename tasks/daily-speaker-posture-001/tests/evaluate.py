"""Exact ordered match. Do not return item-level feedback to the model."""
import json
from pathlib import Path
import sys


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, "missing_or_invalid_file"
        data = json.loads(file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    except (ValueError, OSError, RecursionError):
        return False, "invalid_json"
    if not isinstance(data, dict) or set(data) != {"answer"}:
        return False, "expected_single_answer_field"
    answer = data["answer"]
    if not isinstance(answer, list) or len(answer) != 6 or any(
            a not in ("standing", "sitting") for a in answer):
        return False, "invalid_answer"
    ok = answer == rule["answer"]
    return ok, "correct" if ok else "incorrect"


if __name__ == "__main__":
    pred, directory = map(Path, sys.argv[1:])
    gt = json.loads(Path(__file__).with_name("gt.json").read_text(encoding="utf-8"))
    ok, reason = judge(pred, gt)
    directory.mkdir(parents=True, exist_ok=True)
    report = {"result": "pass" if ok else "fail", "reward": int(ok), "reason": reason}
    (directory / "report.json").write_text(json.dumps(report), encoding="utf-8")
    (directory / "reward.txt").write_text(str(int(ok)) + "\n", encoding="ascii")
