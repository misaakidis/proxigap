#!/usr/bin/env python3
r"""THE SLOPE-PACKING LEMMA -- numerical verification.

LEMMA (proved in notes/PRIZE_ATTEMPT_20260814.md Sec 2).  C = RS[F,dom,k],
|dom| = n, pair (f1,f2), threshold a >= k+1, and
    m2 := max_{g in C} |Agree(f2, g)|   (>= k always).
If a^2 > m2*n, then the number B of MCA-bad slopes at threshold a satisfies
    B <= max( n/a,  a*n / (a^2 - m2*n) ).
Proof mechanism: for bad gamma != gamma' with witnesses A, A', on the
intersection A cap A' we have (gamma-gamma') f2 = c_gamma - c_gamma', i.e.
f2 agrees with a CODEWORD on A cap A', so |A cap A'| <= m2; the classical
Johnson double count (sum deg >= Ba; sum C(deg,2) <= C(B,2) m2; convexity)
gives the bound.  The hypothesis a^2 > m2 n is EXACTLY the Johnson boundary
relative to f2's own agreement: the lemma covers the Johnson interior and
dies at the band edge -- which is the honest wall.

VERIFICATION at (n=16, k=2), fields 97, 113, 257: for every tested line and
every threshold a where the hypothesis holds, the measured exact bad-slope
count must respect the bound.  Also reports the hypothesis regime per (line,
a): PACK (m2 < a^2/n, lemma applies), MID (a^2/n <= m2 < a, open band
interior), NEAR (m2 >= a, near-codeword/tangent case -> Thm 10.1 territory).
"""
import numpy as np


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


def maxagree(CW, f):
    return int((CW == f.astype(np.int16)[None, :]).sum(axis=1).max())


def poly_on(CW, f, A):
    return bool(((CW[:, A] == f[A].astype(np.int16)[None, :])
                 .all(axis=1)).any())


def bad_count(f1, f2, dom, CW, q, a):
    B = 0
    for g in range(q):
        point = ((f1 + g * f2) % q).astype(np.int16)
        ag = (CW == point[None, :]).sum(axis=1)
        for r_ in np.nonzero(ag >= a)[0]:
            A = np.nonzero(CW[r_] == point)[0]
            if not (poly_on(CW, f1, A) and poly_on(CW, f2, A)):
                B += 1
                break
    return B


def main():
    n, k = 16, 2
    rng = np.random.default_rng(23)
    print("=" * 108)
    print(f"SLOPE-PACKING LEMMA check at n={n}, k={k}:"
          f"  B <= max(n/a, a n/(a^2 - m2 n))  whenever a^2 > m2 n")
    print("=" * 108)
    hdr = (f"    {'q':>4} {'line':>14} {'a':>3} {'m2':>4} {'regime':>7}"
           f" {'B measured':>11} {'bound':>8} {'ok':>4}")
    print(hdr)
    viol = 0
    for q in (97, 113, 257):
        dom, CW = cell(q, n)

        def mono(a_):
            return np.array([pow(int(x), a_, q) for x in dom],
                            dtype=np.int64)

        lines = [("skel(9,4)", mono(9), mono(4)),
                 ("skel(13,4)", mono(13), mono(4)),
                 ("fibre(10,6)", mono(10), mono(6)),
                 ("random#0", rng.integers(0, q, n).astype(np.int64),
                  rng.integers(0, q, n).astype(np.int64)),
                 ("random#1", rng.integers(0, q, n).astype(np.int64),
                  rng.integers(0, q, n).astype(np.int64))]
        for nm, f1, f2 in lines:
            m2 = maxagree(CW, f2)
            for a in range(k + 2, n):
                if a * a > m2 * n:
                    regime = "PACK"
                    bound = max(n / a, a * n / (a * a - m2 * n))
                elif m2 >= a:
                    regime = "NEAR"
                    bound = None
                else:
                    regime = "MID"
                    bound = None
                B = bad_count(f1, f2, dom, CW, q, a)
                if regime != "PACK" and B == 0:
                    continue                      # keep output readable
                ok = "-"
                if regime == "PACK":
                    ok = str(B <= bound)
                    if B > bound:
                        viol += 1
                bstr = f"{bound:8.2f}" if bound is not None else "     -  "
                print(f"    {q:>4} {nm:>14} {a:>3} {m2:>4} {regime:>7}"
                      f" {B:>11} {bstr} {ok:>4}")
    print(f"\n  violations of the lemma in its regime: {viol}  (must be 0)")
    print("  regime map: PACK = lemma applies (Johnson interior wrt m2);"
          " MID = the open band's interior; NEAR = near-codeword,")
    print("  Thm 10.1 tangent territory.  The lemma's hypothesis dying at"
          " a^2 = m2 n IS the band edge -- the honest wall.")


if __name__ == "__main__":
    main()
