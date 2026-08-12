#!/usr/bin/env python3
r"""THE MDS COSET IDENTITY -- an exact conservation law for coset weight counts.

Retrieval said the n-direction was already run for the CONSTANT-WEIGHT / high-rate
object (n = 16,32,64,128).  Our object -- full alphabet, weight <= t, rate 1/2 -- costs
q^{n-k} to enumerate, so exhaustive n-sweeps at rate 1/2 are IMPOSSIBLE past n ~ 8.
So instead of measuring the n-direction, DERIVE it.

THE OBSERVATION.  Let C be MDS [n,k]_q, r = n-k, H a parity check.  Every r columns of
H are linearly independent (the dual of an MDS code is MDS), so for EVERY T with
|T| = r and EVERY syndrome s, the system H_T x = s has EXACTLY ONE solution.  Hence
each coset contains exactly one vector supported in T, for each of the C(n,r) sets T.
Counting the pairs (e, T) with wt(e) <= r, supp(e) subset T, |T| = r:

    IDENTITY:  sum_{e in coset, wt(e) <= r}  C(n - wt(e), r - wt(e))  =  C(n, r)
               -- for EVERY coset, with no exception and no dependence on q.

CONSEQUENCES, all tested here:
  (A)  Lambda_max(t) <= C(n,r) / C(n-t, r-t) = C(n,t)/C(r,t),  for every t <= r.
       Field-size-FREE.
  (B)  At t = r the bound is ATTAINED:  Lambda_max(r) = C(n,r) exactly, because the
       covering radius of an MDS code is r, and a coset of weight exactly r has all
       its weight-<=r vectors at weight exactly r, each contributing C(n-r,0) = 1.
  (C)  Therefore the measured q-trend is a THEOREM, not a trend:
            Lambda_max(r) / annealed(r) = C(n,r) q^r / Vol_q(r,n)  ->  1  as q -> oo,
       with the exact finite-q value  1 / [ (1-1/q)^r * (1 + tail/lead) ].
  (D)  Below capacity (t < r) the identity is NOT tight and the packing (Johnson)
       constraint |supp(e) ^ supp(e')| <= 2t - (r+1) bites.  Report both.
"""
import numpy as np
from itertools import combinations
from math import comb


def syn_weight_hist(q, n, k, g, tmax):
    """hist[s][j] = #{e : wt(e) = j, syndrome(e) = s}, for j <= tmax."""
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


def packing_bound(n, t, r):
    """max #{t-subsets of [n], pairwise intersection <= 2t-(r+1)} via pair counting."""
    lam = 2 * t - (r + 1)
    if lam < 0:
        return 1                       # no two supports may share anything at all
    if lam >= t:
        return None                    # constraint vacuous
    # count (lam+1)-subsets: each t-set covers C(t,lam+1); two t-sets share <= C(lam,lam+1)=0
    return comb(n, lam + 1) // comb(t, lam + 1)


def run(q, n, k, g, label):
    assert pow(g, n, q) == 1 and all(pow(g, d, q) != 1 for d in range(1, n))
    r = n - k
    hist = syn_weight_hist(q, n, k, g, r)
    print(f"\n=== {label}: RS[F_{q}, mu_{n}, {k}]  rho={k/n:.3f}  r={r}  "
          f"cosets={q**r}  C(n,r)={comb(n, r)}")

    # ---- (0) THE IDENTITY, every coset, no exception -------------------------
    coef = np.array([comb(n - j, r - j) for j in range(r + 1)], dtype=np.int64)
    lhs = hist @ coef
    ok = bool((lhs == comb(n, r)).all())
    print(f"  IDENTITY  sum_j A(j)*C(n-j,r-j) = C(n,r) : "
          f"{'HOLDS' if ok else 'FAILS'} on all {q**r} cosets"
          f"{'' if ok else f' (values {sorted(set(lhs.tolist()))[:6]})'}")

    # ---- coset weights, and the covering radius ------------------------------
    cw = np.argmax(hist > 0, axis=1)
    cw[hist.sum(axis=1) == 0] = -1
    print(f"  coset-weight histogram: "
          f"{dict(zip(*[a.tolist() for a in np.unique(cw, return_counts=True)]))}"
          f"   covering radius = {cw.max()} (= r? {cw.max() == r})")

    # ---- (A)(B)(D) the bounds against the truth ------------------------------
    cum = np.cumsum(hist, axis=1)
    print(f"  {'t':>3} {'Lam_max':>8} {'ident.bd':>9} {'pack.bd':>8} "
          f"{'annealed':>12} {'max/mean':>9} {'pred ratio':>11}")
    for t in range(1, r + 1):
        mx = int(cum[:, t].max())
        ib = comb(n, t) // comb(r, t) if comb(n, t) % comb(r, t) == 0 else \
            comb(n, t) / comb(r, t)
        pb = packing_bound(n, t, r)
        vol = sum(comb(n, i) * (q - 1) ** i for i in range(t + 1))
        mean = vol / q ** r
        pred = comb(n, r) * q ** r / vol if t == r else float("nan")
        print(f"  {t:>3} {mx:>8d} {ib:>9} {str(pb):>8} {mean:>12.3f} "
              f"{mx/mean:>9.3f} {pred:>11.3f}")

    # ---- (B) the exact statement at capacity ---------------------------------
    mx_r = int(cum[:, r].max())
    print(f"  AT CAPACITY t=r : Lambda_max = {mx_r}, C(n,r) = {comb(n, r)}  "
          f"-> {'EQUAL' if mx_r == comb(n, r) else 'DIFFERENT'}"
          f"   (#cosets attaining = {(cum[:, r] == mx_r).sum()},"
          f" all of coset-weight r? "
          f"{bool((cw[cum[:, r] == mx_r] == r).all())})")


def prize_table():
    """(C) at the prize: the ratio at capacity, exactly and asymptotically.

    ratio = C(n,r) q^r / Vol_q(r,n) = 1 / [ (1-1/q)^r * (1 + T) ],  T = tail/lead.
    Leading order:  ratio - 1  ~  (r/q) * (1 - 1/(n-r+1)).
    Exact integer evaluation for n <= 64; the asymptotic elsewhere (at n = 2^20 the
    exact numerator carries ~1.3*10^8 bits, which is pointless to materialise).
    """
    from fractions import Fraction
    import math
    print("\n=== THE RATIO AT CAPACITY: C(n,r) q^r / Vol_q(r,n) ===")
    print("    log2(ratio-1) = bits by which the quenched MAXIMUM exceeds the")
    print("    annealed MEAN at delta = 1-rho.  Negative and large = they coincide.")
    print(f"  {'n':>8} {'rho':>6} {'log2 q':>7} {'log2(ratio-1) exact':>21} "
          f"{'asymptotic':>12}")
    for n, k in [(6, 3), (8, 4), (16, 8), (64, 32), (1024, 512), (1 << 20, 1 << 19)]:
        r = n - k
        for lq in [4, 8, 64, 252]:
            q = 1 << lq
            asym = math.log2(r) - lq + math.log2(1 - 1 / (n - r + 1))
            if n <= 64:
                lead = comb(n, r) * (q - 1) ** r
                tail = sum(comb(n, i) * (q - 1) ** i for i in range(r))
                ex = Fraction(comb(n, r) * q ** r - (lead + tail), lead + tail)
                exact = (f"{math.log2(ex.numerator) - math.log2(ex.denominator):>21.3f}"
                         if ex > 0 else f"{'<= 0':>21}")
            else:
                exact = f"{'(too large)':>21}"
            print(f"  {n:>8} {k/n:>6.3f} {lq:>7d} {exact} {asym:>12.3f}")
        print()


def main():
    run(13, 6, 3, 4, "A")
    run(19, 6, 3, 8, "B")
    run(31, 6, 3, 6, "B2")
    run(17, 8, 4, 2, "C")
    run(17, 8, 5, 2, "D")
    run(17, 8, 6, 2, "E")
    prize_table()


if __name__ == "__main__":
    main()
