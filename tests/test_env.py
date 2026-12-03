from src.env import check_seeds, first_violation, reset


def test_seeds_solvable_and_deterministic():
    for n, m in [(4, 3), (5, 5), (6, 7), (7, 8)]:
        check_seeds(0, 50, n, m)


def test_different_seeds_differ():
    assert reset(1)[1] != reset(2)[1]


def test_first_violation_catches_wrong_order():
    task = {"n": 3, "people": ["A", "B", "C"],
            "constraints": [{"type": "left_of", "x": "A", "y": "C"},
                            {"type": "next_to", "x": "A", "y": "B"}]}
    assert first_violation(task, ["A", "B", "C"]) is None
    assert first_violation(task, ["C", "B", "A"])["type"] == "left_of"
    assert first_violation(task, ["A", "C", "B"])["type"] == "next_to"
