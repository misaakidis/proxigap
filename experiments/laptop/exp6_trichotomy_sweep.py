#!/usr/bin/env python3
r"""EXP6 (laptop): the TRICHOTOMY census -- classify every MCA-bad slope of
every tested line as Tangent / Periodic / Residual, across the full radius
sweep, at accident and control fields.

THE CONJECTURE UNDER TEST (notes/MECHANISMS_NOT_PIGEONHOLE Sec 3): every
MCA-bad slope of every received line admits a witness that is
  (T) a tangent witness: the pair (f1,f2) is column-delta-close and the
      slope is one of the <= floor(delta n) explicit ratios -e1j/e2j
      (Cho26 Thm 10.1 -- PROVEN below half the distance, tested above);
  (P) fold-periodic: the witness support is a union of complete mu_g
      fibres, g >= 2 -- descends along x -> x^g (Cho26 Thm 9.4) and
      telescopes to a bounded base;
  (R) residual: neither -- the class that must be tied to the finite
      accident spectrum (empty at control fields for the strong form).

MEASUREMENTS per (field, line, agreement threshold a):
  #MCA-bad, #CA-bad, #tangent-classified, #periodic-classified, #residual.
CHECKS:
  (i)  Thm 10.1 EXACTNESS: for 2*(n-a) <= n-k, (MCA-bad minus CA-bad)
       must be inside the tangent set -- zero violations expected (their
       theorem); first violation radius = the band edge, located exactly.
  (ii) FORK-R: residual counts at accident fields (97, 113) vs the control
       (257).  Strong trichotomy: residual = 0 at 257 for every line and
       every a.  Any nonzero control residual kills the strong form and
       measures the correction term the architecture needs.
  (iii) FORK-BAND: the first NEW bad slopes past the band edge -- periodic
       (comb-side, CAT) or residual?  'Band = coset layer' predicts P.

Line families: skeleton pencils, fibre-constant pencils (both exponents
even), random lines, planted-noise lines, simple-pole lines.

Runtime: ~5-15 min per field at n=16, k=2.  --smoke: q=17, n=8.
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


def cell(q, n):
    w = pow(primitive_root(q), (q - 1) // n, q)
    dom = np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % q
          ).astype(np.int16)
    return dom, CW


def scale(A, n):
    S = set(A)
    return len([t for t in range(n) if {(s + t) % n for s in S} == S])


def poly_on(CW, f, A):
    return bool(((CW[:, A] == f[A].astype(np.int16)[None, :])
                 .all(axis=1)).any())


def pair_close_data(f1, f2, CW, q, a):
    """Best column-pair agreement and, if >= a, the tangent slope set."""
    ag1 = (CW == f1.astype(np.int16)[None, :]).sum(axis=1)
    ag2 = (CW == f2.astype(np.int16)[None, :]).sum(axis=1)
    r1 = np.nonzero(ag1 >= a)[0]
    r2 = np.nonzero(ag2 >= a)[0]
    best, tang = 0, set()
    for i in r1:
        A1 = CW[i] == f1.astype(np.int16)
        for j in r2:
            inter = int((A1 & (CW[j] == f2.astype(np.int16))).sum())
            if inter > best:
                best = inter
            if inter >= a:
                E = np.nonzero(~(A1 & (CW[j] == f2.astype(np.int16))))[0]
                e1 = (f1 - CW[i].astype(np.int64)) % q
                e2 = (f2 - CW[j].astype(np.int64)) % q
                for jj in E:
                    if e2[jj] % q:
                        tang.add(int((-e1[jj] * pow(int(e2[jj]), q - 2, q))
                                     % q))
    return best, tang


def census_line(f1, f2, dom, CW, q, k, a):
    """Classify all bad slopes at threshold a."""
    n = len(dom)
    best, tang = pair_close_data(f1, f2, CW, q, a)
    pair_close = best >= a
    mca, ca, cls = [], [], {}
    for g in range(q):
        point = ((f1 + g * f2) % q).astype(np.int16)
        ag = (CW == point[None, :]).sum(axis=1)
        rows = np.nonzero(ag >= a)[0]
        if len(rows) == 0:
            continue
        isbad, wits = False, []
        for r_ in rows:
            A = np.nonzero(CW[r_] == point)[0]
            if not (poly_on(CW, f1, A) and poly_on(CW, f2, A)):
                isbad = True
                wits.append(tuple(A.tolist()))
        if not isbad:
            continue
        mca.append(g)
        if not pair_close:
            ca.append(g)
        scs = [scale(A, n) for A in wits]
        if pair_close and g in tang:
            cls[g] = "T"
        elif max(scs) >= 2:
            cls[g] = "P"
        else:
            cls[g] = "R"
    return mca, ca, cls, pair_close


def main():
    n, k = (8, 2) if SMOKE else (16, 2)
    fields = [17] if SMOKE else [97, 113, 257]
    rng = np.random.default_rng(11)
    for q in fields:
        if (q - 1) % n != 0:
            continue
        dom, CW = cell(q, n)

        def mono(a_):
            return np.array([pow(int(x), a_, q) for x in dom],
                            dtype=np.int64)

        lines = [("skel(9,4)" if not SMOKE else "skel(5,3)",
                  mono(9 if not SMOKE else 5), mono(4 if not SMOKE else 3)),
                 ("skel(13,4)" if not SMOKE else "skel(6,3)",
                  mono(13 if not SMOKE else 6), mono(4 if not SMOKE else 3)),
                 ("fibre(10,6)" if not SMOKE else "fibre(6,4)",
                  mono(10 if not SMOKE else 6), mono(6 if not SMOKE else 4))]
        for i in range(2):
            lines.append((f"random#{i}",
                          rng.integers(0, q, n).astype(np.int64),
                          rng.integers(0, q, n).astype(np.int64)))
        alpha = int(rng.integers(1, q))
        while alpha in set(dom.tolist()):
            alpha = int(rng.integers(1, q))
        inv = np.array([pow(int((x - alpha) % q), q - 2, q) for x in dom],
                       dtype=np.int64)
        U = (mono(k + 4) + 3 * mono(k + 2)) % q
        lines.append(("pole(fibreword)", (U * inv) % q, (q - inv) % q))

        half_edge = (n + k + 1) // 2   # a >= this <=> 2r <= n-k (Thm 10.1)
        a_list = list(range(k + 2, n))
        print("=" * 110)
        print(f"q={q}, n={n}, k={k}: trichotomy census"
              f" (Thm 10.1 regime: a >= {half_edge})")
        print("=" * 110)
        hdr = (f"    {'line':>16} {'a':>3} {'#MCA':>5} {'#CA':>5}"
               f" {'T':>4} {'P':>4} {'R':>4} {'thm10.1 ok':>11}")
        print(hdr)
        viols = []
        for nm, f1, f2 in lines:
            for a in a_list:
                mca, ca, cls, pc = census_line(f1, f2, dom, CW, q, k, a)
                if not mca:
                    continue
                T = sum(1 for v in cls.values() if v == "T")
                P = sum(1 for v in cls.values() if v == "P")
                R = sum(1 for v in cls.values() if v == "R")
                ok = "-"
                if a >= half_edge:
                    extra = [g for g in mca if g not in ca and
                             cls.get(g) != "T"]
                    ok = str(len(extra) == 0)
                    if extra:
                        viols.append((q, nm, a, extra[:5]))
                print(f"    {nm:>16} {a:>3} {len(mca):>5} {len(ca):>5}"
                      f" {T:>4} {P:>4} {R:>4} {ok:>11}")
        print(f"\n  Thm 10.1 violations in its proven regime: {len(viols)}"
              f" (must be 0)  {viols[:3] if viols else ''}")
        print("  FORK-R: residual column R at q=257 (control) -- all zero"
              " => strong trichotomy survives; nonzero => correction term"
              " measured.")
        print("  FORK-BAND: at the first a below the Thm 10.1 edge, are"
              " the new bad slopes P (coset layer) or R?")


if __name__ == "__main__":
    main()
