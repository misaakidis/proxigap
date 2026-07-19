#!/usr/bin/env python3
"""Direction (b), round 16: fix round 15's sampling bias, and put error bars on
   the one number that matters.

ROUND 15 HAD A BIAS BUG.  To estimate E[S | non-diagonal Sol pair] the average
must be UNIFORM OVER Sol PAIRS, i.e. bucket k must be weighted by its pair count
|b_k|(|b_k| - 1).  Round 15 chose a bucket UNIFORMLY and then two elements from
it, which weights every bucket equally and so over-weights SMALL buckets.  Since
bucket size correlates with the local structure of the even system, that bias
can move delta_N^cond by exactly the few percent that drove round 15's verdict.

Round 15 also returned a binary verdict on a point (+0.0708) that is only ~3
standard errors out, with no uncertainty quantification at all.  Both are fixed
here: correct pair-uniform sampling, 5x the samples, and bootstrap CIs.

Recall (round 15's reformulation, unaffected by the bug):
    S(c,c') = #{delta in {+-1}^{2 kappa} : sum_j delta_j rho_j = 0},
    rho = (r_1..r_kappa, r'_1..r'_kappa),  annealed 4^kappa/p.
    delta_N^cond   = E[S | Sol, non-diag] / E[S | free, non-diag] - 1
    delta_N^struct = E[S | free, non-diag] / E[S | uniform F_p^*] - 1

PREDICTIONS (registered before running):
M1: with pair-uniform weighting, round 15's isolated +0.0708 at (n=32,p=193,
    kappa=4) moves toward 0 and its bootstrap CI covers 0.  FALSIFIED IF it
    stays positive with a CI excluding 0 -- which would make it a real effect
    and the first concrete evidence AGAINST (b).
M2: delta_N^cond <= 0 within CI at every point with h >= 16 (the regime where
    round 15's large negative artefacts had already died out).
M3: the large negatives at (n=16, p=193) are a SMALL-DOMAIN artefact -- they
    should shrink as h grows at fixed p.  Report the h-trend explicitly.
M4: delta_N^struct stays within +-0.05 (round 15's L2, re-confirmed under
    correct weighting).
"""

import itertools
import math
import random
from collections import Counter


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def S_of_atoms(rho, p):
    reach = {0: 1}
    for r in rho:
        nxt = Counter()
        for v, c in reach.items():
            nxt[(v + r) % p] += c
            nxt[(v - r) % p] += c
        reach = nxt
    return reach.get(0, 0)


def boot_ci(vals, rng, B=600):
    n = len(vals)
    means = []
    for _ in range(B):
        s = 0.0
        for _ in range(n):
            s += vals[rng.randrange(n)]
        means.append(s / n)
    means.sort()
    return means[int(0.025 * B)], means[int(0.975 * B)]


def ratio_ci(va, vb, rng, B=600):
    """bootstrap CI for mean(va)/mean(vb) - 1"""
    na, nb = len(va), len(vb)
    out = []
    for _ in range(B):
        sa = sum(va[rng.randrange(na)] for _ in range(na)) / na
        sb = sum(vb[rng.randrange(nb)] for _ in range(nb)) / nb
        out.append(sa / sb - 1 if sb else float("nan"))
    out.sort()
    return out[int(0.025 * B)], out[int(0.975 * B)]


def main():
    print("=" * 118)
    print("ROUND 16 -- pair-uniform sampling (round 15 bug fixed) + bootstrap CIs")
    print("=" * 118)
    rng = random.Random(20260721)
    NS = 20000

    print(f"{'n':>4} {'h':>3} {'p':>5} {'k':>3} | {'dN_cond':>9} "
          f"{'95% CI':>20} | {'dN_struct':>10} {'95% CI':>20} | {'sig?':>6}")
    rows = []
    for (n, p) in ((16, 97), (16, 193), (32, 97), (32, 193), (64, 193), (64, 257)):
        h = n // 2
        mu = subgroup(n, p)
        reps = [mu[j] for j in range(h)]
        cs = [mu[(2 * j) % n] for j in range(h)]
        for kappa in (4, 5):
            ann = 4 ** kappa / p
            if ann < 0.8:
                continue
            if h ** kappa > 1.2e6:
                continue
            buckets = {}
            for idx in itertools.product(range(h), repeat=kappa):
                buckets.setdefault(sum(cs[i] for i in idx) % p, []).append(idx)
            # PAIR-UNIFORM: weight each bucket by its ordered pair count
            keys, wts = [], []
            for k, b in buckets.items():
                if len(b) >= 2:
                    keys.append(k)
                    wts.append(len(b) * (len(b) - 1))
            if not keys:
                continue
            cum, tot = [], 0
            for w in wts:
                tot += w
                cum.append(tot)

            def pick_bucket():
                x = rng.randrange(tot)
                lo, hi = 0, len(cum) - 1
                while lo < hi:
                    mid = (lo + hi) // 2
                    if x < cum[mid]:
                        hi = mid
                    else:
                        lo = mid + 1
                return buckets[keys[lo]]

            def is_diag(a, b):
                return sorted(a) == sorted(b)

            valsA = []
            while len(valsA) < NS:
                b = pick_bucket()
                c1 = b[rng.randrange(len(b))]
                c2 = b[rng.randrange(len(b))]
                if c1 == c2 or is_diag(c1, c2):
                    continue
                valsA.append(S_of_atoms([reps[i] for i in c1]
                                        + [reps[i] for i in c2], p))
            valsB = []
            while len(valsB) < NS:
                c1 = tuple(rng.randrange(h) for _ in range(kappa))
                c2 = tuple(rng.randrange(h) for _ in range(kappa))
                if is_diag(c1, c2):
                    continue
                valsB.append(S_of_atoms([reps[i] for i in c1]
                                        + [reps[i] for i in c2], p))
            valsC = [S_of_atoms([rng.randrange(1, p) for _ in range(2 * kappa)], p)
                     for _ in range(NS)]

            mA = sum(valsA) / len(valsA)
            mB = sum(valsB) / len(valsB)
            mC = sum(valsC) / len(valsC)
            dcond = mA / mB - 1
            dstruct = mB / mC - 1
            lo1, hi1 = ratio_ci(valsA, valsB, rng)
            lo2, hi2 = ratio_ci(valsB, valsC, rng)
            sig = "POS" if lo1 > 0 else ("neg" if hi1 < 0 else "0")
            rows.append((n, h, p, kappa, dcond, lo1, hi1, dstruct, lo2, hi2, sig))
            print(f"{n:>4} {h:>3} {p:>5} {kappa:>3} | {dcond:>+9.4f} "
                  f"[{lo1:>+8.4f},{hi1:>+8.4f}] | {dstruct:>+10.4f} "
                  f"[{lo2:>+8.4f},{hi2:>+8.4f}] | {sig:>6}")

    print()
    print("=" * 118)
    print("VERDICT")
    print("=" * 118)
    pos = [r for r in rows if r[10] == "POS"]
    print(f"M1/M2: points with delta_N^cond significantly POSITIVE: {len(pos)}"
          f" of {len(rows)}")
    for r in pos:
        print(f"    n={r[0]} h={r[1]} p={r[2]} kappa={r[3]}: "
              f"{r[4]:+.4f}  CI [{r[5]:+.4f},{r[6]:+.4f}]")
    if not pos:
        print("    -> no significant positive conditioning effect anywhere;")
        print("       consistent with delta_N^cond <= 0, which is what (b) needs.")
    print()
    print("M3 -- h-trend of delta_N^cond at fixed p (small-domain artefact?):")
    for p_t in sorted({r[2] for r in rows}):
        sel = sorted([r for r in rows if r[2] == p_t and r[3] == 4],
                     key=lambda r: r[1])
        if len(sel) > 1:
            print(f"    p={p_t}, kappa=4: "
                  + ", ".join(f"h={r[1]}:{r[4]:+.4f}" for r in sel))
    st = [r[7] for r in rows]
    if st:
        print()
        print(f"M4 -- delta_N^struct in [{min(st):+.4f}, {max(st):+.4f}]  "
              f"{'CONFIRMED' if max(abs(x) for x in st) <= 0.05 else 'outside +-0.05'}")


if __name__ == "__main__":
    main()
