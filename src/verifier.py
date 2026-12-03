"""Verifier for the seating-constraint task. Reason codes are fixed in TEAM.md.

    verify(task, response) -> {"verdict": "PASS" | "FAIL", "reason": "CODE: detail"}

Baselines of a model that does not solve:  python -m src.verifier
"""
import argparse
import itertools
import re

from src.env import describe, first_violation, reset

VERSION = "v2"

ANSWER = re.compile(r"answer\s*:(.*)", re.IGNORECASE)


def _lines(response):
    # markdown emphasis and code ticks do not change the seating
    cleaned = (line.replace("*", "").replace("`", "").strip() for line in response.splitlines())
    return [line for line in cleaned if line]


def _names(text):
    return [p.strip().upper() for p in text.strip().rstrip(".").split(",")]


def _fail(code, detail):
    return {"verdict": "FAIL", "reason": f"{code}: {detail}"}


def verify_v1(task, response):
    """First version, kept so the same pool can be scored with both."""
    if not response or not response.strip():
        return _fail("EMPTY", "no text")
    answers = [_names(m.group(1)) for m in map(ANSWER.match, _lines(response)) if m]
    if not answers:
        return _fail("PARSE_ERROR", "no 'Answer:' line")
    if any(a != answers[0] for a in answers):
        return _fail("MULTIPLE_ANSWERS", f"{len(answers)} 'Answer:' lines that differ")
    order = answers[0]
    if sorted(order) != sorted(task["people"]):
        return _fail("INVALID_NAMES", f"need each of {', '.join(task['people'])} exactly once")
    broken = first_violation(task, order)
    if broken:
        return _fail("CONSTRAINT_VIOLATED", describe(broken))
    return {"verdict": "PASS", "reason": "OK"}


def verify(task, response):
    result = verify_v1(task, response)
    # v1 passed a correct line that the model then took back; the prompt requires it to be last
    if result["verdict"] == "PASS" and not ANSWER.match(_lines(response)[-1]):
        return _fail("PARSE_ERROR", "text follows the 'Answer:' line")
    return result


def baselines(start, count, n, m):
    """Pass rates of guessing: copy the listed order, best fixed answer, random order."""
    tasks = [reset(seed, n, m)[0] for seed in range(start, start + count)]
    rates = {
        order: sum(verify(t, "Answer: " + ", ".join(order))["verdict"] == "PASS" for t in tasks) / count
        for order in itertools.permutations(tasks[0]["people"])
    }
    best = max(rates, key=rates.get)
    return {
        "copy_listed_order": rates[tuple(tasks[0]["people"])],
        "best_fixed_answer": (", ".join(best), rates[best]),
        "random_order": sum(rates.values()) / len(rates),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=200)
    ap.add_argument("-n", type=int, default=5)
    ap.add_argument("-m", type=int, default=5)
    a = ap.parse_args()
    print(f"verifier {VERSION}, seeds [{a.start}..{a.start + a.count - 1}], n={a.n}, m={a.m}")
    for name, value in baselines(a.start, a.count, a.n, a.m).items():
        print(f"{name}: {value}")
