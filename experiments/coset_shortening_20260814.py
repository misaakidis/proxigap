#!/usr/bin/env python3
r"""COSET SHORTENING: what CAT buys inside Jo's machinery (ePrint 2026/1432).

JO'S ENGINE (Thm 3.2 / Cor 3.3, refs/jo_eprint_2026-1432.pdf).  For a bad
parameter with witness A (|A| >= T = n - E), shorten on any t-subset S of A:
badness is preserved (Lemma 3.1), so double counting over ALL t-subsets gives

    B_C(E) <= [ C(n,t) / C(T,t) ] * J(n-t, K-1-t, E),          (Cor 3.3)

valid when t <= min{T, K-2} and (T-t)^2 > (n-t)(K-1-t).  Eq (13) makes the
shortened Johnson surplus LINEAR in t:
    T_t^2 - N d_t = T^2 - n d + t (n + d - 2T),
so shortening buys radius at rate (n + d - 2T) per coordinate, while the
transfer factor costs ~ (n/T)^t.  Jo takes t = O(1) (t = 17,5,2,1 at the four
rates) and gets h = O(1) integer steps, i.e. O(1/n) in relative radius, and
names the constant-relative-radius version as his open problem (sec 5.4).

WHAT CAT CHANGES.  If witness agreement sets are unions of cosets of mu_g
(measured: one mu_4-coset + 1 point at n=16, 116/116), restrict S to unions of
cosets.  The same double counting runs over the mu_g-coset lattice:

    B_C(E) <= [ C(n/g, t/g) / C(F, t/g) ] * J(n-t, K-1-t, E),
    F = #cosets fully inside A  >=  T/g   under CAT (missed points cluster),
                                 >=  n/g - E  unconditionally (pigeonhole).

Under CAT the transfer EXPONENT is divided by g: log2 Phi_CAT = log2 Phi_Jo / g.
Two readings of the n=16 measurement, indistinguishable at one length:
  (i)  FINE CAT, g = 4 fixed          ->  t may grow by a factor 4  ->  4x the
       integer steps, still O(1/n) relative.
  (ii) COARSE CAT, n/g = c fixed (A = union of a BOUNDED NUMBER of cosets)
       ->  t = s*n/c is a CONSTANT FRACTION with transfer C(c,s)/C(F,s) = O(1)
       ->  a CONSTANT relative improvement past Johnson.
Panel A decides which by measuring at n = 32.  Panel B prices both at prize
scale.
"""
import math
from math import comb, lgamma

import numpy as np

# ----------------------------------------------------------------- panel A
Q = 97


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


def cell(n):
    w = pow(primitive_root(Q), (Q - 1) // n, Q)
    dom = np.array([pow(w, i, Q) for i in range(n)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :])
          % Q).astype(np.int16)
    return dom, CW


def witness_sets(dom, CW, n, L):
    """All witness agreement sets over all monomial pencils at threshold L."""
    out = set()
    mono = {a: np.array([pow(int(x), a, Q) for x in dom], dtype=np.int64)
            for a in range(n)}
    gam = np.arange(Q, dtype=np.int64)
    for a in range(2, n):
        for b in range(2, a):
            f1, f2 = mono[a], mono[b]
            P = ((f1[None, :] + gam[:, None] * f2[None, :]) % Q).astype(np.int16)
            agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)
            hits = np.nonzero(agree.max(axis=0) >= L)[0]
            if len(hits) < 4:                    # only rich pencils
                continue
            for g_ in hits:
                for wI in np.nonzero(agree[:, g_] >= L)[0]:
                    out.add(frozenset(np.nonzero(CW[wI] == P[g_])[0].tolist()))
    return out


def coset_profile(A, n):
    """Largest g such that A contains a full coset of mu_g (indices = g Z + r)."""
    best = 0
    g = 1
    while g <= n:
        step = n // g                            # coset {r, r+step, ...} size g
        for r in range(step):
            if set(range(r, n, step)) <= A:
                best = max(best, g)
        g *= 2
    return best


def panel_A():
    print("=" * 104)
    print("(A) DECISIVE: does the CAT fibre size stay 4 (FINE, g fixed) or"
          " double with n (COARSE, n/g fixed)?")
    print("=" * 104)
    print(f"    {'n':>4} {'L':>3} {'T-K':>4} {'#witness sets':>14}"
          f" {'max full-coset size':>20} {'histogram of largest coset':>34}")
    for n, L in ((16, 5), (16, 6), (32, 5), (32, 9), (32, 10)):
        dom, CW = cell(n)
        sets = witness_sets(dom, CW, n, L)
        if not sets:
            print(f"    {n:>4} {L:>3} {L - 2:>4} {0:>14}"
                  f" {'-':>20} {'(no rich pencils)':>34}")
            continue
        prof = [coset_profile(set(A), n) for A in sets]
        hist = {}
        for p_ in prof:
            hist[p_] = hist.get(p_, 0) + 1
        print(f"    {n:>4} {L:>3} {L - 2:>4} {len(sets):>14}"
              f" {max(prof):>20} "
              f"{str(dict(sorted(hist.items(), reverse=True))):>34}")
    print("  FINE reading predicts max coset size 4 at BOTH n = 16 and n = 32.")
    print("  COARSE reading (n/g = 4) predicts 4 at n = 16 and 8 at n = 32.")


# ----------------------------------------------------------------- panel B
def J_bound(N, d, E):
    """Jo Eq (6)-(7) = BCHKS below-Johnson estimate; +inf if not applicable."""
    if N <= 0 or d <= 0 or E <= 0:
        return math.inf
    rho, gam = d / N, E / N
    eta = 1 - math.sqrt(rho) - gam
    if eta <= 0:
        return math.inf
    mB = max(math.ceil(math.sqrt(rho) / eta), 3)
    xB = mB + 0.5
    return ((2 * xB ** 5 + 3 * xB * gam * rho) / (3 * rho ** 1.5)) * N \
        + xB / math.sqrt(rho)


def lg_binom(a, b):
    if b < 0 or b > a:
        return -math.inf
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / math.log(2)


def max_E_cat(n, K, c, s, strong, budget=128.0):
    """Largest E under coset-restricted shortening with s blocks of size n/c.

    strong=False (MINIMAL hypothesis): each bad witness contains >= s full
        blocks, so the transfer factor is C(c,s)/1 = C(c,s).
    strong=True: the error set also respects blocks, so a witness contains
        F = floor(T c / n) full blocks and the factor is C(c,s)/C(F,s).
    """
    g, t = n // c, s * (n // c)
    if t > K - 2 or t < 1:
        return None
    lo, hi, best = 1, n - 1, None
    while lo <= hi:
        E = (lo + hi) // 2
        T = n - E
        ok, rec = False, None
        F = (T * c) // n
        if t <= T and (not strong or s <= F) \
                and (T - t) ** 2 > (n - t) * (K - 1 - t):
            Jv = J_bound(n - t, K - 1 - t, E)
            if math.isfinite(Jv):
                lphi = lg_binom(c, s) - (lg_binom(F, s) if strong else 0.0)
                lphi = max(lphi, 0.0)
                if lphi + math.log2(Jv) <= budget:
                    ok, rec = True, (E, t, lphi, math.log2(Jv))
        if ok:
            best = rec
            lo = E + 1
        else:
            hi = E - 1
    return best


def max_E_jo(n, K, budget=128.0, tcap=4000):
    """Jo's unrestricted transfer C(n,t)/C(T,t), optimised over t (Cor 3.3)."""
    lo, hi, best = 1, n - 1, None
    while lo <= hi:
        E = (lo + hi) // 2
        T = n - E
        found = None
        for t in range(1, min(T, K - 2, tcap) + 1):
            if (T - t) ** 2 <= (n - t) * (K - 1 - t):
                continue
            Jv = J_bound(n - t, K - 1 - t, E)
            if not math.isfinite(Jv):
                continue
            tot = lg_binom(n, t) - lg_binom(T, t) + math.log2(Jv)
            if tot <= budget:
                found = (E, t, lg_binom(n, t) - lg_binom(T, t), math.log2(Jv))
                break
        if found:
            best, lo = found, E + 1
        else:
            hi = E - 1
    return best


def panel_B():
    print("\n" + "=" * 104)
    print("(B) PRIZE SCALE (n = 2^20, q < 2^256, target 2^-128): Jo's"
          " transfer vs COSET-RESTRICTED shortening")
    print("=" * 104)
    n = 1 << 20
    print(f"    {'rate':>6} {'method':>22} {'blocks':>13} {'t':>9}"
          f" {'log2 Phi':>9} {'log2 J':>8} {'delta':>9} {'Johnson':>9}"
          f" {'gain':>10}")
    for r in (2, 4, 8, 16):
        K = n // r
        dJ = 1 - math.sqrt((K - 1) / n)
        cap = 1 - 1 / r
        jo = max_E_jo(n, K)
        if jo:
            E, t, lphi, lJ = jo
            print(f"    {'1/' + str(r):>6} {'Jo (unconditional)':>22}"
                  f" {'-':>13} {t:>9,} {lphi:>9.1f} {lJ:>8.1f}"
                  f" {E / n:>9.6f} {dJ:>9.6f} {E / n - dJ:>+10.2e}")
        for strong in (False, True):
            best = None
            for c in (2, 4, 8, 16, 32, 64, 128, 256):
                for sblk in range(1, c):
                    got = max_E_cat(n, K, c, sblk, strong)
                    if got and (best is None or got[0] > best[0][0]):
                        best = (got, c, sblk)
            if best:
                (E, t, lphi, lJ), c, sblk = best
                tag = "CAT strong (F blocks)" if strong else "CAT minimal (>= s)"
                pct = 100 * (E / n - dJ) / (cap - dJ)
                print(f"    {'':>6} {tag:>22} {f'c={c}, s={sblk}':>13}"
                      f" {t:>9,} {lphi:>9.1f} {lJ:>8.1f} {E / n:>9.6f}"
                      f" {dJ:>9.6f} {E / n - dJ:>+10.4f}"
                      f"   ({pct:.0f}% of the way to capacity)")
    print("\n  Jo's factor is ~(n/T)^t, so a 128-bit budget caps t at O(100)"
          " and the gain stays O(1/n).  A coset-restricted")
    print("  shortening set costs only C(c,s) -- INDEPENDENT of n -- so t is a"
          " constant FRACTION of n and the gain is CONSTANT.")


def main():
    panel_A()
    panel_B()


if __name__ == "__main__":
    main()
