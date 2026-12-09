import itertools
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import solve_case


def brute(items, cap):
    best = 0
    for r in range(len(items) + 1):
        for combo in itertools.combinations(items, r):
            if sum(w for w, v in combo) <= cap:
                best = max(best, sum(v for w, v in combo))
    return best


def test_random_against_brute_force():
    rng = random.Random(7)
    for _ in range(200):
        n = rng.randint(0, 13)
        cap = rng.choice([0, 5, 30, 10**12])
        items = [(rng.randint(1, 50), rng.randint(0, 50)) for _ in range(n)]
        usable = [(w, v) for w, v in items if w <= cap and v > 0]
        got = solve_case(usable, cap) if usable else 0
        assert got == brute(items, cap)


def test_edges():
    assert solve_case([(3, 5), (4, 6)], 7) == 11
    assert solve_case([(10, 5)], 10) == 5
    assert solve_case([(1, 1)] * 4, 2) == 2
