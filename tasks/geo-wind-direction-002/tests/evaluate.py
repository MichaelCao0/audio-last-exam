'''Deterministic binary verifier for a single Audio Last Exam task.'''
import json
import sys
from decimal import Decimal, DecimalException
from pathlib import Path


def unique_fields(pairs):
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError("duplicate field")
    return dict(pairs)


def reject_constant(value):
    raise ValueError("non-finite value")


def within_limits(answer, rule):
    # The runner supplied no wind report. Check the format of that estimate only.
    if type(answer) is not list or len(answer) != 4:
        return False
    wind, first, second, louder = answer
    return (wind in (None, "N", "NE", "E", "SE", "S", "SW", "W", "NW")
            and type(louder) is int
            and [first, second, louder] == rule["answer"][1:])


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, "missing_or_invalid_file"
        data = json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_fields,
                          parse_float=Decimal, parse_constant=reject_constant)
        if type(data) is not dict or set(data) != {"answer"}:
            return False, "expected_single_answer_field"
        match = within_limits(data["answer"], rule)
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
