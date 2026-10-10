"""o026jg -- a seed is a Taylor expansion of the certificate around an exact zero: the hole-square identity for the two orientations of a
quarter-turn pair and the (1+i)-adic Hasse expansion along a pair (framework section 117).

Setting: level n = 64, seven points, a quarter-turn pair (x, x') with x' = i x or -i x.  Write x' = -x w and F(w) = Phi(x, -x w, rest), a Laurent
polynomial in w with exponents in [-4, 4] (each point winds at most four times), coefficients c_e obtained by the 2n-point DFT over
w = zeta^m.  The four values at the hole square w in {1, -1, i, -i} are the antipodal configuration (exact factor by section 116), the
double point, and the two orientations of the quarter-turn pair (the two lifts of x').  With S_r = sum_{e = r mod 4} c_e:
  F(1) = S0+S1+S2+S3, F(-1) = S0-S1+S2-S3, F(-+i) = (S0 - S2) -+ i (S1 - S3).
Claims.
  (1) [P] the certificate is real, so a = S0 - S2 is real and b = S1 - S3 is i times a real b'; the two orientations are a + b' and a - b',
          G_+ + G_- = 2a, hence min(v(G_+), v(G_-)) <= v(a) + n: at most one orientation of a quarter-turn pair can be deeper than the
          lift-average a by more than one turn.  Checked by reconstruction on five pair expansions.
  (2) [T] tying pairs (the two same-class pairs of the section-110 orbit, and every pair of the deep tail) have v(a) = v(b') = 164 and the
          orientations at exactly v(a) + n = 228 and v(a) + 2n = 292; the non-tying pair (5, 37) has v(a) = v(b') = 196 and both orientations
          at v(a) + n/2 = 228; a generic configuration has 140 and both at 172 = v(a) + n/2.
  (3) [T] the Hasse expansion G = sum_j u^j h_j, u = w - 1 of depth n/2, h_j = sum_e C(e + 4, j) c_e (w^4 Phi has exponents 0..8 and w^4 = 1
          at w = +-i): the term depths v(u^j h_j) are the same for every lift of the orbit's class set and for the deep tail along a tying
          pair, (196, 196, 220, 252, 276, 320, 344, 376, 396) for j = 0..8: the orders 0 (the one-pair value, section 116) and 1 (the gradient)
          tie and the seed's depth is their cancellation; along the non-tying pair the order-1 term is the unique minimum and
          v(G) = n/2 + v(h_1) = 228 exactly.  Coefficient depths v(c_e) are symmetric in e.
  (4) [D] the seed bound is therefore a bound on v(a): the depth of the average of the certificate over the two orientations of one
          quarter-turn pair, the even part of Phi in that point; one orientation is then within a turn of it and the other within the margin
          that the pair's real structure allows.
Runtime: about 15 s.
"""
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n = 64
N2 = 2 * n
C = Cyc(n)


def expansion(ks, a, b):
    vals = []
    for m in range(N2):
        kk = list(ks)
        kk[b] = (ks[a] + n + m) % N2
        vals.append(C.G(kk))
    cs = {}
    for e in range(-4, 5):
        s = [0] * n
        for m in range(N2):
            s = C.add(s, C.mul(C.mono((-m * e) % N2), vals[m]))
        assert all(x % N2 == 0 for x in s)
        cs[e] = [x // N2 for x in s]
    tot = [0] * n
    for e in range(-4, 5):
        tot = C.add(tot, C.mul(C.mono((e * (ks[b] - ks[a] - n)) % N2), cs[e]))
    assert tot == C.G(list(ks)), "Laurent degree > 4?"
    return cs


def hole_square(ks, a, b):
    cs = expansion(ks, a, b)
    S = {r: [0] * n for r in range(4)}
    for e in range(-4, 5):
        S[e % 4] = C.add(S[e % 4], cs[e])
    A, B = C.sub(S[0], S[2]), C.sub(S[1], S[3])
    i = C.mono(n // 2)
    plus, minus = C.sub(A, C.mul(i, B)), C.add(A, C.mul(i, B))
    # reality: A real, i*B real  <=>  A and i B fixed by zeta -> zeta^-1
    shift = (ks[b] - ks[a] - n) % N2
    assert shift in (n // 2, 3 * n // 2)
    seed = plus if shift == 3 * n // 2 else minus      # w = -i  <=>  shift = 3n/2
    other = minus if shift == 3 * n // 2 else plus
    assert seed == C.G(list(ks))
    kk = list(ks)
    kk[b] = (kk[b] + n) % N2
    assert other == C.G(kk)
    assert C.add(seed, other) == C.scal(2, A)
    hs = []
    for j in range(9):
        h = [0] * n
        for e in range(-4, 5):
            h = C.add(h, C.scal(comb(e + 4, j), cs[e]))
        hs.append(h)
    u = C.sub(C.mono(shift), C.mono(0))
    tot, p = [0] * n, C.mono(0)
    for h in hs:
        tot = C.add(tot, C.mul(p, h))
        p = C.mul(p, u)
    assert tot == seed
    return C.val(A), C.val(B), C.val(seed), C.val(other), [C.val(h) + j * n // 2 for j, h in enumerate(hs)], [C.val(cs[e]) for e in range(-4, 5)]


if __name__ == "__main__":
    t0 = time.time()
    cases = {("orbit untied, tying pair", (1, 5, 9, 17, 33, 37, 49), 0, 4): (164, 164, 228, 292, [196, 196, 220, 252, 276, 320, 344, 376, 396]),
             ("orbit untied, non-tying pair", (1, 5, 9, 17, 33, 37, 49), 1, 5): (196, 196, 228, 228, [252, 228, 256, 276, 304, 352, 380, 400, 436]),
             ("orbit tied, tying pair", (1, 5, 9, 17, 33, 37, 113), 0, 4): (164, 164, 276, 228, [196, 196, 220, 252, 276, 320, 344, 376, 396]),
             ("deep tail", (1, 9, 17, 49, 69, 97, 101), 2, 3): (164, 164, 292, 228, [196, 196, 220, 252, 276, 320, 344, 376, 396]),
             ("generic", (1, 37, 85, 93, 113, 117, 121), 0, 4): (140, 140, 172, 172, None)}
    for (lab, ks, a, b), exp in cases.items():
        vA, vB, vs, vo, terms, ce = hole_square(ks, a, b)
        assert (vA, vB, vs, vo) == exp[:4], (lab, vA, vB, vs, vo)
        assert min(vs, vo) <= vA + n
        if exp[4] is not None:
            assert terms == exp[4], (lab, terms)
        assert ce == ce[::-1], (lab, ce)
        print(f"   {lab}: v(a) = {vA}, v(b) = {vB}, orientations {vs}, {vo}; term depths {terms} [{time.time() - t0:.0f} s]")
    print("(1)-(3) hole-square identity G_+ + G_- = 2a with min <= v(a) + n; tying pairs: orientations at v(a) + n and v(a) + 2n; "
          "non-tying and generic: both at v(a) + n/2; Hasse term depths universal along tying pairs")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
