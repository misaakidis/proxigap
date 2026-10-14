"""o026se -- the certificate as a Coleman system: the fold of the certificate is Coleman's norm operator, the depth at level 2n of Q is the
depth at level n of its norm F Q, the norm preserves the reduction mod 2 (so the Lucas order is invariant along the tower), and the depth at
level 8 2^k is the 2-adic valuation of the constant term of the k-th iterated norm (places note section 3).

Setting.  Level n = 8 2^k, c_n = 2 cos(4 pi / n), fold c -> c^2 - 2 (the Chebyshev form of [2] on the formal multiplicative group, c = x + 1/x),
c_(2n)^2 - 2 = c_n with conjugate -c_(2n) over Q(c_n).  Coleman norm in the c-coordinate: (F Q)(c^2 - 2) = Q(c) Q(-c), i.e. with Q = Q_e(c^2) +
c Q_o(c^2), (F Q)(y) = Q_e(y + 2)^2 - (y + 2) Q_o(y + 2)^2.  Q = (c - 2) P~ from o026rn; depth d_n(Q) = d_tower(Q, k) in c_n-units.

Claims.
  (1) [P] d_(2n)(Q) = d_n(F Q): the relative norm of Q(c_(2n)) to Q(c_n) is (F Q)(c_n), and in a totally ramified quadratic step valuations in
          the two uniformisers agree.  [T] on the orbit, its lift and three random live sets, for (n, 2n) = (32, 64), (64, 128).
  (2) [P] F Q = Q mod 2 as polynomials: Q(c) Q(-c) = Q(c)^2 = Q^(2)(c^2) mod 2 and c^2 = y mod 2, with Q^(2) = Q over F_2.  So the Lucas order
          ord(Q mod 2) is the same at every level of the tower.  [T] on the same sets.
  (3) [P] d_(8 2^k)(Q) = v2((F^k Q)(0)) = v2 Res(phi^k, Q): the constant term of the k-th norm is the absolute norm of Q(c_n).  [T] k = 2 (level 32) on the sets live there; higher iterated norms have degree 2^k deg Q with coefficients of thousands of bits and are too slow for the gate.
  (4) [P] radix law of section 226 in one line: the octave-chord basis beta_w = prod phi^i(c)^(w_i), w < 2^k, has v(beta_w) = w, distinct
          valuations in a totally ramified extension of degree 2^k, so the ultrametric inequality gives v(sum a_w beta_w) = min (w + 2^k v2(a_w))
          with no ties.  No computation.
Runtime: under a minute (exponents below 128; no seven-set with exponents 1 mod 4 is live at level 16).
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rn_octave_ring import padd, pmul, ptilde, v2  # noqa: E402
from o026sb_orbit_formula import d_tower, live, norm  # noqa: E402


def shift(P, a):
    """P(y + a) by Horner."""
    out = []
    for q in reversed(P):
        out = padd(pmul(out, [a, 1]), [q]) if out else [q]
    return out


def coleman(Q):
    Qe, Qo = shift(Q[0::2], 2), shift(Q[1::2], 2)
    return padd(pmul(Qe, Qe), [-x for x in pmul([2, 1], pmul(Qo, Qo))])


def trim(P):
    P = list(P)
    while P and P[-1] == 0:
        P.pop()
    return P


def lucas(P):
    return next(e for e, q in enumerate(P) if q % 2)


def run():
    t0 = time.time()
    rng = random.Random(2026)
    sets = [[1, 5, 9, 17, 33, 37, 49], [5, 9, 17, 37, 65, 97, 113]]
    while len(sets) < 5:
        ks = sorted(rng.sample(range(1, 128, 4), 7))
        if live(ks, 64):
            sets.append(ks)
    checks = 0
    for ks in sets:
        Q = trim(pmul([-2, 1], ptilde(ks)))
        F = trim(coleman(Q))
        assert [x % 2 for x in F] == [x % 2 for x in Q] + [0] * (len(F) - len(Q)) if len(F) >= len(Q) else all(x % 2 == 0 for x in Q[len(F):])  # (2)
        assert lucas(F) == lucas(Q)
        for k in (2, 3):
            assert d_tower(Q, k + 1) == d_tower(F, k), (ks, k)  # (1)
            checks += 1
        if live(ks, 32):  # the orbit and its lift are dead at level 32 (1 and 33 are antipodal there)
            P = trim(coleman(F))  # F^2 Q
            assert v2(abs(P[0])) == d_tower(Q, 2) == v2(abs(norm(Q, 2))), ks  # (3) at k = 2 (level 32)
            checks += 1
    print(f"{len(sets)} sets, {checks} exact checks: depth(2n, Q) = depth(n, F Q), F Q = Q mod 2, depth(8 2^k, Q) = v2 (F^k Q)(0) = v2 Res(phi^k, Q)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
