"""o026ms -- the square-wave law of the five-point Pell coordinate, the factor of the certificate's seed square (framework section 186).

Setting (sections 156, 184).  Carry-free model F_2[[pi]], x = 1 + pi.  For five chiral points q1 = e1 e4 + e5 = (prod eta)(e1 p + 1), p = sum 1/eta;
the seed square of section 184 is C = delta^2 (xbar_a xbar_b eta_a eta_b)^2 q1^(5)(folded set)^2, so its depth is governed by
d = ord(e1 p + 1) = ord q1 - ord prod(eta) of the folded five-point set.

Claims.
  (1) [T] q1 of five points has accidents of its own (unlike the five-point certificate, section 155): d ranges from 16 up to 76, 108 and 136 at levels 64, 128 and 256,
          and the naive term (the most distant pairs) never decides, since five points split at the lowest free bit as 1 + 4 or 2 + 3 and give an
          even number (4 or 6) of most distant pairs, which cancel in F_2.
  (2) [T] the five-point Pell law:  d <= B, where B is the largest of 2^b over pairs at 2-adic depth b and of 2^b + 3 * 2^a - 4 over complete
          quads (two pairs at depth b crossing at depth a < b).  Exhaustive at level 64 (all 4368 five-point class sets), and on 3000 random sets
          at 128 and 1500 at 256: no violation, equality on 2320, 1192 and 509 sets.  Compare the seven-point skeleton law skeleton <= W - 4
          (section 156): there a quad counts 2^a + 2^b, here 2^b + 3 * 2^a - 4.
  (3) [D] with section 184, the mixed term of a seed's certificate has depth 2 ord(delta) + 2 ord(xbar_a xbar_b eta_a eta_b) + 2 ord prod eta(folded)
          + 2 d, explicit up to the five-point law: the candidate birth bound for the certificate at seeds, once the pure second-order terms of
          the finite quarter-turn displacements are compared with it (in the field model the displacements are nilpotent).
Runtime: about 1.5 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026kt_square_waves as sw  # noqa: E402

sw.M = 700
sw.MASK = (1 << 700) - 1


def v2(x):
    return (x & -x).bit_length() - 1


def d5(ks):
    clmul, xpow, order = sw.clmul, sw.xpow, sw.order
    eta = [xpow(k) ^ xpow(-k) for k in ks]
    e = [1] + [0] * 5
    for v in eta:
        for r in range(5, 0, -1):
            e[r] ^= clmul(v, e[r - 1])
    return order(clmul(e[1], e[4]) ^ e[5]) - order(e[5])


def bound(ks, n):
    def d(a, b):
        return v2((a - b) % n)
    B = max(2 ** d(a, b) for a, b in itertools.combinations(ks, 2))
    for Q in itertools.combinations(ks, 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            bb = d(p, q)
            if d(r, s) != bb:
                continue
            cross = {d(p, r), d(p, s), d(q, r), d(q, s)}
            if len(cross) == 1 and min(cross) < bb:
                B = max(B, 2 ** bb + 3 * 2 ** min(cross) - 4)
    return B


def run():
    rng = random.Random(7)
    out = {}
    for n, sets in ((64, [list(c) for c in itertools.combinations(range(1, 64, 4), 5)]),
                    (128, [rng.sample(range(1, 128, 4), 5) for _ in range(3000)]),
                    (256, [rng.sample(range(1, 256, 4), 5) for _ in range(1500)])):
        eq, dmax, dmin = 0, 0, 10 ** 9
        for ks in sets:
            d, B = d5(ks), bound(ks, n)
            assert d <= B, (n, ks, d, B)
            eq += d == B
            dmax, dmin = max(dmax, d), min(dmin, d)
        out[n] = (len(sets), eq, dmin, dmax)
    assert out[64][1] == 2320 and out[128][1] == 1192 and out[256][1] == 509, out
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1)(2) five-point Pell law d <= B: (sets, equality, min d, max d) by level: {run()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
