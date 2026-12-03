"""Seating-constraint puzzle environment (single-turn).

n people sit in seats 1..n, left to right. The model must return one seating
that satisfies every constraint. Each task is generated from a hidden random
seating, so every task has at least one solution.

    task, prompt = reset(seed)
    order = reference_solution(task)          # list of names, seat 1..n
    first_violation(task, order) is None      # True for any valid order

Self-check over many seeds:  python -m src.env --check-seeds
"""
import argparse
import itertools
import random
from collections import Counter

NAMES = "ABCDEFG"
_EXAMPLE = list("QXMZRWK")  # format example only, never a task name
TYPES = ["at", "not_at", "left_of", "next_to", "not_next_to", "end"]


def _holds(c, pos, n):
    """pos maps name -> seat (1-based)."""
    t = c["type"]
    if t == "at":
        return pos[c["x"]] == c["i"]
    if t == "not_at":
        return pos[c["x"]] != c["i"]
    if t == "left_of":
        return pos[c["x"]] < pos[c["y"]]
    if t == "next_to":
        return abs(pos[c["x"]] - pos[c["y"]]) == 1
    if t == "not_next_to":
        return abs(pos[c["x"]] - pos[c["y"]]) != 1
    if t == "end":
        return pos[c["x"]] in (1, n)
    raise ValueError(f"unknown constraint type: {t}")


def describe(c):
    t = c["type"]
    if t == "at":
        return f"{c['x']} sits in seat {c['i']}."
    if t == "not_at":
        return f"{c['x']} does not sit in seat {c['i']}."
    if t == "left_of":
        return f"{c['x']} sits somewhere to the left of {c['y']}."
    if t == "next_to":
        return f"{c['x']} sits directly next to {c['y']}."
    if t == "not_next_to":
        return f"{c['x']} does not sit directly next to {c['y']}."
    if t == "end":
        return f"{c['x']} sits at one end of the row."
    raise ValueError(f"unknown constraint type: {t}")


def first_violation(task, order):
    """Return the first constraint `order` breaks, or None if it satisfies all.

    `order` must already be a permutation of task["people"]; checking that
    (and parsing the model's text) is the verifier's job.
    """
    pos = {name: i + 1 for i, name in enumerate(order)}
    for c in task["constraints"]:
        if not _holds(c, pos, task["n"]):
            return c
    return None


def all_solutions(task):
    return [list(p) for p in itertools.permutations(task["people"])
            if first_violation(task, p) is None]


def reference_solution(task):
    """Brute force (n <= 7 -> at most 5040 orders). None only if the task is broken."""
    for p in itertools.permutations(task["people"]):
        if first_violation(task, p) is None:
            return list(p)
    return None


def _random_constraint(rng, hidden, n):
    pos = {name: i + 1 for i, name in enumerate(hidden)}
    t = rng.choice(TYPES)
    x = rng.choice(hidden)
    if t == "at":
        return {"type": t, "x": x, "i": pos[x]}
    if t == "not_at":
        i = rng.choice([s for s in range(1, n + 1) if s != pos[x]])
        return {"type": t, "x": x, "i": i}
    if t == "end":
        ends = [hidden[0], hidden[-1]]
        return {"type": t, "x": rng.choice(ends)}
    # pair constraints: pick y so the constraint is true for the hidden order
    others = [y for y in hidden if y != x]
    if t == "left_of":
        a, b = sorted([x, rng.choice(others)], key=pos.get)
        return {"type": t, "x": a, "y": b}
    if t == "next_to":
        ys = [y for y in others if abs(pos[y] - pos[x]) == 1]
    else:  # not_next_to
        ys = [y for y in others if abs(pos[y] - pos[x]) != 1]
    if not ys:
        return None
    return {"type": t, "x": x, "y": rng.choice(ys)}


def make_prompt(task):
    people = ", ".join(task["people"])
    rules = "\n".join(f"{k}. {describe(c)}" for k, c in enumerate(task["constraints"], 1))
    return (
        f"{task['n']} people ({people}) sit in one row of seats numbered 1 to {task['n']} "
        f"from left to right. Each seat holds exactly one person.\n\n"
        f"Constraints:\n{rules}\n\n"
        f"Find a seating that satisfies every constraint. You may reason first. "
        f"End with exactly one final line listing the people from seat 1 to seat {task['n']}, "
        f"separated by commas. Format example for a different puzzle with people "
        f"{', '.join(_EXAMPLE[:task['n']])}:\n"
        # names outside this task: an example with A, B, ... would bias the answer,
        # and "<seat 1>" placeholders get copied verbatim by small models
        f"Answer: {', '.join(_EXAMPLE[:task['n']])}"
    )


def reset(seed, n=5, m=5):
    """Same (seed, n, m) -> same task. Returns (task, prompt)."""
    if not 3 <= n <= len(NAMES):
        raise ValueError(f"n must be in 3..{len(NAMES)}")
    rng = random.Random(f"{seed}-{n}-{m}")  # string seed: stable across runs and machines
    people = list(NAMES[:n])
    hidden = people[:]
    rng.shuffle(hidden)

    constraints, seen = [], set()
    tries = 0
    while len(constraints) < m:
        tries += 1
        if tries > 1000:
            raise RuntimeError(f"cannot draw {m} distinct constraints for n={n}")
        c = _random_constraint(rng, hidden, n)
        key = tuple(sorted(c.items())) if c else None
        if c and key not in seen:
            seen.add(key)
            constraints.append(c)

    task = {
        "task_id": f"seat-n{n}-m{m}-s{seed}",
        "seed": seed,
        "n": n,
        "m": m,
        "people": people,
        "constraints": constraints,
        "hidden_solution": hidden,
    }
    task["num_solutions"] = len(all_solutions(task))
    return task, make_prompt(task)


def check_seeds(start, count, n, m):
    """Every seed: deterministic, has a solution, reference_solution is valid."""
    hist = Counter()
    for seed in range(start, start + count):
        task, prompt = reset(seed, n, m)
        assert (task, prompt) == reset(seed, n, m), f"seed {seed}: not deterministic"
        assert first_violation(task, task["hidden_solution"]) is None, f"seed {seed}: hidden order breaks a rule"
        ref = reference_solution(task)
        assert ref is not None, f"seed {seed}: unsolvable"
        assert first_violation(task, ref) is None, f"seed {seed}: reference_solution invalid"
        assert sorted(ref) == task["people"], f"seed {seed}: reference is not a permutation"
        hist[task["num_solutions"]] += 1
    return hist


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-seeds", action="store_true", help="validate every seed in range")
    ap.add_argument("--show", type=int, metavar="SEED", help="print the prompt for one seed")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=200)
    ap.add_argument("-n", type=int, default=5)
    ap.add_argument("-m", type=int, default=5)
    a = ap.parse_args()

    if a.show is not None:
        task, prompt = reset(a.show, a.n, a.m)
        print(prompt)
        print(f"\n[hidden] {', '.join(task['hidden_solution'])} | solutions: {task['num_solutions']}")
    if a.check_seeds:
        hist = check_seeds(a.start, a.count, a.n, a.m)
        print(f"OK: {a.count} seeds [{a.start}..{a.start + a.count - 1}], n={a.n}, m={a.m}: "
              f"all deterministic, solvable, reference_solution valid")
        print("num_solutions per task -> count:", dict(sorted(hist.items())))
    if a.show is None and not a.check_seeds:
        ap.print_help()
