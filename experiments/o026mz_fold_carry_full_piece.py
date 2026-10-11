"""o026mz -- the lift part as a carry of the fold, and the fully open piece: the fold is a Frobenius lift with delta(eta) = -1 (the -2 of the
double-angle formula), the octave law gains one exact carry term, at a seed that carry says nothing new, and the remaining lemma is that a
seed's certificate is at most half a turn deeper than its fully open piece (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M25).

Conventions of o026gi / o026kj / o026ks (Pell coordinates q1, q~2), o026my (open-pair pieces Delta_J), o026mw (split G = O_a + O_b + M).
delta is the 2-derivation of the Frobenius lift phi(x) = x^2 on Laurent polynomials: phi(P) = P^2 + 2 delta(P).  Pi = Q1^(1) Q~2^(1),
kPi = Q1^(3) Q~2^(3) (degree-mod-4 harmonic parts), H = G/2 = i (Pi - kPi) (M2).

Claims.
  (1) [P] The fold is a Frobenius lift.  eta(x^2) = eta(x)^2 - 2, so delta(eta) = -1 for every letter; delta(x_s + x_t) = -x_s x_t (a chord);
          mod 2, delta(e_k) = sum_{j >= 1} e_(k-j) e_(k+j) + (N - k + 1) e_(k-1)^2 for the elementary symmetric functions of the letters.
          Checked on random integer letters.
  (2) [P] The octave law with one carry (lane L4).  H(X^2) = H (Pi + kPi)(X) + 2i (delta Pi - delta kPi)(X) exactly in Z[zeta_2n], where
          delta Pi = (Pi(X^2) - Pi(X)^2)/2; mod 2 this is section 179 with the quarter-turn constant.  At a seed G(X^2) = 0, so Pi(X^2) = kPi(X^2)
          and H (Pi + kPi) = -2i (delta Pi - delta kPi): the carry replaces the false tie A = I B of M24.  But delta P = (P(X^2) - P^2)/2 = -P^2/2
          at a seed, so the second Witt component carries no information beyond the first: the information sits in the committee units' second
          digits (cross weights K = 1 + 2 x_t/(x_s - x_t), second digit at relative depth n - nu, sign flipped by the lift of x_t).  Checked on
          the orbit and an octagon at 64 and the W = 72 cousin at 128.
  (3) [T] Two-pair seeds (section 189's split G = O_a + O_b + M, M lift-independent).  The shallow lifts are led by the openings; on the rows
          here the deep lifts are O-M ties (not on every seed: lane L1 finds deep lifts led by M or by the openings too), and G goes past the tie by 8 on the octagon (9, 13, 29, 37, 45, 49, 61) at 64 (tie 64, fe 72) and by 40 / 56 on the
          W = 72 cousin (1, 5, 9, 37, 53, 65, 73) at 128 (tie 80, fe 120 / 136).  [X] "The two deep corners agree up to a unit to n/2 + v(M)" fails:
          on (1, 5, 9, 17, 29, 33, 49) they agree only to floor + 80 (singles at lift 0; 84 at another lift, lane L4) against 96.
  (4) [C] (W*) v(G) <= v(Delta_full) + n/2: a seed's certificate is at most half a turn deeper than its fully open piece (Delta_full = M for two
          pairs, Delta_ABT for three).  [T] lanes: all 315 seed representatives at 64 (4,095 certificates incl. each seed's deepest lift) and
          7,500 certificates of 1,500 sampled seeds at 128, tight on the orbit (80 + 32 = 112).  Re-checked here on the orbit at all 128 lifts
          and on the two-pair rows of (3); for two pairs
          exhaustively on all lifted equality seeds at 64 (7,168) and 128 (177,152), lane L1.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import math
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted, skeleton  # noqa: E402
from o026ks_hole_fold_plane import pell  # noqa: E402
from o026mw_seed_mixed_transfer import split  # noqa: E402


def half(a):
    assert all(c % 2 == 0 for c in a)
    return [c // 2 for c in a]


def harm(C, ks):
    n, N = C.n, len(ks)
    I = C.mono(n // 2)

    def pells(kk):
        q1, q2 = pell(C, kk)
        return q1, C.add(q2, C.scal(N - 1, q1))
    q1, qt = pells(ks)
    r1, rt = pells([(k + n // 2) % (2 * n) for k in ks])
    a1, at = half(C.sub(q1, C.mul(I, r1))), half(C.sub(qt, C.mul(I, rt)))
    return a1, C.sub(q1, a1), at, C.sub(qt, at)


def octave(C, ks):
    n = C.n
    I = C.mono(n // 2)
    H = half(C.G(ks))
    a1, b1, at, bt = harm(C, ks)
    Pi, kPi = C.mul(a1, at), C.mul(b1, bt)
    assert H == C.mul(I, C.sub(Pi, kPi))
    sq = [(2 * k) % (2 * n) for k in ks]
    f1, g1, ft, gt = harm(C, sq)
    Pif, kPif = C.mul(f1, ft), C.mul(g1, gt)
    dPi, dkPi = half(C.sub(Pif, C.mul(Pi, Pi))), half(C.sub(kPif, C.mul(kPi, kPi)))
    Hf = half(C.G(sq))
    assert Hf == C.add(C.mul(H, C.add(Pi, kPi)), C.scal(2, C.mul(I, C.sub(dPi, dkPi))))
    return not any(Hf), Pif == kPif


def floor_(C, cs):
    return 4 * len(cs) + C.n + min(energy(S, C.n) for S in itertools.combinations(cs, 5))


if __name__ == "__main__":
    t0 = time.time()
    # (1) delta calculus
    rng = random.Random(1)
    for _ in range(200):
        N = rng.choice([5, 7, 9])
        eta = [rng.randrange(-9, 10) for _ in range(N)]
        es = lambda v, k: sum(math.prod(c) for c in itertools.combinations(v, k)) if 0 <= k <= len(v) else 0
        for k in range(1, N + 1):
            num = es([x * x - 2 for x in eta], k) - es(eta, k) ** 2
            assert num % 2 == 0
            rhs = sum(es(eta, k - j) * es(eta, k + j) for j in range(1, N + 1)) + (N - k + 1) * es(eta, k - 1) ** 2
            assert (num // 2 - rhs) % 2 == 0
    C = Cyc(64)
    for k in range(1, 128, 4):
        eta, eta2 = C.add(C.mono(k), C.mono(-k)), C.add(C.mono(2 * k), C.mono(-2 * k))
        assert C.sub(C.mul(eta, eta), eta2) == C.scal(2, C.mono(0))          # delta(eta) = -1
    print(f"(1) delta(eta) = -1 (double angle), delta(e_k) mod 2 formula [{time.time() - t0:.0f} s]")
    # (2) octave law with one carry
    C128 = Cyc(128)
    for CC, cs, Ls in ((C, [1, 5, 9, 17, 33, 37, 49], (0, 16)), (C, [1, 5, 9, 17, 29, 33, 49], (0, 1)), (C128, [1, 5, 9, 37, 53, 65, 73], (0, 1))):
        for L in Ls:
            zero, tie = octave(CC, lifted(cs, L, CC.n))
            assert zero and tie
    print(f"(2) H(X^2) = H (Pi + kPi) + 2i (delta Pi - delta kPi) exact; at seeds H(X^2) = 0 and Pi(X^2) = kPi(X^2) [{time.time() - t0:.0f} s]")
    # (3) two-pair seeds: deep lifts are O-M ties
    for CC, cs, deep_past in ((C, [9, 13, 29, 37, 45, 49, 61], {8}), (C128, [1, 5, 9, 37, 53, 65, 73], {40, 56})):
        n = CC.n
        F, sk = floor_(CC, cs), skeleton(CC, cs)
        prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % n == n // 2]
        r = [c for c in cs if all(c not in p for p in prs)]
        (a, a2), (b, b2) = prs
        past = set()
        for sa in (0, 1):
            for sb in (0, 1):
                G, Oa, Ob, M = split(CC, r, (a, a2 + n * sa), (b, b2 + n * sb))
                vG, vM, vOO = CC.val(G), CC.val(M), CC.val(CC.add(Oa, Ob))
                if vG > vOO or vOO == vM:
                    assert vOO == vM
                    past.add(vG - vM)
                assert vG <= vM + n // 2                                    # (W*) for two pairs
        assert past == deep_past, (cs, past)
    cs = [1, 5, 9, 17, 29, 33, 49]
    F = floor_(C, cs)
    prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % 64 == 32]
    r = [c for c in cs if all(c not in p for p in prs)]
    (a, a2), (b, b2) = prs
    V = {(sa, sb): split(C, r, (a, a2 + 64 * sa), (b, b2 + 64 * sb)) for sa in (0, 1) for sb in (0, 1)}
    top = max(C.val(v[0]) for v in V.values())
    d1, d2 = [V[k][0] for k in V if C.val(V[k][0]) == top]
    vM = C.val(V[(0, 0)][3])
    agree = min(C.val(C.add(d1, C.scal(c, C.mul(C.mono(e * 32), d2)))) for c in (1, -1) for e in range(4))
    assert (top - F, vM - F, agree - F) == (72, 64, 80) and agree < vM + 32
    print(f"(3) deep lifts are O-M ties, 8 and 40 / 56 past M; the corner agreement fails (80 < 96) [{time.time() - t0:.0f} s]")
    # (4) (W*) on the orbit at every lift
    S0, pairs = [1, 5, 9, 17, 33, 37, 49], {"A": (1, 33), "B": (17, 49), "T": (5, 37)}
    F = floor_(C, S0)
    worst = -10 ** 9
    for L in range(128):
        ks = dict(zip(S0, lifted(S0, L, 64)))

        def GJ(J):
            kk = dict(ks)
            for X in "ABT":
                if X not in J:
                    kk[pairs[X][1]] = (kk[pairs[X][0]] + 64) % 128
            return C.G([kk[c] for c in S0])
        Gs = {J: GJ(J) for rr in range(4) for J in itertools.combinations("ABT", rr)}
        full = [0] * 64
        for rr in range(4):
            for K in itertools.combinations("ABT", rr):
                full = C.add(full, C.scal((-1) ** (3 - rr), Gs[K]))
        slack = C.val(full) + 32 - C.val(Gs[("A", "B", "T")])
        assert slack >= 0
        worst = max(worst, C.val(Gs[("A", "B", "T")]) - F)
    assert worst == 112
    print(f"(4) (W*) v(G) <= v(Delta_full) + n/2 on the orbit at all 128 lifts (tight at fe 112) and on the two-pair rows [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
