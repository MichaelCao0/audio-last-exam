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


def matches(value, rule):
    # Positions and types are part of the four-part response contract.
    if type(value) is not list or len(value) != 4:
        return False
    expected = rule["answer"]
    for part, key in zip(value, expected):
        if type(part) is not list or len(part) != len(key):
            return False
    first, reference = value[0], expected[0]
    if first[0] != reference[0] or value[1:] != expected[1:]:
        return False
    if type(first[3]) is not list or len(first[3]) != 2:
        return False
    if any(type(x) is not int for x in [*first[3], first[4]]) or first[3:] != reference[3:]:
        return False
    tolerance = Decimal(str(rule["period_tolerance_s"]))
    for period, target in zip(first[1:3], reference[1:3]):
        if type(period) not in (int, Decimal):
            return False
        number = Decimal(period)
        center = Decimal(str(target))
        if not number.is_finite() or not center - tolerance <= number <= center + tolerance:
            return False
    return first[1] < first[2]


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, "missing_or_invalid_file"
        data = json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_fields,
                          parse_float=Decimal, parse_constant=reject_constant)
        if type(data) is not dict or set(data) != {"answer"}:
            return False, "expected_single_answer_field"
        match = matches(data["answer"], rule)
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
