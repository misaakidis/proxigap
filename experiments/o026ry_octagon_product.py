"""o026ry -- the universal product formula: the Pell matrices M(v) = J - v I with J^2 = 2 s commute, so the Pell recursion of o026ns is the
characteristic polynomial of the configuration evaluated at J, and the Pell coordinates (a, b) are the irrational and rational parts of
prod_i (sqrt(2 s) - v_i): on the cosine side prod (sqrt 2 - eta_i) with sqrt 2 = zeta_8 + zeta_8^-1 the octagon's cosine, on the sine side
prod (sqrt(-2) - y_i) with sqrt(-2) = zeta_8 - zeta_8^-1 its sine; each factor is a product of two chords from the point to octagon vertices
and has valuation exactly 2 on each side, so the leading term of the Lucas order is 4N and the radii are the valuations of the weights built
from the resultants e_1, e_2, e_3 and the cancellation between the two octagon directions.  Also: intervals of consecutive chiral points have
no overshoot, an interval with five antipodal pairs is alive (a caveat to section 234), and the canonical four-harmonic stack at 128 and the
orbit's tower produce no accident (framework section 238).

Setting.  Level 64 for the exact check (Z[zeta_128], v(2) = 64); Pell recursion (a, b) <- (b - v a, 2 s a - v b) from (0, 1); e_1, e_2, e_3
accumulated as in o026ns.pell; Q = Psi / y_2 and the depth as in o026rn; exponents of intervals 1, 5, 9, ... .

Claims.
  (1) [P] (a, b) = parts of prod (J - v_i) (0, 1)^T with J = [[0, 1], [2 s, 0]]; since the M(v) are polynomials in J they commute, the product
          is sum_r (-1)^r e_r J^(N - r) and J^2 = 2 s I, so b + sqrt(2 s) a = prod_i (sqrt(2 s) - v_i).  [T] exact in Z[zeta_128] on the orbit and
          on three random chiral seven-sets, for both sides.
  (2) [P] chords: sqrt 2 - eta = (zeta_8 - x)(zeta_8 x - 1) / (zeta_8 x) and sqrt(-2) - y = (zeta_8 - x)(zeta_8 x + 1) / (zeta_8 x); for a
          chiral point the four chords have valuation one each, so v(prod (sqrt 2 - eta_i)) = v(prod (sqrt(-2) - y_i)) = 2 N.  [T] on the same
          sets.
  (3) [T] intervals {1, 5, ..., 1 + 4 (L - 1)} at level 64 for odd L from 5 to 27: depth = Lucas order on every one (no overshoot for the complete
          wave read at its edge); L = 29, 31 are exact zeros.  The interval of length 21 contains five antipodal pairs at level 64 and is alive
          with depth 18: the order law of section 234 (pairs - 1) is a seven-point phenomenon with random complements, not a general law.
  (4) [T] the canonical stack at level 128, {1, 17, ..., 113} u {5, 37, 69, 101} u {9, 73} u {13} (j = m mod 2^(m+2)), with 32 of the 128 sign
          patterns on the 16-gon half: depth = Lucas order throughout (plain reading 32 = two turns); the orbit's tower (two of its level-128
          lifts, lifted again to 256 on the arc, 32 readings at 128): depth = Lucas order throughout.  The naive dyadic extension of the orbit
          does not resonate at 128.
  (5) [D] the universal formula: depth(S, n) = 4N + a(S) + b(S) + delta(S, n), the first term the chords to the octagon, the radii the valuations
          of the first harmonics' resultants and the cancellation between the two octagon directions, delta the resonance term, zero off the
          resonant family and at most half a turn on it [C].
Runtime: about 2 min.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026rn_octave_ring import coords, pmul, ptilde, v2  # noqa: E402

n = 64
C = Cyc(n)


def d_tower(P, k):
    vals = [w + 2 ** k * v2(abs(x)) for w, x in enumerate(coords(P, k)) if x]
    return min(vals) if vals else None


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def pell(vals, s):
    a, b = C.scal(0, C.mono(0)), C.mono(0)
    for v in vals:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2 * s, a), C.mul(v, b))
    return a, b


def claims_1_2():
    z8 = C.mono(n // 4)
    r2 = C.add(z8, C.mono(-n // 4))  # sqrt 2
    rm2 = C.sub(z8, C.mono(-n // 4))  # sqrt(-2)
    assert C.mul(r2, r2) == C.scal(2, C.mono(0)) and C.mul(rm2, rm2) == C.scal(-2, C.mono(0))
    rng = random.Random(238)
    sets = [[1, 5, 9, 17, 33, 37, 49]] + [sorted(rng.sample(range(1, 2 * n, 4), 7)) for _ in range(3)]
    for ks in sets:
        eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
        y = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
        for vals, s, root in ((eta, 1, r2), (y, -1, rm2)):
            a, b = pell(vals, s)
            prod = C.mono(0)
            for v in vals:
                prod = C.mul(prod, C.sub(root, v))
            assert C.add(b, C.mul(root, a)) == prod, (ks, s)  # (1)
            assert C.val(prod) == 2 * len(ks), (ks, s, C.val(prod))  # (2)
        for k in ks:  # chord forms
            x = C.mono(k)
            lhs = C.sub(r2, eta[ks.index(k)])
            rhs = C.mul(C.mul(C.sub(z8, x), C.sub(C.mul(z8, x), C.mono(0))), C.mono(-(n // 4) - k))
            assert lhs == rhs
    return len(sets)


def claim_3():
    out = {}
    for L in range(5, 32, 2):
        ks = [1 + 4 * i for i in range(L)]
        Q = pmul([-2, 1], ptilde(ks))
        d = d_tower(Q, 3)
        j = next(e for e, q in enumerate(Q) if q % 2)
        out[L] = (j, d)
    assert all(out[L][0] == out[L][1] for L in range(5, 28, 2)) and out[29][1] is None and out[31][1] is None, out
    pairs21 = sum(1 for a, b in itertools.combinations([1 + 4 * i for i in range(21)], 2) if (a - b) % 128 == 64)
    assert pairs21 == 5 and out[21] == (18, 18)
    return out


def claim_4():
    g16 = [1 + 16 * i for i in range(8)]
    rest = [5 + 32 * i for i in range(4)] + [9, 73, 13]
    dev = 0
    for bits in list(itertools.product((0, 1), repeat=7))[::4]:
        ks = sorted([g16[0]] + [(x + 128 * b) if b else x for x, b in zip(g16[1:], bits)] + rest)
        assert live(ks, 128)
        Q = pmul([-2, 1], ptilde(ks))
        d = d_tower(Q, 4)
        dev += d != next(e for e, q in enumerate(Q) if q % 2)
    base = [1, 5, 9, 17, 33, 37, 49]
    dev2 = 0
    for lift in ([17, 33, 37, 49], [17, 33, 37, 113]):
        ks0 = base[:3] + lift
        arc = [x for x in ks0 if x % 16 == 1]
        for bits in itertools.product((0, 1), repeat=len(arc)):
            up = [p for p, b in zip(arc, bits) if b]
            ks = sorted((x + 128 if x in up else x) for x in ks0)
            Q = pmul([-2, 1], ptilde(ks))
            d = d_tower(Q, 4)
            dev2 += d != next(e for e, q in enumerate(Q) if q % 2)
    assert dev == 0 and dev2 == 0, (dev, dev2)
    return dev, dev2


if __name__ == "__main__":
    t0 = time.time()
    s = claims_1_2()
    iv = claim_3()
    d4 = claim_4()
    print(f"(1)(2) product formula and chord valuations exact on {s} sets; (3) intervals (j, d): {iv}; (4) deviations in the level-128 stack and the orbit tower: {d4}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
