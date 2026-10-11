"""o026ne -- the twist-free transfer: the true certificate is one turn plus the carry-free derivative of the cosine Pell product, D(q1 q2),
with no quarter-turn twist; with Frobenius the fold conserves the excess exactly (framework section 194).

Model.  F_2[[pi]], x = 1 + pi, eta = x^k + x^-k, xbar = x^-k, D = sum_c xbar_c d/d eta_c (section 177), A = q2 Dq1, B = q1 Dq2 (o026mg pieces),
delta = ord(A + B) - ord(B).  The twisted model of sections 174-179 is F = I^N (A + I^2 B), I = 1 + pi^(n/2); the twist-free model is
F0 = A + B = D(q1 q2) (section 183's model, here in F_2[[pi]] with the true exponents and lifts).

Claims.
  (1) [P] where i goes.  With J^2 = 2 for the cosine Pell product and K^2 = -2, the sine letters s = i (x - 1/x) = i (eta - 2 xbar) give exactly
          p1 = i^N q1^-(y),  p2 = -i^N q2^-(y),  y = eta - 2 xbar  (q^- the Pell coordinates of y with K^2 = -2),
          so G = i^N W with W = q~2(eta) q1^-(y) - q1(eta) q~2^-(y) a Wronskian (q~2^+- = q2 +- (N - 1) q1).  The quarter-turn constant is a unit
          and the sign of J^2, which differs by 4 (two turns).  Since every Pell coordinate has degree <= 2 in each letter, the Taylor expansion in
          the shift -2 xbar gives G = -2 i^N (q2 Dq1 - q1 Dq2) mod 4.  Both checked exactly (coordinatewise) on 12 configurations.
  (2) [T] the twist-free transfer.  v(G) = n + ord F0 = n + ord D(q1 q2).
          - level 64, every 12th class set with a fixed random lift (954; the scratch run over all 11,440 class sets has 11,431 exact, the 9
            exceptions all with three quarter-turn pairs): exact on all 954 (83, 424, 391, 56 with 0, 1, 2, 3 quarter-turn pairs);
          - 200 two-pair seeds at 64, 60 seven-point and 30 nine-point configurations at 128, 10 at 256: all exact.
  (3) [T] the twist is the artifact.  The twisted model is exact iff delta < n, on every sample of (2): when the product-rule halves cancel by a
          full turn or more (13 of the 200 seeds), the true certificate is 6 or 14 deeper than the twisted model and exactly at the twist-free one.
  (4) [P] / [T] the octave law is exact conservation.  Frobenius squares D(q1 q2) (section 179 at I = 1): ord F0(X^2) = ord F0(X) in own units
          (checked).  So wherever (2) holds at X and at X^2, excess(X^2) = excess(X).  At level 128, 12 configurations with n/2 <= delta < n and no
          quarter-turn pair, where section 179's twisted law predicts drops of 6 or 14: the true excess is conserved on all.  Section 179's
          "the fold can hide half a turn" is a property of the twisted model, not of the certificate.
  (5) [T] scope.  (2) is for configurations without antipodal pairs.  At an antipodal pair the certificate is the exact product of section 116
          and can be shallower than F0: the newborn (345, 13, 309, 357, 397, 149, 341) at 256 is exact, its fold (one diameter) is 24 shallower
          than F0, which is section 182's newborn loss.  The other exceptions are three-pair configurations (the transients of section 178).
Runtime: about 3 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402
import o026mg_octave_product_rule as pr  # noqa: E402
import o026mw_seed_mixed_transfer as mw  # noqa: E402

sw = pr.sw
sw.M = 2400
sw.MASK = (1 << 2400) - 1


def models(ks, n):
    clmul, order, xpow = sw.clmul, sw.order, sw.xpow
    q1, q2, Dq1, Dq2 = pr.pieces(ks)
    A, B = clmul(q2, Dq1), clmul(q1, Dq2)
    I2 = clmul(xpow(n // 2), xpow(n // 2))
    delta = order(A ^ B) - order(B) if A ^ B else 10 ** 6
    return order(A ^ B), order(A ^ clmul(I2, B)), delta


def pell(C, alph, sign):
    n = C.n
    one, z = C.mono(0), [0] * n
    a, b, e = z, one, [one, z, z, z]
    for v in alph:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2 * sign, a), C.mul(v, b))
        for r in (3, 2, 1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))


def pell_d(C, alph, xbar):
    n = C.n
    one, z = C.mono(0), [0] * n
    a, b, da, db = z, one, z, z
    e, de = [one, z, z, z], [z, z, z, z]
    for v, w in zip(alph, xbar):
        a, b, da, db = (C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b)),
                        C.sub(C.sub(db, C.mul(v, da)), C.mul(w, a)), C.sub(C.sub(C.scal(2, da), C.mul(v, db)), C.mul(w, b)))
        for r in (3, 2, 1):
            de[r] = C.add(de[r], C.add(C.mul(v, de[r - 1]), C.mul(w, e[r - 1])))
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    q1, q2 = C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))
    dq1 = C.add(C.add(C.mul(de[1], a), C.mul(e[1], da)), db)
    dq2 = C.add(C.add(C.mul(de[3], a), C.mul(e[3], da)), C.add(C.mul(de[2], b), C.mul(e[2], db)))
    return q1, q2, dq1, dq2


def claim_1():
    rng = random.Random(1)
    for n in (64, 128):
        C = Cyc(n)
        for _ in range(6):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            N = len(ks)
            I = C.mono(n // 2)
            s = [C.mul(I, C.sub(C.mono(k), C.mono(-k))) for k in ks]
            y = [C.sub(C.add(C.mono(k), C.mono(-k)), C.scal(2, C.mono(-k))) for k in ks]
            p1, p2 = pell(C, s, 1)
            m1, m2 = pell(C, y, -1)
            iN = C.mono((n // 2) * N)
            assert p1 == C.mul(iN, m1) and p2 == C.scal(-1, C.mul(iN, m2))
            q1, q2 = pell(C, [C.add(C.mono(k), C.mono(-k)) for k in ks], 1)
            W = C.sub(C.mul(C.add(q2, C.scal(N - 1, q1)), m1), C.mul(q1, C.sub(m2, C.scal(N - 1, m1))))
            assert C.G(ks) == C.mul(iN, W)
            q1, q2, dq1, dq2 = pell_d(C, [C.add(C.mono(k), C.mono(-k)) for k in ks], [C.mono(-k) for k in ks])
            R = C.add(C.G(ks), C.scal(2, C.mul(iN, C.sub(C.mul(q2, dq1), C.mul(q1, dq2)))))
            assert all(c % 4 == 0 for c in R), "G = -2 i^N (q2 Dq1 - q1 Dq2) mod 4"
    return 12


def claim_2_3():
    out = {}
    n, C = 64, Cyc(64)
    rng = random.Random(64)
    exact = {0: [0, 0], 1: [0, 0], 2: [0, 0], 3: [0, 0]}
    twisted_rule = 0
    for idx, cls in enumerate(itertools.combinations(range(1, n, 4), 7)):
        lifts = [rng.randint(0, 1) for _ in range(7)]
        if idx % 12:
            continue
        ks = [k + n * lt for k, lt in zip(cls, lifts)]
        f0, ft, delta = models(ks, n)
        vG = C.val(C.G(ks))
        qt = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % n == n // 2)
        exact[qt][0] += 1
        exact[qt][1] += vG == n + f0
        assert (vG == n + ft) == (delta < n) or qt == 3
        twisted_rule += 1
    assert exact == {0: [83, 83], 1: [424, 424], 2: [391, 391], 3: [56, 56]}, exact
    out["64 class sets (qt: total, exact)"] = exact
    for n, cnt, N, seed in ((64, 200, 7, "seeds"), (128, 60, 7, 2), (128, 30, 9, 3), (256, 10, 7, 4)):
        C = Cyc(n)
        rng = random.Random(n + 50)
        if seed == "seeds":
            src = [r + list(pa) + list(pb) for r, pa, pb in mw.seeds(n, rng, cnt)]
        else:
            rng = random.Random(seed)
            src = [[k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), N)] for _ in range(cnt)]
        deep = 0
        for ks in src:
            f0, ft, delta = models(ks, n)
            vG = C.val(C.G(ks))
            assert vG == n + f0, (n, ks)
            assert (vG == n + ft) == (delta < n), (n, ks)
            if delta >= n:
                assert vG - n - ft in (6, 14)
                deep += 1
        out[(n, N, seed)] = (len(src), deep)
    assert out[(64, 7, "seeds")] == (200, 13) and all(v[1] == 0 for k, v in out.items() if k[0] != 64 and isinstance(k, tuple)), out
    return out


def claim_4_5():
    n = 128
    C, C2 = Cyc(n), Cyc(n // 2)
    rng = random.Random(n + 77)
    got = 0
    while got < 12:
        ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
        if any((a - b) % n in (0, n // 2) for a, b in itertools.combinations(ks, 2)):
            continue
        f0, ft, delta = models(ks, n)
        if not n // 2 <= delta < n:
            continue
        Y = [k % n for k in ks]
        vY = C2.val(C2.G(Y))
        if vY is None:
            continue
        assert models(Y, n // 2)[0] == f0
        vX = C.val(C.G(ks))
        EX = min(energy(b, n) for b in itertools.combinations(ks, 5))
        EY = min(energy(b, n // 2) for b in itertools.combinations(Y, 5))
        assert (vY - n // 2 - EY) == (vX - n - EX), ks
        got += 1
    n = 256
    C, C2 = Cyc(n), Cyc(n // 2)
    ks = [345, 13, 309, 357, 397, 149, 341]
    Y = [k % n for k in ks]
    f0 = models(ks, n)[0]
    assert C.val(C.G(ks)) == n + f0 and models(Y, n // 2)[0] == f0 and C2.val(C2.G(Y)) == n // 2 + f0 - 24
    return got


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) G = i^N W, p = +-i^N q^-(eta - 2 xbar) exact on {claim_1()} configurations")
    print(f"(2)(3) v(G) = n + ord D(q1 q2); twisted model exact iff delta < n: {claim_2_3()}")
    print(f"(4)(5) exact conservation on {claim_4_5()} folds where the twisted law predicts a drop; newborn fold loss 24 at 256")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
