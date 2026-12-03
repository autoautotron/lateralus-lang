"""Regression: power-of-two multiply rewrite must not emit shifts for float operands."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lateralus_lang.optimizer import apply_strength_reduction as R


def test_float_left_not_shifted():
    assert R("*", 3.5, 8) != ("<<", 3.5, 3)
    assert R("*", -1.25, 8) != ("<<", -1.25, 3)


def test_integer_left_still_shifted():
    assert R("*", 3, 8) == ("<<", 3, 3)
    assert R("*", 5, 4) == ("<<", 5, 2)


def test_non_power_of_two_unchanged():
    assert R("*", 3, 7) is None


def test_bool_multiplier_not_shifted():
    r = R("*", 3, True)
    assert r is None or r != ("<<", 3, 0)


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_") and callable(f):
            f()
    print("ALL PASS")
