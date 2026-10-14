"""o026sm -- the carry polynomial of the level polynomial for the primes 2, 3, 5: the second l-adic digit of Phi_(l h)(1 + pi), h = l^k, has
a universal support independent of k, the l-gon rotations at the fractions j/(l - 1) of a turn (j = 0..l-2) with coefficients C(l, j+1)/l,
and the l^2-gon rotations at (l - 2)/(l - 1) + u/(l (l - 1)) (u = 1..l-1); a carry can cancel a raw digit only where its coefficient is -1 mod l,
and the gain is then l^(k-1) = h/l pi-units, 1/(l (l - 1)) of a turn, which for l = 2 is the half turn (the square) and for l = 3 the sixth
(the 9-gon), correcting the prediction "1/l of a turn" of the places note section 19; the 3-adic rigid family produces no turn (framework section 251, places note section 20).

Setting.  pi = t - 1, t = zeta_(l h), v(pi) = 1, v(l) = (l - 1) h = one turn; Phi_(l h)(1 + pi) = pi^((l-1) h) + l S(pi) with S the carry polynomial.

Claims.
  (1) [P] Phi_(l h)(1 + pi) = pi^((l-1)h) mod l (Eisenstein: all lower coefficients divisible by l), for l = 2 (k = 2..5), 3 (k = 1..3), 5 (k = 1, 2).
  (2) [T]/[P] the support of S mod l in fractions of a turn: l = 2: {0, 1/2}; l = 3: {0, 1/2, 2/3, 5/6}; l = 5: {0, 1/4, 1/2, 3/4, 4/5, 17/20, 9/10,
          19/20}; the same at every k tested; the values at the multiples of h are C(l, j+1)/l mod l (hockey stick over Lucas), the values at the
          fine positions are 1 (l = 2), 2, 2 (l = 3), 4, 3, 3, 4 (l = 5).
  (3) [P] cancellation: raw + c t^s raw cancels its leading term iff c = -1 mod l, and the gain is v((1+pi)^s - 1) = l^(v_l(s)); at the fine
          positions s = u h/l the coefficient is -1 for u = 1 (l = 2), u = 1, 2 (l = 3), u = 1, 4 (l = 5), with gain h/l; at the l-gon positions the
          coefficient C(l, j+1)/l = (-1)^j/(j+1) mod l is -1 only for l = 2 (j = 0, the alias constant).  So the corrected prediction: the partial
          alignment is worth at most h/l = turn/(l (l - 1)), and the alias-constant cancellation that produces the second turn of the rigid
          fold at l = 2 has no analogue at odd l.
  (4) [T] l = 3, h = 9 (conductor 27, turn 18): the 3-adic records of all 729 sections of V = [0, 9) minus the 3-torsion {0, 3, 6}, every layer,
          have content 0 with maximal valuation 6 (a third of a turn); so do all 2187 sections of [0, 9) minus {0, 3} and minus {0, 1} (max 6 and 2):
          the 3-adic rigid family produces no turn at all, as (3) predicts.
Runtime: about 10 s.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from sympy import Poly, ZZ, cyclotomic_poly, expand, symbols  # noqa: E402

X = symbols("x")


def vl(n, l):
    n, v = abs(n), 0
    while n and n % l == 0:
        n //= l
        v += 1
    return v


def carry(l, k):
    h = l ** k
    c = Poly(expand(cyclotomic_poly(l * h, X + 1)), X, domain=ZZ).all_coeffs()[::-1]
    deg = (l - 1) * h
    assert c[deg] == 1 and all(ci % l == 0 for ci in c[:deg])  # (1)
    return h, deg, {m: (ci // l) % l for m, ci in enumerate(c[:deg]) if (ci // l) % l}


def run():
    t0 = time.time()
    expect = {2: {0: 1, "half": 1}, 3: None, 5: None}
    for l, ks in ((2, (2, 3, 4, 5)), (3, (1, 2, 3)), (5, (1, 2))):
        for k in ks:
            h, deg, S = carry(l, k)
            coarse = {j * h: S.get(j * h) for j in range(l - 1)}
            fine = {(l - 2) * h + u * h // l: S.get((l - 2) * h + u * h // l) for u in range(1, l)}
            assert set(S) == set(coarse) | set(fine), (l, k, sorted(S))  # (2) support
            from math import comb
            assert all(coarse[j * h] == (comb(l, j + 1) // l) % l for j in range(l - 1)), (l, k, coarse)
            if l == 2:
                assert fine == {h // 2: 1}
            if l == 3:
                assert [fine[(l - 2) * h + u * h // l] for u in (1, 2)] == [2, 2]
            if l == 5:
                assert [fine[(l - 2) * h + u * h // l] for u in (1, 2, 3, 4)] == [4, 3, 3, 4]
            # (3) which positions can cancel: coefficient -1 mod l
            cancel = sorted(m for m, c in S.items() if c == l - 1)
            gains = sorted({l ** vl(m, l) for m in cancel if m})
            if l == 2:
                assert cancel == [0, h // 2] and gains == [h // 2]
            if l == 3:
                assert cancel == [(l - 2) * h + h // 3, (l - 2) * h + 2 * h // 3] and gains == [h // 3]
            if l == 5:
                assert cancel == [(l - 2) * h + h // 5, (l - 2) * h + 4 * h // 5] and gains == [h // 5]
            print(f"l={l} k={k}: carry support (fractions of a turn) {[round(m / deg, 3) for m in sorted(S)]}, cancelling positions {cancel}, gain h/l = {h // l}")
    # (4) l = 3 census at h = 9
    import itertools
    import numpy as np
    from math import comb
    h, l = 9, 3
    N = l * h
    B = [[comb(i, j) for j in range(2 * h)] for i in range(2 * h)]

    def records3(T):
        E = [np.zeros(N, dtype=object)]
        E[0][0] = 1
        for a in T:
            new = [e.copy() for e in E] + [np.zeros(N, dtype=object)]
            for j in range(len(E)):
                new[j + 1] = new[j + 1] + np.roll(E[j], a)
            E = new
        return E

    def val3(vec):
        red = [int(vec[m]) for m in range(2 * h)]
        for m in range(h):
            c = int(vec[2 * h + m])
            red[h + m] -= c
            red[m] -= c
        best = None
        for m in range(2 * h):
            c = sum(red[i] * B[i][m] for i in range(m, 2 * h))
            if c:
                v = m + 2 * h * vl(c, l)
                best = v if best is None else min(best, v)
        return best, min((vl(c, l) for c in red if c), default=None)

    out = {}
    for W in ((0, 3, 6), (0, 3), (0, 1)):
        V = [v for v in range(h) if v not in W]
        maxv, maxr = 0, 0
        for bits in itertools.product((0, 1, 2), repeat=len(V)):
            T = [v + h * b for v, b in zip(V, bits)]
            E = records3(T)
            for j in range(1, len(T)):
                v, r = val3(E[j])
                maxv, maxr = max(maxv, v), max(maxr, r)
        out[W] = (maxv, maxr)
    assert out == {(0, 3, 6): (6, 0), (0, 3): (6, 0), (0, 1): (2, 0)}, out  # (4)
    print(f"(4) l = 3, h = 9: maximal valuations and contents over all sections {out} (turn 18)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
