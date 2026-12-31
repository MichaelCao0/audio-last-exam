'''Deterministic binary verifier for a single Audio Last Exam task.'''
import json
import re
import sys
from decimal import Decimal, DecimalException
from pathlib import Path


def unique_fields(pairs):
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError("duplicate field")
    return dict(pairs)


def reject_constant(value):
    raise ValueError("non-finite value")


def valid_maze(answer, reference):
    # Rows wrap around the box. For reversed traversal, the far wall of
    # row i becomes the near wall of row i-1. Reflect both bit groups.
    if type(answer) is not list or len(answer) != 14:
        return False
    if any(type(r) is not str or not re.fullmatch("[01]{5}/[01]{6}", r) for r in answer):
        return False
    for start in range(14):
        for direction in (1, -1):
            rows = [(start + direction * j) % 14 for j in range(14)]
            for step in (1, -1):
                candidate = [
                    reference[j][:5][::step] + "/"
                    + reference[j if direction == 1 else (j - 1) % 14][6:][::step]
                    for j in rows
                ]
                if candidate == answer:
                    return True
    return False


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, "missing_or_invalid_file"
        data = json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_fields,
                          parse_float=Decimal, parse_constant=reject_constant)
        if type(data) is not dict or set(data) != {"answer"}:
            return False, "expected_single_answer_field"
        match = valid_maze(data["answer"], rule["answer"])
        return match, "correct" if match else "incorrect_or_wrong_type"
    except (ValueError, OSError, ArithmeticError, DecimalException, RecursionError, OverflowError):
        return False, "invalid_answer"


def main():
    pred, directory = map(Path, sys.argv[1:])
    rule = json.loads(Path(__file__).with_name("gt.json").read_text(encoding="utf-8"))
    ok, reason = judge(pred, rule)
    directory.mkdir(parents=True, exist_ok=True)
    report = {"result": "pass" if ok else "fail", "reward": int(ok), "reason": reason}
    (directory / "report.json").write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")
    (directory / "reward.txt").write_text(str(int(ok)) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
