"""BCHKS admissibility birthday test for candidate STARK fields.

Tests Conjecture 1.12 of BCIKS20: for a subgroup mu_s of F_p^* and subset
size t, the sumset mu_s^{(+t)} has |supp| >= p/10.

For each candidate field, runs the birthday collision test at (s,t) in
{(64,32), (128,64), (256,128)} with N=2M samples, producing a 95% lower
confidence bound on the support fraction.
"""
from __future__ import annotations

import math
import time

import numpy as np
from scipy.stats import chi2

# Candidate fields: (name, p, primitive_root)
CANDIDATES = [
    ("3*2^30+1", 3 * 2**30 + 1, 5),
    ("3*2^36+1", 3 * 2**36 + 1, 22),
    ("3*2^41+1", 3 * 2**41 + 1, 5),
]

# BabyBear control
BABYBEAR = ("BabyBear", 2**31 - 2**27 + 1, 31)

# Subgroup sizes to test: (s, t) where t = s/2
TEST_PAIRS = [(64, 32), (128, 64), (256, 128)]

# Number of Monte Carlo samples
N_SAMPLES = 2_000_000


def build_subgroup(p: int, g: int, s: int) -> np.ndarray:
    """Build the full subgroup mu_s = <g^{(p-1)/s}> as a numpy array."""
    h = pow(g, (p - 1) // s, p)
    elems = np.empty(s, dtype=object)
    elems[0] = 1
    for i in range(1, s):
        elems[i] = (elems[i - 1] * h) % p
    return elems


def birthday_collisions(sums: np.ndarray) -> tuple[int, int]:
    """Count collision pairs among array of sums mod p.

    Returns (collision_pairs, n_distinct).
    """
    ordered = np.sort(sums)
    coll = 0
    distinct = 0
    i = 0
    n = len(ordered)
    while i < n:
        j = i + 1
        while j < n and ordered[j] == ordered[i]:
            j += 1
        c = j - i
        distinct += 1
        coll += c * (c - 1) // 2
        i = j
    return coll, distinct


def support_ci(collisions: int, N: int, p: int, alpha: float = 0.05):
    """From collision count C, return (theta_hat, S_lo, S_lo/p, ratio_to_uniform)."""
    pairs = N * (N - 1) / 2
    theta_hat = collisions / pairs if pairs > 0 else 0
    lam_hi = 0.5 * float(chi2.ppf(1 - alpha, 2 * (collisions + 1)))
    theta_hi = lam_hi / pairs
    S_lo = 1.0 / theta_hi if theta_hi > 0 else float("inf")
    E_uniform = N * (N - 1) / 2 / p
    ratio = collisions / E_uniform if E_uniform > 0 else float("nan")
    return theta_hat, S_lo, S_lo / p, ratio


def birthday_test(elems: np.ndarray, t: int, N: int, p: int, seed: int = 42):
    """Run birthday collision test on subgroup elems (size s), subset size t.

    Draws N random t-subsets, computes sums mod p, counts collisions.
    """
    rng = np.random.default_rng(seed)
    s = len(elems)
    sums = np.empty(N, dtype=object)
    BATCH = 4096
    for off in range(0, N, BATCH):
        b = min(BATCH, N - off)
        # sample b random t-subsets by index
        idx = rng.integers(0, s, size=(b, t))
        # gather elements
        batch = elems[idx]
        # row sums mod p (vectorized over object dtype)
        row = batch[:, 0].copy()
        for j in range(1, t):
            row = (row + batch[:, j]) % p
        sums[off : off + b] = row
    return birthday_collisions(sums)


def run_field(name: str, p: int, g: int, pairs: list[tuple[int, int]], N: int):
    """Run birthday test for one field at given (s,t) pairs."""
    print(f"--- {name}  p = {p}  (2^{math.log2(p):.2f})  g = {g} ---")
    print(
        f"{'mu_s':>8} {'t':>4} {'coll':>10} {'E_uni':>10} "
        f"{'ratio':>7} {'S_lo/p':>10} {'verdict':>8}  {'time':>6}"
    )

    results = []
    for s, t in pairs:
        t0 = time.time()
        elems = build_subgroup(p, g, s)
        coll, dist = birthday_test(elems, t, N, p)
        theta_hat, S_lo, frac, ratio = support_ci(coll, N, p)
        dt = time.time() - t0
        verdict = "PASS" if frac >= 0.1 else "FAIL"
        print(
            f"mu_{s:<5} {t:>4} {coll:>10} {N*(N-1)//2//p:>10} "
            f"{ratio:>7.4f} {frac:>10.6f} {verdict:>8}  {dt:>5.1f}s"
        )
        results.append((s, t, coll, ratio, frac, verdict))

    print()
    return results


def main():
    N = N_SAMPLES
    print("=== BCHKS Admissibility: Candidate Fields ===")
    print(f"N = {N:,} samples per (s,t) pair")
    print("Threshold: S_lo/p >= 0.1\n")

    all_results = []

    for name, p, g in CANDIDATES:
        res = run_field(name, p, g, TEST_PAIRS, N)
        all_results.append((name, res))

    res = run_field(*BABYBEAR, TEST_PAIRS, N)
    all_results.append((BABYBEAR[0], res))

    # summary
    print("=== Summary ===")
    print(f"{'Field':<16} {'mu_s':>6} {'t':>4} {'S_lo/p':>10} {'verdict':>8}")
    print("-" * 50)
    for name, results in all_results:
        for s, t, coll, ratio, frac, verdict in results:
            print(f"{name:<16} {s:>6} {t:>4} {frac:>10.6f} {verdict:>8}")


if __name__ == "__main__":
    main()
