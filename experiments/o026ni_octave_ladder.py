"""o026ni -- the greater picture as a radix-2 spectrum: the certificate samples the configuration's cosine polynomial three octaves below
DC, the Pell coordinates are the butterfly at the subharmonic pair +-sqrt2, the fold is the Graeffe-Chebyshev product that moves the sample
one octave up the ladder sqrt2 -> 0 -> -2 -> 2 (eighth turn, quarter, Nyquist, DC), and the floor and the open lemmas sit on its rungs
(framework note section 198).

Conventions of o026gi: level n, clock 2n, x = zeta_2n^k, eta = x + 1/x (twice the cosine), J = sqrt2 = eta(zeta_8), the cosine polynomial
P_X(T) = prod_k (T - eta_k), the Pell recursion b + aJ = prod_k (J - eta_k) (the qs routine of o026gi).

Claims.
  (1) [P] The butterfly.  b = (P_X(J) + P_X(-J))/2 and a = (P_X(J) - P_X(-J))/(2J): the Pell coordinates are the sum and the difference of
      the cosine polynomial at the subharmonic pair +-sqrt2, the two square roots of the quarter-turn point 0 = eta(i) under T -> T^2 - 2.
  (2) [P] The fold is Graeffe-Chebyshev.  Since eta(x^2) = eta(x)^2 - 2 (the double-angle formula),
          P_X(T) P_X(-T) = (-1)^N P_(X^2)(T^2 - 2),
      so the product of the two subharmonic samples is the folded configuration's sample one octave up.  The sample point climbs the ladder
      sqrt2 -> 0 -> -2 -> 2, i.e. eta(zeta_8) -> eta(i) -> eta(-1) -> eta(1): eighth turn, quarter (chirality), Nyquist (the lift), DC.
  (3) [P] The rungs' depths.  The Pell norm b^2 - 2a^2 = P_X(J)P_X(-J) = prod eta(x_k^2) has depth exactly 4N (each doubled cosine
      vanishes to order 4 at the quarter point): the floor's 4N.  The Nyquist sample P_(X^4)(-2) = (-1)^N prod eta(x_k^2)^2 is the product
      of the antipodal hole factors of section 116 (depth 8N).  The carries between rungs are 1 - zeta_8, 1 - i, 2 of depths n/4, n/2, n
      (section 191: each is the product over its fibre).
  (4) [T] The butterfly angle is universal.  v(aJ) - v(b) = n/2 - 2 for every configuration tested (N = 5, 7, 9 at 64 and 128, 300
      random configurations): the two subharmonic samples always agree to the same depth, so the configuration's information, and the
      excess, sit in the Wronskian's cancellation (section 194: G = i^N W), not in the raw butterfly.
  (5) [D] The rung map.  DC: parity, the survivors, odd ties and the moment formula (sections 176, 182, 187, 190-196), proved.  Nyquist to DC:
      the turn of the floor (G = 2H) and the antipodal holes.  Quarter to Nyquist: the sine carry 1 - i, the opened pairs and the orientation
      cap (W*) of half a turn.  Quarter: the Pell norm (4N) and the twist i^N.  Eighth turn: the butterfly itself, whose carry 2a^2 is the
      subject of the octave lemma (section 194).  Three rungs and three carries, the same for every N.
  (6) [T] (W*) at two-pair seeds is a statement in F_2[[pi]].  In the twist-free model of section 194 (F0 = D(q1 q2) in F_2[[pi]] with the
      true exponents and lifts, o026ne), the seed and its mixed term both transfer: v(G) = n + ord F0(S) and v(M) = n + ord M0 with M0 the XOR
      of F0 over the four open/closed corners of the two pairs (the char-2 second difference; the double-closed corner is not zero there).
      Exact on 300 random two-pair seeds at 64 (scratch char2W.py) and on all 16 lifts of the M22 maximum row at 128, where
      ord F0(S) - ord M0 = 40 or 56 = the cancellation past M.  So the orientation cap (W*) of M25 is the carry-free inequality
      ord F0(S) <= ord M0 + n/2 at an O-M tie: no 2-adic carries, the lift entering only as the factor 1 + pi^n on one point and the
      quarter turn as 1 + pi^(n/2).  Re-checked here on 20 seeds at 64 and 4 lifts of the M22 row.
Runtime: about 30 s.  The prize is not proved.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


if __name__ == "__main__":
    t0 = time.time()
    random.seed(2)
    for n in (64, 128):
        C = Cyc(n)
        one, zero = C.mono(0), [0] * n
        J = C.add(C.mono(n // 4), C.mono(-n // 4))
        assert C.mul(J, J) == C.scal(2, one) and C.val(J) == n // 2
        angles = set()
        for trial in range(150):
            N = random.choice([5, 7, 9])
            ks = [c + n * random.randrange(2) for c in random.sample(range(1, n, 4), N)]

            def P(T, mult):
                p = one
                for k in ks:
                    e = C.add(C.mono(mult * k), C.mono(-mult * k))
                    p = C.mul(p, C.sub(T, e))
                return p
            Pp, Pm = P(J, 1), P(C.scal(-1, J), 1)
            a, b = zero, one
            for k in ks:
                e = C.add(C.mono(k), C.mono(-k))
                a, b = C.sub(b, C.mul(e, a)), C.sub(C.scal(2, a), C.mul(e, b))
            # (1) the butterfly
            assert C.scal(2, b) == C.add(Pp, Pm) and C.mul(C.scal(2, J), a) == C.sub(Pp, Pm)
            # (2), (3) the ladder and the rungs' depths
            q = P(zero, 2)
            assert C.mul(Pp, Pm) == C.scal((-1) ** N, q)
            norm = C.sub(C.mul(b, b), C.scal(2, C.mul(a, a)))
            assert norm == C.mul(Pp, Pm) and C.val(norm) == 4 * N
            r = P(C.scal(-2, one), 4)
            assert C.mul(q, q) in (r, C.scal(-1, r)) and C.val(r) == 8 * N
            s, t = P(C.scal(2, one), 4), P(C.scal(2, one), 8)
            assert C.mul(r, s) in (t, C.scal(-1, t))
            # (4) the universal butterfly angle
            angles.add(C.val(a) + n // 2 - C.val(b))
        assert angles == {n // 2 - 2}
        for w, depth in ((C.mono(n // 4), n // 4), (C.mono(n // 2), n // 2), (C.mono(n), n)):
            assert C.val(C.sub(one, w)) == depth
        print(f"n = {n}: butterfly, Graeffe-Chebyshev ladder sqrt2 -> 0 -> -2 -> 2, v(Pell norm) = 4N, v(Nyquist sample) = 8N, "
              f"carries n/4, n/2, n, butterfly angle n/2 - 2 on 150 random configurations [{time.time() - t0:.0f} s]")
    # (6) (W*) in F_2[[pi]]: the seed and its mixed term transfer to the twist-free model
    import glob
    import importlib.util
    spec = importlib.util.spec_from_file_location("ne", glob.glob(__file__.rsplit("/", 1)[0] + "/o026ne_*.py")[0])
    ne = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ne)
    from o026mw_seed_mixed_transfer import split, seeds

    def F0(ks):
        q1, q2, Dq1, Dq2 = ne.pr.pieces(ks)
        return ne.sw.clmul(q2, Dq1) ^ ne.sw.clmul(q1, Dq2)
    rows = [(64, rs) for rs in seeds(64, random.Random(7), 20)]
    rows += [(128, ([5, 37, 53], (1, (65 + 128 * (L & 1)) % 256), (9, (73 + 128 * (L >> 1 & 1)) % 256))) for L in range(4)]
    gaps = []
    for n, (r, pa, pb) in rows:
        C = Cyc(n)
        a, b = pa[0], pb[0]
        ca, cb = (a + n) % (2 * n), (b + n) % (2 * n)
        f = [F0(r + [a, x, b, y]) for x in (pa[1], ca) for y in (pb[1], cb)]
        M0 = f[0] ^ f[1] ^ f[2] ^ f[3]
        G, Oa, Ob, M = split(C, r, pa, pb)
        assert C.val(G) == n + ne.sw.order(f[0]) and C.val(M) == n + ne.sw.order(M0)
        if n == 128:
            gaps.append(ne.sw.order(f[0]) - ne.sw.order(M0))
    assert set(gaps) <= {40, 56} and gaps
    print(f"(6) v(G) = n + ord F0(S) and v(M) = n + ord(XOR of F0 over the corners) on 20 seeds at 64 and 4 lifts at 128 (gaps {sorted(set(gaps))}) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
