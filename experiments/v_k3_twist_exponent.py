#!/usr/bin/env python3
"""(V) Step 2: the k=3 twist spectrum exponent — the checkpoint STATE.md set and never ran.

Background. P(xi) = (1/d) Sum_j T_j(xi) with
    T_j(xi) = Sum_{a in F_p^x} rho^j(a) e_p(xi_1 a + xi_2 a^2),   rho = chi^s,  d = (p-1)/s.
k <= w = 2 is pure twist-pairing combinatorics (R_1 = s, R_2 = 2s^2 - s, both exact,
verified in notes/verify_monodromy_w2_twist.py). k = 3 is the FIRST cohomological
stratum: the matching variety in (F_p^x)^6 has dimension 4, paired j-tuples carry the
main term ~(p-1)^3, and the NON-PAIRED sum-resonant tuples are pure error.

    F(j;k) = p^-2 * Sum_xi T_{j1}T_{j2}T_{j3} conj(T_{k1}T_{k2}T_{k3})

THE CHECKPOINT (STATE.md "NEXT ACTION"):

    exponent 2      Weil II square-root cancellation at dim 4 -- the script's own Q5 prediction
    exponent 5/2    what STATE.md reports as MEASURED, "between naive p^2 and Weil p^3"
    exponent 3      (V) FAILS and there is an accidental family

So this is falsifiable in the strong sense: the answer decides whether the monodromy
route to the prize is alive.

Method note. d is held FIXED along each ladder so the tuple set is identical at every
p; otherwise the max is taken over a different number of tuples and the fit is
contaminated (d=2 has 12 non-paired sum-resonant tuples, d=3 has 150).

Usage:
    python3 experiments/v_k3_twist_exponent.py --d 2 --pmax 600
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
    """T[j, xi_1, xi_2] for j = 0..d-1."""
    g = primitive_root(p)
    a = np.array([pow(g, t, p) for t in range(p - 1)], dtype=np.int64)
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(a, x) / p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, x) / p)
    # rho^j(g^t) = e(2 pi i j t / d)
    t = np.arange(p - 1)
    T = np.empty((d, p, p), dtype=complex)
    for j in range(d):
        wt = np.exp(2j * np.pi * j * t / d)
        T[j] = (wt[:, None] * E1).T @ E2      # (p,p): sum_a rho^j(a) e(xi1 a) e(xi2 a^2)
    return T


def k3_spectrum(p, d):
    """|F| per k=3 tuple, keyed by the tuple so components can be tracked across p.

    Returns (paired, sumres) as dicts tuple -> |F|. Keying matters: the CLAIM is
    about the weight of each twist-isotypic COMPONENT, and a max over a tuple set
    whose size depends on d measures a max-over-N effect on top of the weight.
    With d fixed the key set is identical at every p, so a per-component fit is
    the honest measurement.
    """
    T = twist_table(p, d)
    paired, sumres = {}, {}
    for jj in itertools.product(range(d), repeat=6):
        j, k = jj[:3], jj[3:]
        if (sum(j) - sum(k)) % d != 0:
            continue                                   # Q4 selection rule: F = 0
        F = (T[j[0]] * T[j[1]] * T[j[2]]
             * T[k[0]].conj() * T[k[1]].conj() * T[k[2]].conj()).sum() / p ** 2
        is_paired = any(all((j[i] - k[perm[i]]) % d == 0 for i in range(3))
                        for perm in itertools.permutations(range(3)))
        (paired if is_paired else sumres)[jj] = abs(F)
    return paired, sumres


def run(d, pmax):
    print("=" * 88)
    print(f"(V) Step 2 — k=3 twist spectrum, d = {d} held FIXED, s = (p-1)/{d}")
    print("=" * 88)
    print("exponent 2 = Weil II sqrt cancellation | 5/2 = STATE.md's measured claim | "
          "3 = (V) FAILS")
    print()
    ps = [p for p in range(11, pmax) if isprime(p) and (p - 1) % d == 0]
    # keep the ladder geometric so the fit is not dominated by the small end
    keep, nxt = [], 20
    for p in ps:
        if p >= nxt:
            keep.append(p)
            nxt = int(p * 1.55)
    ps = keep
    print(f"{'p':>6} {'s':>6} {'#sr':>5} {'max paired':>13} {'(p-1)^3':>12} "
          f"{'max non-paired':>15} {'/p^2':>8} {'/p^2.5':>8} {'/p^3':>8}")
    rows = []
    per_comp = {}
    for p in ps:
        pad, srd = k3_spectrum(p, d)
        if not srd:
            continue
        pa = np.array(list(pad.values()))
        sr = np.array(list(srd.values()))
        for key, v in srd.items():
            per_comp.setdefault(key, []).append((p, v))
        mx = float(sr.max())
        rows.append((p, mx, float(pa.max())))
        print(f"{p:>6} {(p-1)//d:>6} {len(sr):>5} {pa.max():>13.4g} "
              f"{float((p-1)**3):>12.4g} {mx:>15.4g} "
              f"{mx/p**2:>8.2f} {mx/p**2.5:>8.3f} {mx/p**3:>8.4f}")
        sys.stdout.flush()

    if len(rows) < 2:
        print("\nnot enough points to fit")
        return
    lp = np.array([math.log(r[0]) for r in rows])
    lm = np.array([math.log(r[1]) for r in rows])
    slope, icpt = np.polyfit(lp, lm, 1)
    print()
    print(f"  log-log fit over all {len(rows)} points:  exponent = {slope:.3f}")
    tail = slope
    if len(rows) >= 4:
        tail, _ = np.polyfit(lp[-3:], lm[-3:], 1)
        print(f"  fit over the largest 3 points:          exponent = {tail:.3f}")
    print("  pairwise local exponents: " + ", ".join(
        f"{(lm[i+1]-lm[i])/(lp[i+1]-lp[i]):.2f}" for i in range(len(rows) - 1)))
    print()
    verdict = ("consistent with p^2 (Weil II sqrt cancellation)" if tail < 2.25 else
               "consistent with p^{5/2}" if tail < 2.75 else
               "*** at or above p^3 -- (V) FAILS, accidental family ***")
    print(f"  VERDICT (largest-3 fit {tail:.3f}): {verdict}")
    print()
    print("  paired main term, for scale: max_paired / (p-1)^3 = " + ", ".join(
        f"{r[2]/(r[0]-1)**3:.2f}" for r in rows))

    # PER-COMPONENT exponents -- the honest measurement of the claim
    exps = []
    for key, pts in per_comp.items():
        if len(pts) < 4:
            continue
        lx = np.array([math.log(a) for a, _ in pts])
        ly = np.array([math.log(max(b, 1e-12)) for _, b in pts])
        e, _ = np.polyfit(lx[-4:], ly[-4:], 1)     # largest 4 points
        exps.append(e)
    if exps:
        exps = np.array(sorted(exps))
        print()
        print(f"  PER-COMPONENT exponents over {len(exps)} non-paired tuples "
              f"(largest-4 fit each):")
        print(f"     min {exps.min():.3f}   median {np.median(exps):.3f}   "
              f"mean {exps.mean():.3f}   MAX {exps.max():.3f}")
        print(f"     quantiles 10/50/90: {np.quantile(exps,0.1):.3f} / "
              f"{np.quantile(exps,0.5):.3f} / {np.quantile(exps,0.9):.3f}")
        top = exps.max()
        v = ("every component at or below p^2 (Weil II)" if top < 2.25 else
             "worst component near p^{5/2}" if top < 2.75 else
             "*** a component at p^3 -- (V) FAILS ***")
        print(f"     VERDICT per component (max {top:.3f}): {v}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, default=2)
    ap.add_argument("--pmax", type=int, default=600)
    args = ap.parse_args()
    run(args.d, args.pmax)


if __name__ == "__main__":
    main()
