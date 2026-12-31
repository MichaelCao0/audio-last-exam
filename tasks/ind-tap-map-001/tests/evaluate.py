"""Binary scoring for a single response. No media processing is needed during grading."""
import json
import sys
from pathlib import Path


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError('duplicate key')
    return dict(pairs)


def reject(value):
    raise ValueError('nonfinite number')


def judge(file, rule):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return False, 'missing_or_invalid_file'
        data = json.loads(file.read_text(encoding='utf-8'), object_pairs_hook=unique, parse_constant=reject)
        if type(data) is not dict or set(data) != {'answer'}:
            return False, 'expected_single_answer_field'
        expected, actual = rule['answer'], data['answer']
        ok = type(actual) is type(expected) and actual == expected
        return ok, 'correct' if ok else 'incorrect_or_wrong_type'
    except (ValueError, OSError, ArithmeticError, RecursionError):
        return False, 'invalid_answer'


if __name__ == '__main__':
    file, logs = map(Path, sys.argv[1:])
    rules = json.loads(Path(__file__).with_name('gt.json').read_text(encoding='utf-8'))
    passed, reason = judge(file, rules)
    logs.mkdir(exist_ok=True, parents=True)
    report = {'result': 'pass' if passed else 'fail', 'reward': int(passed), 'reason': reason}
    (logs/'report.json').write_text(json.dumps(report)+'\n', encoding='utf-8')
    (logs/'reward.txt').write_text(str(int(passed))+'\n', encoding='ascii')
