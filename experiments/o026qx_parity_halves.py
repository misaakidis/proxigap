"""o026qx -- the lift law as parity halves: a lift of the points A at level n is the sign flip x_a -> -x_a, so the lifted certificate is the
plain one with its A-odd monomials negated; the two A-parity halves decide the lifted depth exactly, and on the orbit their ratio is never
closer to 1 than two turns (framework section 217).

Setting.  Level n, Z[zeta_2n], valuations in level units (v(2) = n).  For a sign pattern A, G^A = G(-x_A) = G_e - G_o where G = G_e + G_o is
the split of the certificate by the parity of the A-exponent of each monomial (G_e = (G + G^A)/2, G_o = (G - G^A)/2).  Equivalently
G^A = sum_d (-2)^d D_A^(d) G with D_A the Hasse-Euler derivatives along A: G_o = E_A - 2 E_A^(2) + ..., the odd half is the Euler derivative to
leading order.

Claims.
  (1) [P] the lift law.  With c = v(G_e), c' = v(G_o), d = v(G_e - G_o): v(G) = min(n + c, d) off the tie d = n + c when c = c', and the
          flip changes the depth iff the halves agree beyond one turn past their common depth; then the two readings are n + c and d.
          If c != c' both readings equal min(c, c').
  (2) [T] the orbit (1, 5, 9, 17, 33, 37, 49) at 64, all 128 sign patterns.  Plain depth 164 = n + 100.  Active patterns (64): c = c' = 100 and
          d = 196 (32 patterns, the loss class of section 212), 212 (16), 220 (8), 228 (8), the lift accidents; inactive (56): c = c' in
          {132 (32), 148 (16), 156 (8)} with d = 164; degenerate (8): A empty or full (one half vanishes) and the six patterns with c != c'
          (164 against 180 or 188).  Counts are symmetric under A -> complement (a global sign).
  (3) [T] the ratio.  v(G_o/G_e - 1) = d - c takes only the values 8, 16, 32 (inactive: within the first turn) and 96, 112, 120, 128 (active:
          1.5, 1.75, 1.875 and 2 turns): the loss class is exactly a turn and a half, the accidents add 16, 24, 32 = section 213's acc, and
          the maximum is exactly two turns, 228 = 100 + 2 n.  (W*) upward on the orbit is "the halves never agree beyond two turns".
  (4) [T] on every sign pattern of 10 random chiral 7-sets and 10 two-pair seeds at 64 and of 30 random 7-sets at 32 (6400 certificates)
          d - c <= n: the halves of a random configuration never agree beyond ONE turn past their depth (the maximum n is attained at both
          levels); the orbit's 1.5 to 2 turns are the exception, and the bound asserted for every sample is d - c <= 2n.
Runtime: about 1 min.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
import o026mw_seed_mixed_transfer as mw  # noqa: E402


def halves(C, n, base, bits):
    G0 = C.G(base)
    GA = C.G([k + n * b for k, b in zip(base, bits)])
    Ge = [x // 2 for x in C.add(G0, GA)]
    Go = [x // 2 for x in C.sub(G0, GA)]
    return C.val(G0), C.val(Ge), C.val(Go), C.val(GA)


def claim_1_check(n, vG, c, co, d):
    if c is None or co is None:
        assert vG == d
        return
    if c != co:
        assert vG == d == min(c, co)
    elif d != n + c:
        assert vG == min(n + c, d), (vG, c, d)


def claim_2_3(n=64):
    C = Cyc(n)
    base = [1, 5, 9, 17, 33, 37, 49]
    tab, ratio = Counter(), Counter()
    for bits in itertools.product((0, 1), repeat=7):
        vG, c, co, d = halves(C, n, base, bits)
        claim_1_check(n, vG, c, co, d)
        assert vG == n + 164
        if c is None or co is None:
            tab["degenerate"] += 1
        elif c != co:
            tab["degenerate"] += 1
            assert (c - n, co - n) in ((164, 180), (180, 164), (164, 188), (188, 164))
        else:
            tab[(c - n, d - n)] += 1
            ratio[d - c] += 1
    assert tab == {"degenerate": 8, (100, 196): 32, (100, 212): 16, (100, 220): 8, (100, 228): 8, (132, 164): 32, (148, 164): 16, (156, 164): 8}, tab
    assert ratio == {32: 32, 16: 16, 8: 8, 96: 32, 112: 16, 120: 8, 128: 8}, ratio
    return tab, ratio


def claim_4():
    out = Counter()
    rng = random.Random(217)
    for n, sets in ((64, [sorted(rng.sample(range(1, 128, 4), 7)) for _ in range(10)] + [r + list(pa) + list(pb) for r, pa, pb in mw.seeds(64, rng, 10)]),
                    (32, [sorted(rng.sample(range(1, 64, 4), 7)) for _ in range(30)])):
        C = Cyc(n)
        for base in sets:
            for bits in itertools.product((0, 1), repeat=7):
                vG, c, co, d = halves(C, n, base, bits)
                claim_1_check(n, vG, c, co, d)
                if c is not None and co is not None and c == co:
                    assert d - c <= 2 * n, (n, base, bits, d - c)
                    out[(n, d - c)] += 1
    assert max(k[1] - k[0] for k in out) <= 0 and {k[0] for k in out if k[1] == k[0]} == {32, 64}, out
    return dict(sorted(out.items()))


if __name__ == "__main__":
    t0 = time.time()
    tab, ratio = claim_2_3()
    print("(1)(2)(3) orbit, 128 sign patterns: (c, d) table", dict(tab), "; v(G_o/G_e - 1) histogram", dict(ratio))
    print("(4) random sets and seeds, d - c <= 2n everywhere; histogram by (n, d - c):", claim_4())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
