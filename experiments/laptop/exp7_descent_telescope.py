#!/usr/bin/env python3
r"""EXP7 (laptop): the DESCENT TELESCOPE -- is level-n badness exactly
level-(n/2) badness pulled back along the fold, plus a bounded residual?

THE RUNGS (dimension halves with the domain, as in FRI folding and Cho26
Thm 9.4: a fibre-constant line for RS[F, mu_n, k] descends to a line for
RS[F, mu_{n/2}, ceil(k/2)]):
    rung A: top (n=32, k=2)  <->  bottom (n=16, k=1, constants code);
    rung B: top (n=16, k=2)  <->  bottom (n=8,  k=1).
[First draft of this script paired k=2 at both levels and the bijection
column came out empty -- that WAS the bug, not the theorem: the fold
halves the degree too.  Kept as a cautionary note.]

MEASUREMENT per rung, per field, per matched thresholds a_top = 2 a_bot,
for pullback lines (f o sq, g o sq) of level-bottom words (f, g):
  (i)  Thm 9.4 bijection check, EXACT: {slopes with a fibre-union witness
       at top} == {bad slopes at bottom} as subsets of F_q;
  (ii) residual-at-top: bad slopes with NO fibre-union witness;
       residual-at-bottom likewise (against the bottom's own fold).
FORK-T: bijection True everywhere AND residuals stable in q and level
=> the telescope closes: level badness = base badness + bounded leak,
which is the induction step of the no-pigeonhole architecture (Open
Problem 9.11 on 2-power domains).  A residual growing with q kills it
and its witnesses become the primary objects.

Runtime: ~5-15 min (three fields).  --smoke: q=97, rung B only.
"""
import sys

import numpy as np

SMOKE = "--smoke" in sys.argv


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


def cell(q, n, k):
    w = pow(primitive_root(q), (q - 1) // n, q)
    dom = np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)
    if k == 2:
        c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % q
              ).astype(np.int16)
    elif k == 1:
        CW = (np.arange(q).reshape(-1, 1)
              * np.ones(n, dtype=np.int64)[None, :] % q).astype(np.int16)
    else:
        raise ValueError
    return dom, CW


def poly_on(CW, f, A):
    return bool(((CW[:, A] == f[A].astype(np.int16)[None, :])
                 .all(axis=1)).any())


def is_fibre_union(A, n):
    S = set(A)
    return all(((c + n // 2) % n) in S for c in S)


def bad_slopes_classified(f1, f2, dom, CW, q, a, check_fibre):
    n = len(dom)
    bad, fbad = set(), set()
    for g in range(q):
        point = ((f1 + g * f2) % q).astype(np.int16)
        ag = (CW == point[None, :]).sum(axis=1)
        rows = np.nonzero(ag >= a)[0]
        isbad, hasfib = False, False
        for r_ in rows:
            A = np.nonzero(CW[r_] == point)[0]
            if poly_on(CW, f1, A) and poly_on(CW, f2, A):
                continue
            isbad = True
            if check_fibre and is_fibre_union(A, n):
                hasfib = True
        if isbad:
            bad.add(g)
            if hasfib:
                fbad.add(g)
    return bad, fbad


def main():
    fields = [97] if SMOKE else [97, 193, 257]
    rungs = [(16, 8)] if SMOKE else [(32, 16), (16, 8)]
    rng = np.random.default_rng(13)
    print("=" * 110)
    print("DESCENT TELESCOPE: top (n, k=2) vs bottom (n/2, k=1) --"
          " Thm 9.4 bijection + residual accounting")
    print("=" * 110)
    hdr = (f"    {'q':>5} {'rung':>9} {'bottom line':>14} {'a_bot':>6}"
           f" {'a_top':>6} {'bad_bot':>8} {'fib_top':>8} {'bijection':>10}"
           f" {'bad_top':>8} {'res_top':>8} {'res_bot':>8}")
    print(hdr)
    for q in fields:
        for ntop, nbot in rungs:
            if (q - 1) % ntop != 0:
                print(f"    [skip q={q}, n={ntop}: no mu_{ntop}]")
                continue
            domt, CWt = cell(q, ntop, 2)
            domb, CWb = cell(q, nbot, 1)
            sq_idx = np.array([np.nonzero(domb == (x * x) % q)[0][0]
                               for x in domt])

            def monob(a_):
                return np.array([pow(int(x), a_, q) for x in domb],
                                dtype=np.int64)

            blines = [("mono(3,1)", monob(3), monob(1)),
                      ("mono(5,2)", monob(5), monob(2)),
                      ("random#0",
                       rng.integers(0, q, nbot).astype(np.int64),
                       rng.integers(0, q, nbot).astype(np.int64))]
            for nm, fb, gb in blines:
                ft, gt = fb[sq_idx], gb[sq_idx]
                for abot in ((3, 4) if nbot == 8 else (5, 6)):
                    atop = 2 * abot
                    bbot, fbbot = bad_slopes_classified(
                        fb, gb, domb, CWb, q, abot, True)
                    btop, fbtop = bad_slopes_classified(
                        ft, gt, domt, CWt, q, atop, True)
                    bij = fbtop == bbot
                    print(f"    {q:>5} {f'{ntop}->{nbot}':>9} {nm:>14}"
                          f" {abot:>6} {atop:>6} {len(bbot):>8}"
                          f" {len(fbtop):>8} {str(bij):>10}"
                          f" {len(btop):>8} {len(btop - fbtop):>8}"
                          f" {len(bbot - fbbot):>8}")
    print("\n  FORK-T: bijection all True + residuals flat in q and rung"
          " => telescope closes (the induction step of the")
    print("  no-pigeonhole architecture).  Growing residual => leak;"
          " its witnesses are the next objects to inspect.")


if __name__ == "__main__":
    main()
