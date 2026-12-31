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


def clean(value, mode):
    if mode == "digits":
        return "".join(value.split()).replace("-", "")
    text = " ".join(value.casefold().split()).replace("’", "'")
    if mode in {"word", "phrase"}:
        text = text.rstrip(".,!?。！？，").strip()
    return text


def describes_fall(text):
    # Accept a single prediction about the tree or trunk, never a branch or a negation.
    subject = r"(?:(?:a|the|one) )?(?:(?:large|big|tall|old|whole|entire) )?(?:tree(?: trunk)?|trunk)"
    future = r"(?:(?:will|is about to|is going to|is|has|was|starts to|begins to|may|might|could) )?"
    breakage = r"(?:(?:snaps?|snapping|breaks?|breaking|splits?|splitting) (?:and |then |and then ))?"
    motion = (
        r"(?:fall|falls|falling|fallen|fell|topple|topples|toppling|toppled|"
        r"collapse|collapses|collapsing|crash|crashes|crashing|come crashing|comes crashing)"
        r"(?: down| over)?"
    )
    # "Come" alone is ambiguous. Require the full phrasal verb "come down".
    motion = rf"(?:{motion}|(?:comes?|coming|came) down)"
    end = r"(?: to (?:the )?ground)?"
    pattern = (
        r"(?:(?:next|then|soon|i think|i predict|the sound of) )?"
        + subject + " " + future + r"(?:suddenly )?" + breakage + motion + end
    )
    return re.fullmatch(pattern, text) is not None


def equal(value, expected, rule, position=None):
    if type(expected) is list and rule.get("unordered"):
        if type(value) is not list or len(value) != len(expected):
            return False
        remaining = list(expected)
        for item in value:
            for index, target in enumerate(remaining):
                if equal(item, target, rule, index):
                    remaining.pop(index)
                    break
            else:
                return False
        return not remaining
    if type(expected) is list:
        return (type(value) is list and len(value) == len(expected)
                and all(equal(a, b, rule, i) for i, (a, b) in enumerate(zip(value, expected))))
    if type(expected) is str:
        if type(value) is not str:
            return False
        mode = rule.get("normalization")
        if describes_fall(clean(value, mode)):
            return True
        labels = [expected] + (rule.get("aliases", []) if position is None else [])
        labels += rule.get("labels", {}).get(str(position), [])
        return clean(value, mode) in {clean(label, mode) for label in labels}
    if type(expected) is bool:
        return value is expected
    if type(value) not in (int, Decimal):
        return False
    axis = rule.get("axis_tolerances", {}).get(str(position))
    if axis is not None or ("tolerance" in rule and position == rule.get("position")):
        number = Decimal(value)
        if not number.is_finite() or number.adjusted() > 12:
            return False
        target, tol = Decimal(str(expected)), Decimal(str(axis if axis is not None else rule["tolerance"]))
        return target - tol <= number <= target + tol
    return type(value) is int and value == expected


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, "missing_or_invalid_file"
        data = json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_fields,
                          parse_float=Decimal, parse_constant=reject_constant)
        if type(data) is not dict or set(data) != {"answer"}:
            return False, "expected_single_answer_field"
        match = equal(data["answer"], rule["answer"], rule)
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
