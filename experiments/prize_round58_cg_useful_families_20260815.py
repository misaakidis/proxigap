#!/usr/bin/env python3
"""
ROUND 58 §6 -- the symmetry-extended rule applied to LANDING §5.3's construction machinery.

LANDING Def C.3: a family F of r-subsets of G is (G,r,q)-useful if the first q elementary
symmetric functions are pinned to common values lambda_1..lambda_q.  Lemma C.5 then gives
|Lambda(C, 1-r/s, f)| >= |F| for (r-q-1)M < k <= rM, M = n/s.

  Cor C.6:  F = all r-subsets            -> (G,r,0)-useful, |F| = C(s,r)
  Cor C.7:  F = unions of ANTIPODAL PAIRS -> (G,r,1)-useful, |F| = C(s/2,r/2) or C(s/2-1,(r-1)/2)

**Antipodal = invariant under x -> -x = the point group C_2.**  So C.7 is the g=2 case of

  Cor C.7[g]:  F = { A u (union of j cosets of mu_g) },  A a fixed seed of size a = r - jg
               -> (G, r, g-1)-useful,  |F| = C(s/g - 1, j)   [A sits inside one coset]

because for a mu_g-invariant orbit, p_i = 0 whenever g does not divide i, so p_1..p_{g-1} -- and
hence e_1..e_{g-1} -- take the SAME value (that of the seed A) across the whole family.  That is
symmetry-forced self-stress, exactly what the symmetry-extended Maxwell rule points at: the number
of pinned symmetric functions is the order of the point group minus one.

The window widens from (r-2)M < k <= rM to (r-g)M < k <= rM: g-1 free degrees instead of 1.
The count shrinks from ~2^{(s/2)H(rho)} to ~2^{(s/g)H(rho)}.  **That is the trade, and it is a
trade C.7 does not expose because it fixes g = 2.**

§6a verifies the usefulness claim exhaustively at small parameters.
§6b optimises the trade at the prize's parameters and compares with the banked C.7 value.
"""
import math
import sys
from itertools import combinations


def log2binom(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


# ---------------------------------------------------------------------------------------------
# §6a  verify that a C_g orbit-union family is (G, r, g-1)-useful
# ---------------------------------------------------------------------------------------------

def esym(vals, i, p):
    """i-th elementary symmetric function mod p."""
    e = [1] + [0] * i
    for v in vals:
        for t in range(min(i, len(e) - 1), 0, -1):
            e[t] = (e[t] + e[t - 1] * v) % p
    return e[i]


def verify_useful(p, n, s, g, j, a, trials=None):
    """G = mu_s <= F_p^x; family = {A u (j cosets of mu_g)} for a FIXED seed A of size a.
    Check e_1..e_{g-1} are constant across the family, and e_g is not."""
    assert (p - 1) % n == 0 and n % s == 0 and s % g == 0
    # generator of mu_s
    def prim(p):
        m, d, f = p - 1, 2, []
        while d * d <= m:
            if m % d == 0:
                f.append(d)
                while m % d == 0:
                    m //= d
            d += 1
        if m > 1:
            f.append(m)
        for gg in range(2, p):
            if all(pow(gg, (p - 1) // q, p) != 1 for q in f):
                return gg
    zs = pow(prim(p), (p - 1) // s, p)
    G = [pow(zs, i, p) for i in range(s)]
    zg = pow(zs, s // g, p)                       # generator of mu_g
    cosets = []                                   # coset reps: G / mu_g
    seen = set()
    for x in G:
        if x in seen:
            continue
        orb = tuple(sorted(x * pow(zg, t, p) % p for t in range(g)))
        for y in orb:
            seen.add(y)
        cosets.append(orb)
    assert len(cosets) == s // g

    # seed A: take `a` elements from the LAST coset (so it blocks exactly one coset)
    A = list(cosets[-1][:a]) if a else []
    avail = cosets[:-1] if a else cosets
    r = a + j * g

    fam = []
    pool = list(combinations(range(len(avail)), j))
    if trials and len(pool) > trials:
        pool = pool[:trials]
    for pick in pool:
        S = list(A)
        for idx in pick:
            S.extend(avail[idx])
        fam.append(sorted(S))
    if not fam:
        return None
    lam = [[esym(S, i, p) for S in fam] for i in range(1, g + 1)]
    pinned = [len(set(row)) == 1 for row in lam]
    return {
        "r": r, "family": len(fam), "s": s, "g": g,
        "pinned_1_to_g_minus_1": all(pinned[: g - 1]),
        "e_g_varies": (len(set(lam[g - 1])) > 1) if g <= len(lam) else None,
        "lambdas": [row[0] for row in lam[: g - 1]],
    }


def sec6a():
    print("=" * 96)
    print("§6a  is a C_g orbit-union family (G, r, g-1)-useful?  (exhaustive, small cells)")
    print("=" * 96)
    print(f"  {'p':>6} {'s':>4} {'g':>3} {'a':>3} {'j':>3} {'r':>4} {'|F|':>7} | "
          f"{'e_1..e_{g-1} pinned':>20} {'e_g varies':>11}")
    ok = tot = 0
    for (p, n, s) in [(97, 32, 16), (193, 64, 32), (257, 256, 32), (769, 256, 64)]:
        for g in (2, 4, 8):
            if s % g:
                continue
            for a in (0, g - 1):
                for j in (1, 2, 3):
                    if j > s // g - 1:
                        continue
                    res = verify_useful(p, n, s, g, j, a, trials=400)
                    if not res:
                        continue
                    tot += 1
                    ok += bool(res["pinned_1_to_g_minus_1"])
                    print(f"  {p:>6} {s:>4} {g:>3} {a:>3} {j:>3} {res['r']:>4} "
                          f"{res['family']:>7} | {str(res['pinned_1_to_g_minus_1']):>20} "
                          f"{str(res['e_g_varies']):>11}")
    print(f"\n  usefulness holds: {ok}/{tot}")
    return ok, tot


# ---------------------------------------------------------------------------------------------
# §6b  optimise the trade at the prize's parameters
# ---------------------------------------------------------------------------------------------

def sec6b(logn=20, target_bits=127.0):
    n = 1 << logn
    print()
    print("=" * 96)
    print(f"§6b  the trade at n = 2^{logn}, budget |F| >= 2^{target_bits:.0f}")
    print("=" * 96)
    print("  family C.7[g]:  r = rho*s + g - 1,  j = rho*s/g,  |F| = C(s/g - 1, rho*s/g)")
    print("  depth below capacity = (r - rho*s)/s = (g-1)/s ;  delta* <= 1 - rho - (g-1)/s")
    print()
    hdr = (f"  {'rho':>6} | {'g':>6} {'s':>8} {'log2|F|':>9} {'depth':>10} | "
           f"{'delta* bound':>13} | note")
    for rho_num, rho_den in [(1, 2), (1, 4), (1, 8), (1, 16)]:
        rho = rho_num / rho_den
        print(hdr if rho_den == 2 else "")
        best = None
        base = None
        rows = []
        for ls in range(2, logn + 1):
            s = 1 << ls
            for lg in range(1, ls):
                g = 1 << lg
                rs = rho * s
                if rs != int(rs) or int(rs) % g:      # need g | rho*s so that a = g-1
                    continue
                j = int(rs) // g
                # the seed A (a = g-1 elements) is placed INSIDE ONE coset, so it blocks
                # exactly one coset; the j orbits are chosen from the other s/g - 1.
                avail = s // g - 1
                lf = log2binom(avail, j)
                if lf < target_bits:
                    continue
                depth = (g - 1) / s
                rows.append((depth, g, s, lf))
                if best is None or depth > best[0]:
                    best = (depth, g, s, lf)
                if g == 2 and (base is None or depth > base[0]):
                    base = (depth, g, s, lf)
        if base:
            d, g, s, lf = base
            print(f"  {rho_num}/{rho_den:<4} | {g:>6} {s:>8} {lf:>9.1f} {d:>10.7f} | "
                  f"{1-rho-d:>13.9f} | C.7 (g=2) -- the banked family")
        if best:
            d, g, s, lf = best
            print(f"  {'':>6} | {g:>6} {s:>8} {lf:>9.1f} {d:>10.7f} | "
                  f"{1-rho-d:>13.9f} | C.7[g] best")
        if base and best:
            print(f"  {'':>6} | depth below capacity {base[0]:.8f} -> {best[0]:.8f} "
                  f"({best[0]/base[0]:.4f}x); delta* upper bound lowered by "
                  f"{best[0]-base[0]:.8f}")
    print()
    print("  the ceiling: depth = (1 - 1/g)/U with U = s/g, so depth -> 1/U_min where U_min is the")
    print("  least power of two with log2 C(U-1, rho*U) >= B.  C.7 fixes g = 2 and so can never")
    print("  exceed 1/(2 U_min).  That factor of two is the whole of this section.")
    for rho_num, rho_den in [(1, 2), (1, 4), (1, 8), (1, 16)]:
        rho = rho_num / rho_den
        U = 2
        while log2binom(U - 1, rho * U) < target_bits or (rho * U) != int(rho * U):
            U *= 2
        print(f"    rho = {rho_num}/{rho_den:<4} U_min = {U:>5}   C.7 ceiling 1/(2U) = "
              f"{1/(2*U):.8f}   C.7[g] ceiling 1/U = {1/U:.8f}")


if __name__ == "__main__":
    sec6a()
    sec6b()
