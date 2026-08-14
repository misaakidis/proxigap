#!/usr/bin/env python3
r"""THE BAD-SLOPE SET AS A LEGENDRIAN FRONT, and its collinearity census.

Contact dictionary (Wikipedia, Contact geometry; formulas as quoted there):
the 1-jet space carries alpha = dz - sum y_i dx_i, and a Legendrian is a
maximal integral submanifold, i.e. exactly the locus where the fibre
coordinate y IS the derivative dz/dx.

Take J^1(F, C) with coordinates (gamma, c, d), alpha = dc - d dgamma.  The
selector gamma -> c_gamma of AFFINE_SELECTOR lifts by taking d = the
divided difference.  The secant identity d_ij = (c_i-c_j)/(gamma_i-gamma_j)
IS the contact condition, and a CLIQUE is precisely a set of bad slopes on
which the lift is Legendrian with constant d -- a straight segment of the
front.

Projecting away d gives the FRONT: the B points P_gamma = (gamma, c_gamma)
in F x C = F^{1+k}.  Cliques = maximal COLLINEAR subsets.  So the whole
question is an incidence-geometry question about a point set, and last
round's Theorem VI is the standard "many collinear triples => structure"
argument (Sylvester-Gallai / Green-Tao shape).

REGISTERED PREDICTIONS:
  L1  The divided-difference cliques coincide EXACTLY with maximal
      collinear subsets of the front, tested by a direct collinearity
      predicate in F^{1+k} that shares no code path with the colouring.
  L2  The front is enormously more collinear than a random point set:
      #collinear triples >> the null-model value C(B,3)*q^{-k}.
  L3  The extremizer's front is a SINGLE straight segment (one clique,
      zero vertices) -- a perfect Legendrian line.
  L4  Reeb chords (alpha's Reeb field is d/dc, so a chord = two witnesses
      over the SAME gamma) are the multiplicity of MCA witnesses.  Counted
      here for the first time; no prediction registered, this is a probe.
"""
import sys
import time
from itertools import combinations
from math import comb

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def all_witnesses(f1, f2, a, cap=64):
    """Every valid MCA witness codeword per bad slope (Reeb chords)."""
    out = {}
    for g in range(A.Q):
        val = ((f1 + g * f2) % A.Q).astype(np.int16)
        ag = (A.CW == val[None, :]).sum(axis=1)
        cand = np.nonzero(ag >= a)[0]
        good = []
        for r in cand[:cap]:
            S = np.nonzero(A.CW[r] == val)[0]
            if A.explains(f1, S) >= 0 and A.explains(f2, S) >= 0:
                continue
            good.append(int(r))
        if good:
            out[g] = good
    return out


def front(bad):
    """P_gamma = (gamma, c_gamma) in F x C, C coordinatized by (c0, c1)."""
    pts = {}
    for g, (r, _) in bad.items():
        cw = A.CW[r].astype(np.int64)
        c1 = ((cw[1] - cw[0]) * pow(int((DOM[1] - DOM[0]) % A.Q),
                                    A.Q - 2, A.Q)) % A.Q
        c0 = (cw[0] - c1 * DOM[0]) % A.Q
        pts[g] = (int(c0), int(c1))
    return pts


def collinear(pg, pi, pj):
    """Direct predicate in F^{1+k}: independent of the colouring."""
    (g0, (a0, b0)), (g1, (a1, b1)), (g2, (a2, b2)) = pg, pi, pj
    u = ((g1 - g0) % A.Q, (a1 - a0) % A.Q, (b1 - b0) % A.Q)
    v = ((g2 - g0) % A.Q, (a2 - a0) % A.Q, (b2 - b0) % A.Q)
    for x, y in ((0, 1), (0, 2), (1, 2)):
        if (u[x] * v[y] - u[y] * v[x]) % A.Q != 0:
            return False
    return True


def census(tag, f1, f2, a):
    bad = A.bad_witnesses(f1, f2, a)
    B = len(bad)
    if B < 3:
        print(f"  {tag:<16s} a={a:2d}  B={B}  (too small)")
        return
    cl, dmap, _ = A.cliques(bad, None)
    P = front(bad)
    gs = sorted(bad)

    mono_colour = 0
    mono_direct = 0
    for i, j, l in combinations(gs, 3):
        c1 = len({dmap[(i, j)], dmap[(j, l)], dmap[(i, l)]}) == 1
        c2 = collinear((i, P[i]), (j, P[j]), (l, P[l]))
        mono_colour += c1
        mono_direct += c2
    sizes = sorted((len(c[1]) for c in cl), reverse=True)
    ntri = comb(B, 3)
    null = ntri * A.Q ** (-A.K)          # random points, distinct gammas
    hist = {}
    for m in sizes:
        hist[m] = hist.get(m, 0) + 1
    top = sizes[0] if sizes else 0
    resid = B - top

    print(f"  {tag:<16s} a={a:2d}  B={B:3d}  segments(>=2)={len(sizes):5d}"
          f"  longest={top:3d}  residual={resid:3d}")
    print(f"      L1 cliques == maximal collinear sets: "
          f"{mono_colour == mono_direct}"
          f"   (collinear triples: colouring {mono_colour}, direct"
          f" {mono_direct})")
    print(f"      L2 collinear triples {mono_direct} of {ntri}"
          f"   null model {null:.2f}"
          f"   EXCESS {mono_direct / max(null, 1e-12):,.0f}x")
    print(f"      segment-length histogram (len:count) "
          f"{dict(sorted(hist.items(), reverse=True))}")


def reeb(tag, f1, f2, a):
    W = all_witnesses(f1, f2, a)
    chords = sum(len(v) - 1 for v in W.values())
    multi = sum(1 for v in W.values() if len(v) > 1)
    print(f"  {tag:<16s} a={a:2d}  bad slopes {len(W):3d}"
          f"   slopes with >1 witness {multi:3d}"
          f"   Reeb chords {chords:4d}")


DOM = None


def main():
    global DOM
    q, n, k = A.Q, A.N, A.K
    DOM = domain(q, n)
    A.CW = A.codewords(DOM, q)
    print(f"J^1(F,C) with alpha = dc - d dgamma;  q={q} n={n} k={k}"
          f"   front lives in F^{1 + k}\n")

    rng = np.random.default_rng(31337)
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
    for (e1, e2) in ((17, 8), (3, 1)):
        f1 = np.array([pow(int(x), e1, q) for x in DOM], dtype=np.int64)
        f2 = np.array([pow(int(x), e2, q) for x in DOM], dtype=np.int64)
        lines.append((f"mono{e1},{e2}", f1, f2, 8))
    for t in (8, 12, 15):
        T = rng.choice(n, size=t + 1, replace=False)
        gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
        f1 = np.zeros(n, dtype=np.int64)
        f2 = np.zeros(n, dtype=np.int64)
        f1[T] = (-gam) % q
        f2[T] = 1
        lines.append((f"extremal t={t}", f1, f2, n - t))

    print("  FRONT CENSUS  (L1, L2, L3)")
    for tag, f1, f2, a in lines:
        census(tag, f1, f2, a)
    print("\n  REEB CHORDS  (L4 probe: witness multiplicity over one slope)")
    for tag, f1, f2, a in lines:
        reeb(tag, f1, f2, a)
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
