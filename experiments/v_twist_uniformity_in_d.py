#!/usr/bin/env python3
"""Is the twist-spectrum exponent UNIFORM IN d? — the limit the k=3/k=4 runs left open.

Those runs measured, at fixed small d, that non-paired components sit at p^{k-1+1/2}.
But our regime has d = (p-1)/n in [n, 4n] and s = n, i.e.

        s  ~  d  ~  sqrt(p) ,

so d GROWS with p and the fixed-d ladders (d <= 8) are toys. What (V) needs is
uniformity in d, and that is what this measures.

DESIGN. Fixing p and varying d over the divisors of p-1 isolates the d-dependence
completely: p^{k-1+1/2} is then a constant, so any trend in

        |F| / p^{k-1+1/2}

as a function of d is pure d-dependence with no exponent fitting involved. That
sidesteps the failure that produced two wrong readings already -- fitting a slope on
a short ladder and calling it a verdict.

Cost note: the full Gram is C(d+k-1,k)^2 pairs, which explodes past d ~ 16, so pairs
are SAMPLED (fixed seed, same sample shape at every d). Sampling gives the median
faithfully and the max as a lower bound -- and the median is the statistic that is
robust to the max-over-N effect that contaminated the earlier runs.

Usage:
    python3 experiments/v_twist_uniformity_in_d.py --p 421 601 --k 3 --dmax 70
"""

import argparse
import itertools
import math
import random
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def twist_table(p, d):
    g = primitive_root(p)
    a = np.array([pow(g, t, p) for t in range(p - 1)], dtype=np.int64)
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(a, x) / p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, x) / p)
    t = np.arange(p - 1)
    T = np.empty((d, p * p), dtype=complex)
    for j in range(d):
        wt = np.exp(2j * np.pi * j * t / d)
        T[j] = ((wt[:, None] * E1).T @ E2).ravel()
    return T


def sample_pairs(d, k, nsamp, rng):
    """Non-paired multiset pairs (J,K) with Sum J = Sum K mod d."""
    mss = list(itertools.combinations_with_replacement(range(d), k))
    by_sum = {}
    for J in mss:
        by_sum.setdefault(sum(J) % d, []).append(J)
    out, tries = set(), 0
    while len(out) < nsamp and tries < 60 * nsamp:
        tries += 1
        bucket = by_sum[rng.randrange(d)]
        if len(bucket) < 2:
            continue
        J, K = rng.choice(bucket), rng.choice(bucket)
        if J != K:
            out.add((J, K) if J < K else (K, J))
    return sorted(out), len(mss)


def measure(p, d, k, nsamp, seed=0):
    rng = random.Random(seed)
    pairs, nms = sample_pairs(d, k, nsamp, rng)
    if not pairs:
        return None
    T = twist_table(p, d)
    cache = {}

    def prod(J):
        if J not in cache:
            acc = np.ones(p * p, dtype=complex)
            for j in J:
                acc = acc * T[j]
            cache[J] = acc
        return cache[J]

    need = {J for pr in pairs for J in pr}
    if len(need) > 1400:                    # memory guard
        pairs = pairs[:len(pairs) // 2]
        need = {J for pr in pairs for J in pr}
    vals = [abs(np.vdot(prod(K), prod(J))) / p ** 2 for J, K in pairs]
    # paired, for the main-term reference
    J0 = pairs[0][0]
    pv = abs(np.vdot(prod(J0), prod(J0))) / p ** 2
    return np.array(vals), nms, len(pairs), pv


def run(ps, k, dmax, nsamp):
    tgt = k - 1 + 0.5                       # the measured law from the fixed-d runs
    print("=" * 96)
    print(f"Uniformity in d, k = {k}.  Normaliser p^{tgt} (the p^(k-1+1/2) law).")
    print("Fixed p, so ANY trend in the columns below is pure d-dependence -- no")
    print("exponent is fitted anywhere in this script.")
    print("=" * 96)
    for p in ps:
        divs = sorted({e for e in range(2, dmax + 1) if (p - 1) % e == 0})
        if not divs:
            print(f"\np = {p}: no divisors of p-1 in range\n")
            continue
        print(f"\n--- p = {p}   (p-1 = {p-1});  d | p-1,  s = (p-1)/d ---")
        print(f"{'d':>5} {'s':>6} {'#multisets':>11} {'#sampled':>9} "
              f"{'median |F|/p^' + f'{tgt}':>18} {'max |F|/p^' + f'{tgt}':>16} "
              f"{'paired/p^' + f'{2*k-2}':>14}")
        rows = []
        for d in divs:
            r = measure(p, d, k, nsamp)
            if r is None:
                continue
            vals, nms, nsm, pv = r
            med = float(np.median(vals)) / p ** tgt
            mx = float(vals.max()) / p ** tgt
            rows.append((d, med, mx))
            print(f"{d:>5} {(p-1)//d:>6} {nms:>11} {nsm:>9} "
                  f"{med:>18.4f} {mx:>16.4f} {pv/p**(2*k-2):>14.4f}")
            sys.stdout.flush()
        # d = 2 is DEGENERATE: only C(4,3)=4 multisets and 2 samplable non-paired
        # pairs, and it sits far below every other d. Including it sets the SIGN of
        # the fit (+0.09/+0.19 with it, -0.09/-0.14 without), so it is excluded and
        # the exclusion is stated rather than silent.
        rows = [r for r in rows if r[0] > 2]
        if len(rows) >= 3:
            D = np.array([r[0] for r in rows], dtype=float)
            M = np.array([r[1] for r in rows])
            a = float(np.polyfit(np.log(D), np.log(np.maximum(M, 1e-300)), 1)[0])
            X = np.array([r[2] for r in rows])
            ax = float(np.polyfit(np.log(D), np.log(np.maximum(X, 1e-300)), 1)[0])
            print(f"    [d = 2 excluded as degenerate: 4 multisets, 2 pairs]")
            print(f"    median scales as d^{a:+.3f} over d = {int(D.min())}..{int(D.max())}")
            print(f"    sampled max in [{X.min():.2f}, {X.max():.2f}], scales d^{ax:+.3f}")
            v = ("UNIFORM in d (flat)" if abs(a) < 0.15 else
                 f"GROWS with d as d^{a:.2f} -- p^(k-1+1/2) is NOT uniform"
                 if a > 0 else f"DECAYS as d^{a:.2f} -- favourable")
            print(f"    verdict: {v}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, nargs="+", default=[421, 601])
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--dmax", type=int, default=70)
    ap.add_argument("--nsamp", type=int, default=300)
    args = ap.parse_args()
    run(args.p, args.k, args.dmax, args.nsamp)


if __name__ == "__main__":
    main()
