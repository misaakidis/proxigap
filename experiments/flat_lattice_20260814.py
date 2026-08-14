#!/usr/bin/env python3
r"""THE FLAT LATTICE: an exact dimension formula, and the saturation barrier.

S |-> V_S = C + Coord_S maps the Boolean lattice into the subspace lattice.
It preserves JOIN exactly (V_A + V_B = V_{A u B}, an identity).  It does NOT
preserve MEET.  The whole question is by how much it fails, and for an MDS
code that is answerable in closed form, because

    dim V_S = min(k + |S|, n)          (MDS: dim(C cap Coord_S) = max(0, |S|-(n-k)))

so by the modular law dim(V_A cap V_B) = dim V_A + dim V_B - dim V_{A u B},

  THEOREM IX.  dim(V_A cap V_B) = k + |A cap B| + max(0, k + |A u B| - n),
  i.e. the flats meet MINIMALLY iff |A u B| <= n-k, and the DEFECT is
  exactly k + |A u B| - n when that fails.

Two consequences the script tests:
  (a) by induction, ∩_m V_{A_m} = V_{∩_m A_m} whenever |U_m A_m| <= n-k;
      hence (Theorem X) if the witness sets of a line satisfy
      |U_gamma T_gamma| <= n-k then B <= t+1, at ANY radius.
  (b) THE SATURATION BARRIER.  V_S = F^n as soon as |S| > n-k.  So the
      containment W ⊆ V_{T u T'} -- the engine of every pair argument in
      this program -- becomes VACUOUS once |T u T'| > n-k, i.e. once
      2*delta > 1-rho.  The radius doubling is not a heuristic: the flat
      lattice literally saturates.

REGISTERED PREDICTIONS:
  X1  Theorem IX holds as an EQUALITY on every pair tested (a formula, not
      a bound).
  X2  ∩ V_{A_m} = V_{∩ A_m} on every family with |U A_m| <= n-k.
  X3  every line whose witness union fits in n-k has B <= t+1; the
      extremizers satisfy the hypothesis (their witnesses all lie in T*).
  X4  the fraction of witness PAIRS that saturate (|T u T'| > n-k) rises
      from 0 to 1 across 2t = n-k -- locating the barrier.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
import flat_intersection_20260814 as FI
from bc_band_census_20260814 import domain

T0 = time.time()


def dim_flat_meet(S1, S2, dualB, q, n):
    """dim(V_S1 cap V_S2) computed from the duals: = n - rank(perp1 + perp2)."""
    rows = FI.flat_perp(set(S1), dualB, q, n) + \
        FI.flat_perp(set(S2), dualB, q, n)
    if not rows:
        return n
    return n - FI.rref_rank(rows, q)


def dim_family_meet(fam, dualB, q, n):
    rows = []
    for S in fam:
        rows.extend(FI.flat_perp(set(S), dualB, q, n))
    if not rows:
        return n
    return n - FI.rref_rank(rows, q)


def main():
    q, n, k = 97, 32, 2
    A.Q, A.N, A.K = q, n, k
    FI.Q = q
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    dualB = FI.dual_basis(dom, q, k)
    rng = np.random.default_rng(1618033)
    print(f"q={q} n={n} k={k};  n-k={n - k};  V_S saturates at |S| > {n - k}\n")

    # ---- X1: the exact formula on random pairs -------------------------
    print("  X1  dim(V_A cap V_B) == k + |A cap B| + max(0, k+|A u B|-n)")
    bad = 0
    for _ in range(300):
        a1 = int(rng.integers(0, n + 1))
        a2 = int(rng.integers(0, n + 1))
        S1 = set(rng.choice(n, size=a1, replace=False).tolist())
        S2 = set(rng.choice(n, size=a2, replace=False).tolist())
        got = dim_flat_meet(S1, S2, dualB, q, n)
        pred = min(k + len(S1), n) + min(k + len(S2), n) \
            - min(k + len(S1 | S2), n)
        pred = max(pred, 0)
        formula = k + len(S1 & S2) + max(0, k + len(S1 | S2) - n)
        if got != pred or (len(S1) <= n - k and len(S2) <= n - k
                           and got != formula):
            bad += 1
    print(f"      mismatches over 300 random pairs: {bad}")

    # ---- X2: family minimality under the union condition ---------------
    print("\n  X2  |U A_m| <= n-k  =>  ∩ V_{A_m} = V_{∩ A_m}")
    ok2 = 0
    tot2 = 0
    for _ in range(60):
        U = set(rng.choice(n, size=n - k, replace=False).tolist())
        Ul = sorted(U)
        fam = []
        for _ in range(int(rng.integers(2, 7))):
            sz = int(rng.integers(1, len(Ul)))
            fam.append(set(rng.choice(Ul, size=sz, replace=False).tolist()))
        inter = set(range(n))
        for S in fam:
            inter &= S
        got = dim_family_meet(fam, dualB, q, n)
        tot2 += 1
        if got == min(k + len(inter), n):
            ok2 += 1
    print(f"      families with minimal meet: {ok2}/{tot2}")

    # ---- X3 / X4: on real lines ----------------------------------------
    print("\n  X3/X4  on actual MCA lines")
    print("      line             t    B   t+1  |U T_g|  n-k  hyp?"
          "  satur. pair frac   verdict")
    lines = []
    try:
        vals = {}
        for ln in open("/home/user/proxigap/notes/data_bc_witness.txt"):
            if ln.startswith(("f1", "f2")):
                nm, v = ln.split("=")
                vals[nm.strip()] = np.array(
                    [int(z) for z in v.split(",")], dtype=np.int64)
        lines.append(("witness58", vals["f1"], vals["f2"], 8))
    except FileNotFoundError:
        pass
    for (e1, e2) in ((17, 8),):
        lines.append((f"mono{e1},{e2}",
                      np.array([pow(int(x), e1, q) for x in dom],
                               dtype=np.int64),
                      np.array([pow(int(x), e2, q) for x in dom],
                               dtype=np.int64), 8))
    for t in (6, 10, 14, 15, 16, 18, 22, 26):
        T = rng.choice(n, size=min(t + 1, n), replace=False)
        gam = rng.choice(np.arange(1, q), size=len(T), replace=False)
        u = np.zeros(n, dtype=np.int64)
        v = np.zeros(n, dtype=np.int64)
        u[T] = (-gam) % q
        v[T] = 1
        lines.append((f"extremal t={t}", u, v, n - t))

    allok = True
    for tag, f1, f2, a in lines:
        t = n - a
        bd = A.bad_witnesses(f1, f2, a)
        B = len(bd)
        if B < 2:
            continue
        Ts = {g: set(range(n)) - set(bd[g][1].tolist()) for g in bd}
        UN = set()
        for g in Ts:
            UN |= Ts[g]
        hyp = len(UN) <= n - k
        pairs = list(combinations(sorted(bd), 2))
        sat = sum(1 for x, y in pairs if len(Ts[x] | Ts[y]) > n - k)
        frac = sat / len(pairs)
        good = (not hyp) or (B <= t + 1)
        allok &= good
        print(f"      {tag:<15s} {t:3d} {B:4d} {t + 1:5d}  {len(UN):6d}"
              f"  {n - k:4d}  {hyp!s:5s}   {frac:12.3f}   "
              f"{'ok' if good else '*** VIOLATION ***'}")
    print(f"\n      X3 (hypothesis => B <= t+1) held on every line: {allok}")

    # saturation curve
    print("\n  X4  saturation of the PAIR containment, by radius")
    print("      t   2t   n-k   V_{T u T'} saturated?  (2t > n-k)")
    for t in range(8, n - k + 1, 2):
        print(f"     {t:3d} {2 * t:4d} {n - k:5d}   "
              f"{'SATURATED - pair argument vacuous' if 2 * t > n - k else 'informative'}")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
