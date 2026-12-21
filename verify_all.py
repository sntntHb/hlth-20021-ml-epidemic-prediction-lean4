#!/usr/bin/env python3
"""Independent verification suite for HLTH-20021: Machine Learning for Epidemic Outbreak Prediction."""

from fractions import Fraction
import random
import sys


def test_theorem_1():
    rng = random.Random(2002101)
    for _ in range(5000):
        p = Fraction(rng.randint(1, 99), 100)
        q = Fraction(rng.randint(1, 99), 100)
        brier = p * (1 - q) ** 2 + (1 - p) * q ** 2
        assert brier == p * (1 - p) + (q - p) ** 2 >= p * (1 - p)
        # Two-stratum Murphy decomposition
        w = Fraction(rng.randint(1, 99), 100)
        p1, q1 = Fraction(rng.randint(1, 99), 100), Fraction(rng.randint(1, 99), 100)
        p2, q2 = Fraction(rng.randint(1, 99), 100), Fraction(rng.randint(1, 99), 100)
        pbar = w * p1 + (1 - w) * p2
        bs_total = w * (p1 * (1 - q1) ** 2 + (1 - p1) * q1 ** 2) + (1 - w) * (p2 * (1 - q2) ** 2 + (1 - p2) * q2 ** 2)
        unc = pbar * (1 - pbar)
        rel = w * (q1 - p1) ** 2 + (1 - w) * (q2 - p2) ** 2
        res = w * (p1 - pbar) ** 2 + (1 - w) * (p2 - pbar) ** 2
        assert bs_total == unc - res + rel
    print("[PASS] Theorem 1 (5,000 random trials: exact Brier propriety & 2-stratum Murphy decomposition)")


def test_theorem_2():
    rng = random.Random(2002102)
    for _ in range(5000):
        g1 = Fraction(rng.randint(10, 30), 10)
        g2 = g1 + Fraction(rng.randint(1, 30), 10)
        y = Fraction(rng.randint(1, 1000))
        drift2 = (g2 * g2 - g1 * g1) * y
        assert drift2 == (g2 - g1) * (g2 + g1) * y > 2 * g1 * (g2 - g1) * y
        # Interpolation leakage optimism bias for 0 < d2 < 3*d1
        d1 = Fraction(rng.randint(10, 100))
        d2 = Fraction(rng.randint(1, int(3 * d1) - 1))
        y0 = Fraction(100)
        y1 = y0 + d1
        y2 = y1 + d2
        e_causal = (y1 - y0) ** 2
        e_interp = (y1 - (y0 + y2) / 2) ** 2
        assert e_causal - e_interp == (3 * d1 - d2) * (d1 + d2) / 4 > 0
    print("[PASS] Theorem 2 (5,000 random trials: super-linear regime-shift drift & temporal-leakage bias)")


def test_theorem_3():
    rng = random.Random(2002103)
    for _ in range(5000):
        v1 = Fraction(rng.randint(1, 100), 10)
        v2 = Fraction(rng.randint(1, 100), 10)
        w = Fraction(rng.randint(-50, 150), 100)
        v_ens = w * w * v1 + (1 - w) ** 2 * v2
        v_opt = (v1 * v2) / (v1 + v2)
        assert v_ens - v_opt == (v1 + v2) * (w - v2 / (v1 + v2)) ** 2 >= 0
        assert v_opt < v1 and v_opt < v2
    print("[PASS] Theorem 3 (5,000 random trials: inverse-variance hybrid ensemble SOS dominance)")


def test_theorem_4():
    rng = random.Random(2002104)
    for _ in range(5000):
        pi = Fraction(rng.randint(1, 20), 1000)
        se = Fraction(rng.randint(50, 100), 100)
        fpr = Fraction(rng.randint(1, 50), 100)
        ppv = (pi * se) / (pi * se + (1 - pi) * fpr)
        assert (ppv < Fraction(1, 2)) == ((1 - pi) * fpr > pi * se)
        c_fp = Fraction(rng.randint(1, 100))
        c_fn = Fraction(rng.randint(1, 1000))
        q = Fraction(rng.randint(1, 99), 100)
        loss_alarm = (1 - q) * c_fp
        loss_no_alarm = q * c_fn
        assert (loss_alarm < loss_no_alarm) == (q > c_fp / (c_fp + c_fn))
    print("[PASS] Theorem 4 (5,000 random trials: early-warning PPV < 1/2 ceiling & cost-optimal alarm threshold)")


if __name__ == "__main__":
    test_theorem_1()
    test_theorem_2()
    test_theorem_3()
    test_theorem_4()
    print("\nALL FOUR HLTH-20021 THEOREMS VERIFIED SUCCESSFULLY (EXIT 0).")
    sys.exit(0)
