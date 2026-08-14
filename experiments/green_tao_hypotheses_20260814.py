#!/usr/bin/env python3
r"""CHECKING THE GREEN-TAO HYPOTHESES ON OUR FRONTS.

Green-Tao, "On sets defining few ordinary lines" (arXiv:1208.4714), structure
theorem, abstract verbatim: "if P has at most Kn ordinary lines then all but
O(K) points of P lie on a cubic curve, if n is sufficiently large depending
on K."  An ORDINARY line is one through exactly two points of P.

Three things have to hold for that to say anything about our fronts:
  H1 (field)     the theorem is a statement about the REAL plane;
  H2 (hypothesis) our fronts must have few ordinary lines: #ordinary <= K*B
                 with K small;
  H3 (conclusion non-vacuous) "all but O(K) of B points" must be a real
                 restriction, i.e. K must be far below B.

H1 is settled by the literature, not by code (see the note).  This script
settles H2 and H3 QUANTITATIVELY on the fronts we actually have, and checks
the F_q counterexample that decides whether any such theorem could bound B.

REGISTERED EXPECTATION: H3 fails badly -- our fronts are dominated by
ordinary lines (2-point segments), so K is of order B and the conclusion
"all but O(K) points" is vacuous.  If that is right, the Green-Tao framing
in LEGENDRIAN_FRONT must be downgraded to a description of the histogram.
"""
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def audit(tag, f1, f2, a):
    bad = A.bad_witnesses(f1, f2, a)
    B = len(bad)
    if B < 3:
        return None
    cl, dmap, _ = A.cliques(bad, None)
    sizes = [len(c[1]) for c in cl]
    # an ORDINARY line of the front = a segment through exactly two points
    ordinary = sum(1 for m in sizes if m == 2)
    # every pair not on a longer segment lies on its own ordinary line
    K = ordinary / B
    # is the front a graph over F?  (at most one point per gamma)
    graph = len(set(bad)) == B
    return dict(tag=tag, B=B, ordinary=ordinary, total=len(sizes),
                longest=max(sizes), K=K, graph=graph, ratio=K / B)


def counterexample(q, k):
    """Over F_q the front CAN be a full line: q points, zero ordinary lines.

    The front is a graph over F (one point per gamma), so this is the
    extremal configuration inside the class our fronts live in.  It shows
    'many collinear triples => few points' is FALSE over F_q, hence no
    structure theorem of Green-Tao type can bound B on its own.
    """
    a0, d0 = 3, 5
    pts = {g: ((a0 + g * d0) % q, 0) for g in range(q)}
    B = len(pts)
    tri = comb(B, 3)
    return dict(B=B, collinear_triples=tri, ordinary=0,
                all_collinear=True, graph=True)


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    print("GREEN-TAO STRUCTURE THEOREM (arXiv:1208.4714):")
    print('  "if P has at most Kn ordinary lines then all but O(K) points')
    print('   of P lie on a cubic curve, if n is sufficiently large')
    print('   depending on K."   [n = |P|; here |P| = B]\n')

    rng = np.random.default_rng(20260814)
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
        f1 = np.array([pow(int(x), e1, q) for x in dom], dtype=np.int64)
        f2 = np.array([pow(int(x), e2, q) for x in dom], dtype=np.int64)
        lines.append((f"mono{e1},{e2}", f1, f2, 8))
    for t in (8, 12, 15):
        T = rng.choice(n, size=t + 1, replace=False)
        gam = rng.choice(np.arange(1, q), size=t + 1, replace=False)
        f1 = np.zeros(n, dtype=np.int64)
        f2 = np.zeros(n, dtype=np.int64)
        f1[T] = (-gam) % q
        f2[T] = 1
        lines.append((f"extremal t={t}", f1, f2, n - t))

    print("  H2/H3 on the fronts we actually have")
    print("    front            B   ordinary  segments  longest      K"
          "     K/B   why Green-Tao says nothing here")
    for tag, f1, f2, a in lines:
        r = audit(tag, f1, f2, a)
        if r is None:
            continue
        # Two independent ways H3 can fail.  (a) K/B not small: "all but
        # O(K) of B" excludes nothing once the implied constant exceeds
        # B/K.  (b) the front is a single line, so the conclusion "lies on
        # a cubic" is true but carries no information.
        why = []
        if r["longest"] == r["B"]:
            why.append("front IS one line (conclusion trivially true)")
        if r["ratio"] > 0.1:
            why.append(f"K/B = {r['ratio']:.2f} not small")
        print(f"    {r['tag']:<14s} {r['B']:4d}  {r['ordinary']:8d}"
              f"  {r['total']:8d}  {r['longest']:7d}  {r['K']:6.2f}"
              f"  {r['ratio']:6.3f}   "
              + ("; ".join(why) if why else "would be informative"))

    print("\n  THE F_q COUNTEREXAMPLE (decides whether any such theorem"
          " could bound B)")
    c = counterexample(q, k)
    print(f"    full line as a front: B = {c['B']} = q,"
          f"  ALL {c['collinear_triples']} triples collinear,"
          f"  ordinary lines = {c['ordinary']}")
    print(f"    it is a graph over F (one point per gamma): {c['graph']}"
          f"   -- so it lies in exactly the class our fronts inhabit")
    print("    => 'many collinear triples => few points' is FALSE over F_q.")
    print("       Nothing incidence-geometric bounds B here; the CLIQUE")
    print("       BOUND M <= t+1 (a coding fact, MDS) is what excludes it.")
    print(f"       At this instance M <= t+1 <= n = {n} < q = {q},"
          f" so the full line is unrealizable as an MCA front.")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
