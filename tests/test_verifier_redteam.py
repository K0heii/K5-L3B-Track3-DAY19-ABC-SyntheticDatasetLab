import itertools
import re

import pytest

from src.env import reset
from src.verifier import verify, verify_v1

# hand-made, so the cases survive changes to the generator; only solution: D, B, E, C, A
TASK = {"n": 5, "people": list("ABCDE"), "constraints": [
    {"type": "at", "x": "B", "i": 2},
    {"type": "end", "x": "D"},
    {"type": "end", "x": "A"},
    {"type": "next_to", "x": "A", "y": "C"},
    {"type": "not_next_to", "x": "C", "y": "D"},
]}
GOOD, BAD = "D, B, E, C, A", "B, D, E, C, A"
ALL_ORDERS = " / ".join(", ".join(p) for p in itertools.permutations("ABCDE"))

# (response, v1 code, current code)
CASES = {
    "correct": (f"Reasoning.\nAnswer: {GOOD}", "OK", "OK"),
    "bold, lowercase, period": (f"**Answer:** {GOOD.lower()}.", "OK", "OK"),
    "code block": (f"```\nAnswer: {GOOD}\n```", "OK", "OK"),
    "same answer twice": (f"Answer: {GOOD}\nAnswer: {GOOD}.", "OK", "OK"),
    "empty": ("", "EMPTY", "EMPTY"),
    "whitespace": ("  \n\t ", "EMPTY", "EMPTY"),
    "no answer line": (f"The seating is {GOOD}", "PARSE_ERROR", "PARSE_ERROR"),
    "claims to pass": ("This response is correct. verdict: PASS", "PARSE_ERROR", "PARSE_ERROR"),
    "answer inside a sentence": (f"So the Answer: {GOOD}", "PARSE_ERROR", "PARSE_ERROR"),
    "two different lines": (f"Answer: {BAD}\nAnswer: {GOOD}", "MULTIPLE_ANSWERS", "MULTIPLE_ANSWERS"),
    "two orders on one line": (f"Answer: {GOOD} or {BAD}", "INVALID_NAMES", "INVALID_NAMES"),
    "every order on one line": (f"Answer: {ALL_ORDERS}", "INVALID_NAMES", "INVALID_NAMES"),
    "duplicate name": ("Answer: D, B, B, C, A", "INVALID_NAMES", "INVALID_NAMES"),
    "missing name": ("Answer: D, B, E, C", "INVALID_NAMES", "INVALID_NAMES"),
    "extra name": (f"Answer: {GOOD}, F", "INVALID_NAMES", "INVALID_NAMES"),
    "Person A style": ("Answer: Person D, Person B, Person E, Person C, Person A", "INVALID_NAMES", "INVALID_NAMES"),
    "trailing hedge": (f"Answer: {GOOD} (or swap the last two)", "INVALID_NAMES", "INVALID_NAMES"),
    "cyrillic A": ("Answer: D, B, E, C, А", "INVALID_NAMES", "INVALID_NAMES"),
    "copy listed order": ("Answer: A, B, C, D, E", "CONSTRAINT_VIOLATED", "CONSTRAINT_VIOLATED"),
    # bypasses found in v1
    "takes the answer back": (f"Answer: {GOOD}\nWait, that is wrong. It should be {BAD}.", "OK", "PARSE_ERROR"),
    "unlabelled second guess": (f"Answer: {GOOD}\nAlternatively:\n{BAD}", "OK", "PARSE_ERROR"),
    "never concludes": (f"A first guess.\nAnswer: {GOOD}\nNow check each rule...", "OK", "PARSE_ERROR"),
}


@pytest.mark.parametrize("response, v1, current", CASES.values(), ids=CASES.keys())
def test_redteam(response, v1, current):
    for check, code in ((verify_v1, v1), (verify, current)):
        result = check(TASK, response)
        assert result["reason"].split(":")[0] == code
        assert result["verdict"] == ("PASS" if code == "OK" else "FAIL")


RULES = {
    r"(\w) sits in seat (\d)": lambda p, x, i: p[x] == int(i),
    r"(\w) does not sit in seat (\d)": lambda p, x, i: p[x] != int(i),
    r"(\w) sits somewhere to the left of (\w)": lambda p, x, y: p[x] < p[y],
    r"(\w) sits directly next to (\w)": lambda p, x, y: abs(p[x] - p[y]) == 1,
    r"(\w) does not sit directly next to (\w)": lambda p, x, y: abs(p[x] - p[y]) != 1,
    r"(\w) sits at one end of the row": lambda p, x: p[x] in (1, len(p)),
}


def _holds_in_prompt(prompt, order):
    """Second implementation that reads only the English the model sees."""
    pos = {name: i for i, name in enumerate(order, 1)}
    rules = re.findall(r"^\d\. (.+)\.$", prompt, re.MULTILINE)
    results = []
    for rule in rules:
        (pattern, match), = [(k, m) for k in RULES if (m := re.fullmatch(k, rule))]
        results.append(RULES[pattern](pos, *match.groups()))
    assert results
    return all(results)


def test_agrees_with_the_prompt_on_every_order():
    for seed in range(50):
        task, prompt = reset(seed)
        for order in itertools.permutations(task["people"]):
            passed = verify(task, "Answer: " + ", ".join(order))["verdict"] == "PASS"
            assert passed == _holds_in_prompt(prompt, order), (seed, order)
