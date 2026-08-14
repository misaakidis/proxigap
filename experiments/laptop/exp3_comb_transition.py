#!/usr/bin/env python3
r"""EXP3 -- THE COMB TRANSITION.  Decides proof-shape S1 (two-population
exactness: W = comb + gas).

QUESTION.  In the reduced model, W(M,D,p) counts sign patterns eta in {+-1}^M
with sum_c eta_c x_c^(2j+1) = 0 (j < D) on mu_M in F_p.  The projective round
proved the characteristic-0 solutions are EXACTLY the comb (2^(M/2),
independent of D); the annealed gas is 2^M / p^D; they cross at b = M/(2D)
(b = log2 p), which reproduced the banked entropy radius to 2e-7 at rho = 1/2.
The candidate elementary law of the whole divisibility half is

    (S1)   W  =  comb + gas + lower order
              =  2^(M/2) + 2^M/p^D  x (1 + o(1)),   uniformly in (M, D, b).

If S1 holds, the two-sided answer in this model is delta_comb = the crossover,
proved by exhibiting the comb (lower bound) and bounding the accidents (upper
bound) -- the most elementary candidate proof shape on the table.

MEASUREMENT.  Exact W by meet-in-the-middle + sort-join, over a grid of (M, D)
and primes p = 1 mod M with b sweeping through the crossover M/(2D).
Report  ratio := W / (comb + gas - comb*gas/2^M)  and  excess := (W-comb-gas)/gas.

FORK (pre-registered):
  - ratio -> 1 as M grows, uniformly through the crossover  =>  S1 supported;
    the accident mass is lower-order and delta_comb is the model's answer.
  - a THIRD population appears near the crossover (ratio bounded away from 1,
    or excess growing with M)  =>  S1 fails exactly where the prize lives, and
    the transition zone must be priced separately.

GRID: (M,D) in (16,1),(16,2),(24,1),(24,2),(32,1),(32,2);
      --big adds (40,1),(40,2),(48,1),(56,1)  [56 needs ~4 GB RAM].
SANITY ANCHORS (checked automatically): W(97,32,1) = 44,278,048 and
W(97,32,2) = 615,200 (banked in DIVISIBILITY_HALF).

RUN:   python3 exp3_comb_transition.py            (~10-20 min)
       python3 exp3_comb_transition.py --big      (~1-2 h, needs RAM)
       python3 exp3_comb_transition.py --smoke    (~2 min)
REPORT BACK: lines starting with "REPORT|".
"""
import argparse
import math
import sys
import time

import numpy as np


def mr_prime(nv):
    if nv < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if nv % p == 0:
            return nv == p
    d, r = nv - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, nv)
        if x in (1, nv - 1):
            continue
        for _ in range(r - 1):
            x = x * x % nv
            if x == nv - 1:
                break
        else:
            return False
    return True


def prime_1mod(M, b):
    p = (max(2 ** b, 2 * M) // M) * M + 1
    while not mr_prime(p):
        p += M
    return p


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def W_exact(p, M, D):
    """#\{eta in \{+-1\}^M : sum eta_c x_c^(2j+1) = 0 mod p, j < D\}, exactly."""
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = [pow(w, c, p) for c in range(M)]
    Z = np.array([[pow(xx, 2 * j + 1, p) for j in range(D)] for xx in x],
                 dtype=np.int64)                        # (M, D)

    def half(rows):
        S = np.zeros((1, D), dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    def key(S):
        k = S[:, 0].copy()
        for j in range(1, D):
            k = k * p + S[:, j]
        return k

    lo = np.sort(key(half(Z[:M // 2])))
    hi = key((p - half(Z[M // 2:])) % p)
    left = np.searchsorted(lo, hi, side="left")
    right = np.searchsorted(lo, hi, side="right")
    return int((right - left).sum())


def run_pair(M, D, smoke=False):
    bstar = M / (2 * D)
    fracs = (0.7, 1.0, 1.3) if smoke else (0.5, 0.7, 0.85, 1.0, 1.15, 1.35,
                                           1.6, 2.0)
    bs = sorted({max(int(round(bstar * f)), int(math.log2(M)) + 2)
                 for f in fracs})
    cap = 20 if D >= 3 else (30 if D == 2 else 30)
    bs = [b for b in bs if b <= cap]
    comb = 2 ** (M // 2)
    print(f"\n--- (M={M}, D={D}), comb = 2^{M // 2}, crossover"
          f" b* = {bstar:.1f} ---")
    print(f"    {'b':>4} {'p':>12} {'W':>16} {'gas_nc':>14} {'supp':>8}"
          f" {'ratio':>8}")
    rows = []
    for b in bs:
        p = prime_1mod(M, b)
        t0 = time.time()
        Wv = W_exact(p, M, D)
        gas_nc = (2.0 ** M - comb) / p ** D     # annealed NON-comb solutions
        supp = (Wv - comb) / gas_nc             # accident-suppression factor
        ratio = Wv / (comb + gas_nc)
        rows.append((b, supp, ratio))
        print(f"    {b:>4} {p:>12,} {Wv:>16,} {gas_nc:>14,.1f} {supp:>8.4f}"
              f" {ratio:>8.4f}   [{time.time() - t0:.1f}s]")
        print(f"REPORT|exp3|M={M}|D={D}|b={b}|p={p}|W={Wv}|comb={comb}"
              f"|gasnc={gas_nc:.4g}|supp={supp:.5f}|ratio={ratio:.5f}")
    # supp is the decisive statistic: annealed says supp = 1; comb-rigidity
    # (Theorem B's S-B shape) says supp -> 0 above b*; a third population
    # would be supp >> 1 anywhere.
    worst_hi = max((s for b, s, _ in rows if b > bstar), default=0.0)
    worst_all = max(s for _, s, _ in rows)
    print(f"REPORT|exp3|M={M}|D={D}|max supp above b* = {worst_hi:.4f},"
          f" max supp overall = {worst_all:.4f}")
    return worst_all


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--big", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    print("EXP3 COMB TRANSITION -- testing  W = comb + gas  through the"
          " crossover b* = M/2D.")
    # sanity anchors from DIVISIBILITY_HALF
    a1 = W_exact(97, 32, 1)
    a2 = W_exact(97, 32, 2)
    ok = (a1 == 44278048) and (a2 == 615200)
    print(f"  anchors: W(97,32,1) = {a1:,} (want 44,278,048),"
          f" W(97,32,2) = {a2:,} (want 615,200)  ->"
          f" {'OK' if ok else 'MISMATCH -- STOP, report this'}")
    print(f"REPORT|exp3|anchors_ok={ok}")
    if args.smoke:
        grid = [(16, 1), (16, 2)]
    else:
        grid = [(16, 1), (16, 2), (24, 1), (24, 2), (32, 1), (32, 2)]
        if args.big:
            grid += [(40, 1), (40, 2), (48, 1), (56, 1)]
    worsts = {}
    for M, D in grid:
        worsts[(M, D)] = run_pair(M, D, smoke=args.smoke)
    print("\nREPORT|exp3|SUMMARY|" + "|".join(
        f"M{M}D{D}:worst={w:.4f}" for (M, D), w in worsts.items()))
    print("REPORT|exp3|FORK: worst|ratio-1| shrinking with M => S1 (W = comb"
          " + gas) is the model's law and delta_comb is the answer shape;"
          " growing near b* => a third population owns the prize zone.")


if __name__ == "__main__":
    sys.exit(main())
