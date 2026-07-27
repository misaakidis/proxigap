#!/usr/bin/env python3
"""(V) checkpoint at general k: the twist spectrum exponent, k = 3 and k = 4.

    F(J;K) = p^-2 * Sum_xi  Prod_{j in J} T_j(xi) * conj( Prod_{j in K} T_j(xi) )

Expanding T_j(xi) = Sum_a rho^j(a) e_p(xi_1 a + xi_2 a^2) and summing over xi in F_p^2
gives the MATCHING VARIETY: 2k variables (a_1..a_k, b_1..b_k) subject to two equations
Sum a = Sum b and Sum a^2 = Sum b^2, so

    dim = 2k - 2 ,   paired main term ~ p^{2k-2} ,   sqrt cancellation ~ p^{k-1}.

    k = 3:  dim 4,  main p^4,  sqrt-cancellation target p^2   [RUN: holds off 3|s]
    k = 4:  dim 6,  main p^6,  sqrt-cancellation target p^3   [this run]

A non-paired component at the MAIN-TERM exponent 2k-2 is the "accidental family" the
campaign's checkpoint was designed to detect.

KEY SPEEDUP over the k=3 script: the product depends only on the MULTISET of twists, so
the whole spectrum is a Gram matrix over C(d+k-1, k) product-arrays, not a loop over d^{2k}
ordered tuples. (It also explains why the ordered-tuple run showed several "components"
with byte-identical trajectories -- they were one multiset pair counted with multiplicity.
Report multiset pairs, not ordered tuples.)

Usage:
    python3 experiments/v_k_twist_exponent.py --k 4 --d 2 --pmax 600
    python3 experiments/v_k_twist_exponent.py --k 4 --d 3 --split
"""

import argparse
import itertools
import math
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
    T = np.empty((d, p, p), dtype=complex)
    for j in range(d):
        wt = np.exp(2j * np.pi * j * t / d)
        T[j] = (wt[:, None] * E1).T @ E2
    return T


def spectrum(p, d, k):
    """{(J,K): |F|} over multisets J,K of size k, restricted to Sum J = Sum K mod d."""
    T = twist_table(p, d)
    mss = list(itertools.combinations_with_replacement(range(d), k))
    prod = {}
    for J in mss:
        acc = np.ones((p, p), dtype=complex)
        for j in J:
            acc = acc * T[j]
        prod[J] = acc.ravel()
    paired, sumres = {}, {}
    for J in mss:
        for K in mss:
            if (sum(J) - sum(K)) % d != 0:
                continue
            F = abs(np.vdot(prod[K], prod[J])) / p ** 2     # vdot conjugates the first arg
            (paired if J == K else sumres)[(J, K)] = F
    return paired, sumres


def fit(ps, vals):
    lp = np.log(np.array(ps, dtype=float))
    lv = np.log(np.maximum(np.array(vals), 1e-300))
    return float(np.polyfit(lp, lv, 1)[0])


def ladder(d, k, ps, label):
    print(f"--- {label}: d={d}, k={k}, {len(ps)} primes ---")
    tgt = k - 1                       # sqrt cancellation
    main = 2 * k - 2                  # paired main term
    print(f"{'p':>6} {'s':>6} {'#pairs':>7} {'max paired':>12} {'/p^' + str(main):>10} "
          f"{'max non-paired':>15} {'/p^' + str(tgt):>10} {'/p^' + str(main):>10}")
    rows, comp = [], {}
    for p in ps:
        pa, sr = spectrum(p, d, k)
        if not sr:
            continue
        mp, ms = max(pa.values()), max(sr.values())
        for key, v in sr.items():
            comp.setdefault(key, []).append(v)
        rows.append((p, ms, mp))
        print(f"{p:>6} {(p-1)//d:>6} {len(sr):>7} {mp:>12.4g} {mp/p**main:>10.4f} "
              f"{ms:>15.4g} {ms/p**tgt:>10.3f} {ms/p**main:>10.3g}")
        sys.stdout.flush()
    if len(rows) < 3:
        print("  not enough points\n")
        return None
    P = [r[0] for r in rows]
    e_sr = fit(P, [r[1] for r in rows])
    e_pa = fit(P, [r[2] for r in rows])
    print(f"\n  max-over-components exponent:  non-paired {e_sr:.3f}   "
          f"(sqrt-cancellation target {tgt})")
    print(f"  paired main term exponent:     {e_pa:.3f}   (expected {main})")
    ce = sorted(fit(P, v) for v in comp.values() if max(v) > 0)
    if ce:
        print(f"  per-multiset-pair exponents over {len(ce)} pairs: "
              f"min {ce[0]:.3f}  median {np.median(ce):.3f}  MAX {ce[-1]:.3f}")
    v = ("SQRT CANCELLATION -- checkpoint passes" if e_sr < tgt + 0.35 else
         "*** at the main-term exponent -- accidental family ***" if e_sr > main - 0.5
         else "intermediate -- inconclusive, needs more p")
    print(f"  VERDICT: {v}\n")
    return e_sr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--d", type=int, default=2)
    ap.add_argument("--pmax", type=int, default=600)
    ap.add_argument("--split", action="store_true",
                    help="for d=3, split the ladder on 3|s (i.e. 9 | p-1)")
    args = ap.parse_args()
    k, d = args.k, args.d
    print("=" * 92)
    print(f"(V) checkpoint, k = {k}, d = {d}   "
          f"[dim {2*k-2}, main p^{2*k-2}, sqrt cancellation p^{k-1}]")
    print("=" * 92)
    if args.split and d == 3:
        on = [p for p in range(50, args.pmax) if isprime(p) and (p - 1) % 9 == 0][:9]
        off = [p for p in range(50, args.pmax)
               if isprime(p) and (p - 1) % 3 == 0 and (p - 1) % 9 != 0][:9]
        ladder(d, k, off, "3 does NOT divide s  (contains every n = 2^v)")
        ladder(d, k, on, "3 | s  (the k=3 accidental family lives here)")
    else:
        ps, nxt = [], 20
        for p in range(11, args.pmax):
            if isprime(p) and (p - 1) % d == 0 and p >= nxt:
                ps.append(p)
                nxt = int(p * 1.5)
        ladder(d, k, ps, f"d = {d}")


if __name__ == "__main__":
    main()
