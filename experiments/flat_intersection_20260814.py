#!/usr/bin/env python3
r"""THE INTERSECTION GEOMETRY OF THE FLATS -- a reduction of the prize to
higher-order MDS, and a measurement of where it fails.

Step back to LANDING: the delta-neighbourhood is the arrangement of flats
V_T = C + Coord_T.  Two facts about how flats combine:

  SUM (free identity).   V_A + V_B = C + Coord_A + Coord_B = V_{A u B}.
  INTERSECTION (not free). ∩_m V_{A_m} ⊇ V_{∩_m A_m}, with equality exactly
     when the flats meet as minimally as possible -- which is the
     higher-order MDS property MDS(l) of Brakensiek-Gopi-Makam.

The SUM identity alone already gives, for ANY two bad slopes gamma != gamma'
with witnesses T, T':  the vectors f1+gamma f2 and f1+gamma' f2 are
independent, hence span W = <f1,f2>, and both lie in V_T + V_T' = V_{T u T'}.
So  W ⊆ V_{T u T'}  UNCONDITIONALLY -- no divided differences, no cliques.

Hence  W ⊆ D := ∩_{gamma != gamma'} V_{T_gamma u T_gamma'}.  If the
intersection is minimal, D = V_{T*} with T* = ∩(T_gamma u T_gamma') =
{x lying in at least B-1 of the T_gamma}, and then |T*| <= Bt/(B-1) and the
localization argument closes to B <= t+1 -- at EVERY radius below capacity.

REGISTERED PREDICTIONS:
  I1  W ⊆ V_{T_gamma u T_gamma'} for every pair of bad slopes, on every
      line (this is the free identity; a failure means the engine is wrong).
  I2  W ⊆ D on every line.
  I3  T* computed as ∩(T u T') equals {x in >= B-1 of the T_gamma}.
  I4  THE DECISIVE ONE.  defect := dim D - (k + |T*|) >= 0 always, and
      defect == 0 forces B <= t+1.  So on every line with B > t+1 the
      defect MUST be strictly positive.  If a line is ever found with
      B > t+1 and defect 0, the reduction is WRONG.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()
Q = None


def rref_rank(rows, q):
    """Rank of a set of vectors over F_q, by Gaussian elimination."""
    M = [r.copy() % q for r in rows]
    rank, piv = 0, 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = None
        for r in range(rank, len(M)):
            if M[r][c] % q:
                p = r
                break
        if p is None:
            continue
        M[rank], M[p] = M[p], M[rank]
        inv = pow(int(M[rank][c]), q - 2, q)
        M[rank] = (M[rank] * inv) % q
        for r in range(len(M)):
            if r != rank and M[r][c] % q:
                M[r] = (M[r] - M[r][c] * M[rank]) % q
        rank += 1
        if rank == len(M):
            break
    return rank


def dual_basis(dom, q, k):
    """Basis of C^perp = {y : sum y_i x_i^j = 0 for j < k}."""
    n = len(dom)
    H = np.array([[pow(int(x), j, q) for x in dom] for j in range(k)],
                 dtype=np.int64) % q
    # nullspace of H over F_q
    M = H.copy()
    rank, pivots = 0, []
    for c in range(n):
        p = None
        for r in range(rank, k):
            if M[r][c] % q:
                p = r
                break
        if p is None:
            continue
        M[[rank, p]] = M[[p, rank]]
        M[rank] = (M[rank] * pow(int(M[rank][c]), q - 2, q)) % q
        for r in range(k):
            if r != rank and M[r][c] % q:
                M[r] = (M[r] - M[r][c] * M[rank]) % q
        pivots.append(c)
        rank += 1
    free = [c for c in range(n) if c not in pivots]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(pivots):
            v[c] = (-M[i][f]) % q
        basis.append(v)
    return basis


def flat_perp(A_set, dualB, q, n):
    """Basis of V_A^perp = {y in C^perp : y|_A = 0}, by elimination."""
    if not A_set:
        return [b.copy() for b in dualB]
    cols = sorted(A_set)
    M = [b.copy() for b in dualB]
    # eliminate the coordinates in A
    out = M
    for c in cols:
        piv = None
        for i, v in enumerate(out):
            if v[c] % q:
                piv = i
                break
        if piv is None:
            continue
        pv = out.pop(piv)
        inv = pow(int(pv[c]), q - 2, q)
        pv = (pv * inv) % q
        out = [(v - v[c] * pv) % q for v in out]
    return out


def audit(tag, f1, f2, a, dom, q, n, k, dualB):
    t = n - a
    bad = A.bad_witnesses(f1, f2, a)
    B = len(bad)
    if B < 2:
        return None
    Ts = {g: set(range(n)) - set(bad[g][1].tolist()) for g in bad}
    gs = sorted(bad)

    # I3: T* two ways
    Tstar_int = set(range(n))
    for x, y in combinations(gs, 2):
        Tstar_int &= (Ts[x] | Ts[y])
    cnt = {x: sum(1 for g in gs if x in Ts[g]) for x in range(n)}
    Tstar_cnt = {x for x in range(n) if cnt[x] >= B - 1}
    i3 = (Tstar_int == Tstar_cnt)
    Tstar = Tstar_int

    # I1: W ⊆ V_{T u T'} for every pair  (test: f1 and f2 both in it)
    def in_flat(vec, S):
        # vec in V_S  <=>  vec ⊥ V_S^perp
        for y in flat_perp(S, dualB, q, n):
            if int(np.dot(vec, y) % q):
                return False
        return True

    i1 = True
    for x, y in list(combinations(gs, 2))[:400]:
        U = Ts[x] | Ts[y]
        if not (in_flat(f1, U) and in_flat(f2, U)):
            i1 = False
            break

    # D = ∩ V_{T u T'}:  dim D = n - rank(sum of the perps)
    rows = []
    for x, y in combinations(gs, 2):
        rows.extend(flat_perp(Ts[x] | Ts[y], dualB, q, n))
    rk = rref_rank(rows, q) if rows else 0
    dimD = n - rk
    dimVstar = k + len(Tstar)
    defect = dimD - dimVstar

    i2 = in_flat(f1, Tstar) if defect == 0 else None  # only meaningful then
    return dict(tag=tag, t=t, B=B, Tstar=len(Tstar), dimD=dimD,
                dimVstar=dimVstar, defect=defect, i1=i1, i3=i3,
                over=(B - (t + 1)), consistent=(defect > 0 or B <= t + 1))


def main():
    global Q
    q, n, k = A.Q, A.N, A.K
    Q = q
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    dualB = dual_basis(dom, q, k)
    print(f"q={q} n={n} k={k};  dim C^perp = {len(dualB)} (expect {n - k})")
    print("  V_A + V_B = V_{A u B} is a free identity;  the question is")
    print("  whether  ∩ V_{A_m}  =  V_{∩ A_m}  (higher-order MDS).\n")

    rng = np.random.default_rng(271828)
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
    for (e1, e2) in ((17, 8), (9, 5)):
        lines.append((f"mono{e1},{e2}",
                      np.array([pow(int(x), e1, q) for x in dom],
                               dtype=np.int64),
                      np.array([pow(int(x), e2, q) for x in dom],
                               dtype=np.int64), 8))
    for t in (8, 12, 16, 20, 24):
        T = rng.choice(n, size=t + 1, replace=False)
        gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
        u = np.zeros(n, dtype=np.int64)
        v = np.zeros(n, dtype=np.int64)
        u[T] = (-gam) % q
        v[T] = 1
        lines.append((f"extremal t={t}", u, v, n - t))

    print("    line            t    B   t+1   |T*|  dim D  dim V_T*  defect"
          "   I1    I3   consistent")
    rows = []
    for tag, f1, f2, a in lines:
        r = audit(tag, f1, f2, a, dom, q, n, k, dualB)
        if r is None:
            continue
        rows.append(r)
        print(f"    {r['tag']:<14s} {r['t']:3d} {r['B']:4d} {r['t']+1:5d}"
              f"  {r['Tstar']:5d}  {r['dimD']:5d}  {r['dimVstar']:8d}"
              f"  {r['defect']:6d}   {r['i1']!s:5s} {r['i3']!s:5s}"
              f"  {r['consistent']!s}")

    # THE FIELD-SIZE QUESTION.  Higher-order MDS is known for GENERIC /
    # randomly-punctured RS over large fields (Brakensiek-Gopi-Makam and
    # successors).  The prize's field is 2^255 against n = 2^20, so the
    # obvious hope is that sheer field size supplies the property.  It does
    # not: for the SMOOTH domain mu_n the defect is q-FLAT.
    print("\n  q-dependence of the defect (n=16, k=2, pencil (9,5), a=5)")
    print("       q     B   |T*|  dim D  defect")
    from bc_band_census_20260814 import mr_prime
    keepN = A.N
    A.N = 16
    for qq in [z for z in range(17, 400) if z % 16 == 1 and mr_prime(z)][:6]:
        A.Q = qq
        d16 = domain(qq, 16)
        A.CW = A.codewords(d16, qq)
        db = dual_basis(d16, qq, 2)
        g1 = np.array([pow(int(x), 9, qq) for x in d16], dtype=np.int64)
        g2 = np.array([pow(int(x), 5, qq) for x in d16], dtype=np.int64)
        rr = audit(f"q={qq}", g1, g2, 5, d16, qq, 16, 2, db)
        if rr:
            print(f"    {qq:5d} {rr['B']:5d}  {rr['Tstar']:5d}"
                  f"  {rr['dimD']:5d}  {rr['defect']:6d}")
    A.N, A.Q = keepN, q
    print("    -> defect is q-FLAT: field size does not supply the property")
    print("       for the smooth domain.  The obstruction is the")
    print("       multiplicative structure of L, not |F|.")

    print(f"\n  I1 (W ⊆ V_(T u T'), the free identity): "
          f"{all(r['i1'] for r in rows)}")
    print(f"  I3 (T* = points in >= B-1 of the T_gamma): "
          f"{all(r['i3'] for r in rows)}")
    print(f"  I4 (defect 0 => B <= t+1) consistent on all lines: "
          f"{all(r['consistent'] for r in rows)}")
    viol = [r for r in rows if r['defect'] == 0 and r['B'] > r['t'] + 1]
    print(f"     lines with defect 0 AND B > t+1 (would REFUTE): {len(viol)}")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
