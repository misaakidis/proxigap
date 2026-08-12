#!/usr/bin/env python3
r"""THE SUB-CAPACITY ENVELOPE -- and an audit of my own "LP could bite" claim.

Three questions, in order of how much they could embarrass the previous round.

Q1. THE GENERALISED IDENTITY.  For |T| = m >= r the matrix H_T has full ROW rank r, so
    H_T x = s is always consistent with exactly q^{m-r} solutions.  Hence for EVERY coset
    and EVERY m in [r, n]:
        B_m := sum_j A(j) C(n-j, m-j)  =  C(n,m) q^{m-r}.
    A whole FAMILY of exact identities, not just the one at m = r.  Verify it.

Q2. IS THE FAMILY USEFUL?  The previous round wrote that "identity AND packing" is a
    linear program that "could bite between Johnson and capacity".  AUDIT THAT.  For the
    objective Lambda(t) = sum_{j<=t} A(j) with t <= r, the variables A(j) with j > r occur
    ONLY in the constraints m > r, so those constraints can always be satisfied by moving
    high-weight mass and impose NOTHING on the low-weight mass.  Prediction: the LP value
    with the whole family equals the LP value with m = r alone, i.e. C(n,t)/C(r,t).
    Test it numerically as well as by the argument.

Q3. DOES THE IDENTITY BEAT THE ALREADY-BANKED PACKING BOUND BELOW CAPACITY?
    ORCH_the_distance_theorem.md (Theorem 39) already banks that the list is a
    constant-weight code of distance 2(t-k+1) and that its packing bound is banked
    DEAD-END #2 at 2^1013869 at the flagship.  So the honest comparison is
        identity   C(n,t)/C(r,t)
        packing    C(n,lam+1)/C(t,lam+1),  lam = 2t-r-1
        nested Johnson  A(n, 2(r+1-t), t) with floors at every level
    against the exhaustive truth, and at the flagship radius.  If packing wins, the
    previous round's "first field-free tool that could bite" was wrong and must be
    corrected.
"""
import numpy as np
from itertools import combinations
from math import comb, log2
from fractions import Fraction


def syn_weight_hist(q, n, k, g, tmax):
    r = n - k
    js = np.arange(k, n, dtype=np.int64)
    xinv = [pow(pow(g, i, q), q - 2, q) for i in range(n)]
    W = np.array([[pow(xinv[i], int(j), q) for j in js] for i in range(n)],
                 dtype=np.int64)
    base = q ** np.arange(r, dtype=np.int64)
    hist = np.zeros((q ** r, tmax + 1), dtype=np.int64)
    hist[0, 0] = 1
    for wt in range(1, tmax + 1):
        for supp in combinations(range(n), wt):
            grids = np.meshgrid(*[np.arange(1, q)] * wt, indexing="ij")
            vals = np.stack([gg.ravel() for gg in grids], axis=1)
            syn = np.zeros((vals.shape[0], r), dtype=np.int64)
            for a, i in enumerate(supp):
                syn = (syn + vals[:, a:a + 1] * W[i][None, :]) % q
            np.add.at(hist[:, wt], (syn * base[None, :]).sum(axis=1), 1)
    return hist


def nested_johnson(n, d, w):
    """Classical constant-weight Johnson bound A(n,d,w), floors at every level."""
    if w <= 0:
        return 1
    if d > 2 * w:
        return 1
    if d == 2 * w:
        return n // w
    return (n * nested_johnson(n - 1, d, w - 1)) // w


def packing(n, t, r):
    lam = 2 * t - (r + 1)
    if lam < 0:
        return 1
    return comb(n, lam + 1) // comb(t, lam + 1)


def identity_bd(n, t, r):
    return Fraction(comb(n, t), comb(r, t))


def q1_q2(q, n, k, g, label):
    r = n - k
    hist = syn_weight_hist(q, n, k, g, r)          # weights 0..r only
    print(f"\n=== {label}: RS[F_{q}, mu_{n}, {k}]  r={r}")

    # -- Q1: the family, for m = r..n.  A(j) for j > r is not enumerated, so verify the
    #    family only where it is decidable from weights <= r: m = r.  For m > r the
    #    identity involves unenumerated high weights; verify instead the CONSISTENCY
    #    check that the total over all cosets matches, which is exact.
    coef_r = np.array([comb(n - j, r - j) for j in range(r + 1)], dtype=np.int64)
    print(f"  m = r     : identity holds on all cosets? "
          f"{bool((hist @ coef_r == comb(n, r)).all())}")
    for m in range(r, min(n, r + 3) + 1):
        cm = np.array([comb(n - j, m - j) for j in range(r + 1)], dtype=object)
        partial = (hist.astype(object) @ cm).sum()          # sum over cosets, j <= r
        # exact total over cosets of B_m is q^r * C(n,m) q^{m-r} = C(n,m) q^m
        # the j > r part of the total is C(n,m) q^m - partial ; must be >= 0
        tot = comb(n, m) * q ** m
        print(f"  m = {m:<3}   : sum over cosets of the (j<=r) part = {partial}, "
              f"predicted total C(n,m) q^m = {tot}, "
              f"residual (j>r) = {tot - int(partial)} {'>= 0 OK' if tot - int(partial) >= 0 else 'NEGATIVE - FAIL'}")

    # -- Q2/Q3: the envelope against truth
    cum = np.cumsum(hist, axis=1)
    print(f"  {'t':>3} {'TRUTH':>6} {'identity':>9} {'packing':>8} {'nestedJ':>8} "
          f"{'best':>8} {'binding':>9}")
    for t in range(1, r + 1):
        truth = int(cum[:, t].max())
        ib = identity_bd(n, t, r)
        pb = packing(n, t, r)
        nj = nested_johnson(n, 2 * (r + 1 - t), t)
        cands = {"identity": float(ib), "packing": float(pb), "nestedJ": float(nj)}
        best = min(cands, key=cands.get)
        print(f"  {t:>3} {truth:>6d} {float(ib):>9.2f} {pb:>8d} {nj:>8d} "
              f"{cands[best]:>8.2f} {best:>9}")


def flagship():
    """Q3 at the prize: identity vs packing vs the banked 2^1013869."""
    print("\n=== AT THE FLAGSHIP RUNG (n = 2^20, k = 2^19, crystal radius) ===")
    n, k = 1 << 20, 1 << 19
    r = n - k
    print(f"  {'t (error wt)':>13} {'delta':>8} {'log2 identity':>15} "
          f"{'log2 packing':>14} {'log2 nestedJ~':>14}")
    for t in [r - 4096, r - 2048, int(0.45 * n), int(0.40 * n), int(0.35 * n),
              int((1 - (0.5 ** 0.5)) * n) + 1]:
        lam = 2 * t - (r + 1)
        li = log2(comb(n, t)) - log2(comb(r, t)) if t <= r else float("nan")
        lp = (log2(comb(n, lam + 1)) - log2(comb(t, lam + 1))) if lam >= 0 else 0.0
        # nested Johnson, asymptotic form: same leading exponent as packing, floors
        # only shave lower-order terms at these sizes
        print(f"  {t:>13} {t/n:>8.5f} {li:>15.1f} {lp:>14.1f} {'~= packing':>14}")
    print("\n  BANKED FOR COMPARISON (ORCH_the_distance_theorem.md, dead-end #2):")
    print("    raw combinatorial packing at the flagship = 2^1013869")
    print("    budget = 2^128.  Both bounds are ~10^6 bits over.  NEITHER BITES.")

    # -- how far below capacity does the SQUEEZE survive? ---------------------
    print("\n=== HOW WIDE IS THE SQUEEZE?  t = r - b, ratio bound = q^b / C(r,b) ===")
    print("    (b = 0 is the capacity radius; ACC.PHASE puts the flagship's")
    print("     gas break at b = 4157, the crystal's at b = 4096)")
    lq = 252
    print(f"  {'b':>8} {'delta':>9} {'log2(ratio bound)':>19}  note")
    for b in [0, 1, 2, 10, 100, 4096, 4157]:
        t = r - b
        if b == 0:
            lr = log2(r) - lq            # ratio - 1 <= r/q
            note = "ratio - 1 <= 2^this  <-- THE SQUEEZE"
        else:
            lr = b * lq - log2(comb(r, b))
            note = ("one grid point below capacity" if b == 1 else
                    "CRYSTAL break radius" if b == 4096 else
                    "GAS break radius = the flagship's delta*" if b == 4157 else "")
        print(f"  {b:>8} {t/n:>9.6f} {lr:>19.1f}  {note}")
    print("\n  b*log2(q) - log2 C(r,b) > 0 for EVERY b >= 1 (it is 233 at b = 1 and")
    print("  grows), so the squeeze is EXACT at b = 0 and VACUOUS at every b >= 1.")


def main():
    q1_q2(13, 6, 3, 4, "A")
    q1_q2(17, 8, 4, 2, "C")
    q1_q2(17, 8, 5, 2, "D")
    q1_q2(17, 8, 6, 2, "E")
    flagship()
    print("\nVERDICT KEY: if 'packing' or 'nestedJ' is the binding column at every")
    print("t < r, then the identity adds nothing below capacity and the previous")
    print("round's 'the LP could bite' line is WRONG and must be corrected.")


if __name__ == "__main__":
    main()
