"""o026kl -- the sampling theorems on the polygon: Nyquist-Shannon, Logan's zero crossings, Balian-Low, Cheung-Marks, Shannon-Hartley,
the Nyquist ISI criterion and the root-raised-cosine split, read 2-adically (framework section 149).

Claims.
  (1) [P] in characteristic 2 the Hilbert transform is the identity.  For a chiral point x = zeta^k (k = 1 mod 4) the real part eta = x + 1/x and
          the quadrature part xi = x - 1/x both have depth 2 and differ by eta - xi = 2/x, of depth exactly n: the signal and its Hilbert transform
          agree for one full turn and separate at the turn.  Checked for every chiral class at n = 32, 64, 128.
  (2) [T] Logan's hypothesis holds at the certificate level.  With the fold-plane legs T (certificate, v(T) = v(G) - n) and D (anti-certificate),
          T^2 - d D^2 = N(q1) N(q2) exactly (Lagrange identity, sections 47, 49), and on 40 random seven-point configurations at level 64 the two
          legs never tie: v(T) - v(D) = 4 mod 8 and min(v(T), v(D)) = (v(N(q1)) + v(N(q2)))/2, so exactly one leg carries the envelope and the
          other the phase (the accident regime is v(T) > v(D)).
  (3) [P] the 2-adic Nyquist zero-ISI criterion.  Every cheapest committee term is t^floor times a unit = 1 mod t, so the cheapest tier sums to its
          multiplicity mod t: skeleton = 0 iff the cheapest tier has odd multiplicity.  Deeper committees (other cursors) never reach the floor.
          Checked on 60 random seven-point configurations at level 64 (skeleton from D5, multiplicity from the energies).
  (3b) [T] the eye closes at most to the first odd cursor, except at ties, and that is not enough.  Exhaustively at level 64 (the 715 Galois orbits
          of the 11 440 seven-point class sets, orbit size 16): the first tier with odd multiplicity (odd gap above the floor) always exists; the
          skeleton equals it on 10 064 class sets, is smaller on 1 120 and exceeds it (by 4, two tiers tying) on 256; but the odd gap itself reaches
          96 > n - 20 = 44 (it exceeds 44 on 1 088 class sets), where the skeleton stays small: the zero-ISI picture bounds the skeleton by an
          energy-only quantity except at ties, and lemma (S) needs the carry where that quantity is large.
  (4) [P] no Balian-Low in the 2-adic world, and the uncertainty-extremal sub-configurations.  On Z/n, the indicator of a coset of the subgroup of
          order 2^s has DFT supported on a coset of its annihilator, so |supp| |supp^| = n (Donoho-Stark equality); among chiral classes these cosets
          are the full 2-adic balls: s = 1 the quarter-turn pairs {c, c + n/2}, s = 2 the octagons {c + j n/4}.  Checked n = 64, s = 1, 2, 3.
  (5) [D] (no computation) Cheung-Marks: the interpolation functions at the nodes eta_c are the Lagrange polynomials, of size 1/omega'(eta_c), the
          edges of the polygon of section 148; a quarter-turn pair is a near-confluent (value, derivative) sample, and an octagon is two such pairs
          interlaced at half their spacing, the arrangement Cheung and Marks found ill-posed for real band-limited signals.
Runtime: about 1 min.
"""
import cmath
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402


def claim_1():
    for n in (32, 64, 128):
        C = Cyc(n)
        for k in range(1, 2 * n, 4):
            x, xi_ = C.mono(k), C.mono(-k)
            eta, xi = C.add(x, xi_), C.sub(x, xi_)
            assert C.val(eta) == C.val(xi) == 2 and C.val(C.sub(eta, xi)) == n, (n, k)


def legs(C, ks):
    N, d = len(ks), C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    N1 = C.sub(C.mul(A1, A1), C.mul(d, C.mul(B1, B1)))
    N2 = C.sub(C.mul(A2, A2), C.mul(d, C.mul(B2, B2)))
    return T, D, N1, N2


def claim_2():
    n, C = 64, Cyc(64)
    rng = random.Random(5)
    regimes = Counter()
    for _ in range(40):
        ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7))
        T, D, N1, N2 = legs(C, ks)
        assert C.val(C.sub(C.sub(C.mul(T, T), C.mul(C.mono(4), C.mul(D, D))), C.mul(N1, N2))) is None
        vT, vD, vN = C.val(T), C.val(D), C.val(N1) + C.val(N2)
        assert vT == C.val(C.G(ks)) - n
        assert (vT - vD) % 8 == 4 and 2 * min(vT, vD) == vN, (ks, vT, vD, vN)
        regimes["T deeper" if vT > vD else "D deeper"] += 1
    return dict(regimes)


def claim_3():
    n, C = 64, Cyc(64)
    rng = random.Random(9)
    seen = Counter()
    for _ in range(60):
        ks = sorted(rng.sample(range(1, n, 4), 7))
        Es = Counter(energy(S, n) for S in itertools.combinations(ks, 5))
        Emin = min(Es)
        sk = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
        assert (sk == 0) == (Es[Emin] % 2 == 1), (ks, sk, Es[Emin])
        seen["odd, skeleton 0" if sk == 0 else "even, skeleton > 0"] += 1
    return dict(seen)


def claim_3b():
    n, C = 64, Cyc(64)
    reps = {}
    for cls in itertools.combinations(range(1, n, 4), 7):
        key = min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4))
        reps.setdefault(key, 0)
        reps[key] += 1
    assert len(reps) == 715 and set(reps.values()) == {16}
    rel, gaps, skmax = Counter(), Counter(), 0
    for ks in reps:
        Es = Counter(energy(S, n) for S in itertools.combinations(ks, 5))
        Emin = min(Es)
        gap = min(E for E, c in Es.items() if c % 2) - Emin
        sk = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
        skmax = max(skmax, sk)
        rel["=" if sk == gap else "<" if sk < gap else ">"] += 16
        gaps[gap] += 16
        if sk > gap:
            assert sk == gap + 4, (ks, sk, gap)
    assert dict(rel) == {"=": 10064, "<": 1120, ">": 256}, dict(rel)
    assert max(gaps) == 96 and sum(c for g, c in gaps.items() if g > n - 20) == 1088 and skmax == n - 20, (dict(gaps), skmax)
    return dict(rel), dict(sorted(gaps.items()))


def claim_4():
    n = 64
    for s in (1, 2, 3):
        step = n >> s
        for c in range(1, n, 4):
            ind = [1 if (k - c) % step == 0 else 0 for k in range(n)]
            spec = [sum(ind[k] * cmath.exp(-2j * cmath.pi * f * k / n) for k in range(n)) for f in range(n)]
            supp = [f for f in range(n) if abs(spec[f]) > 1e-9]
            assert sum(ind) == 2 ** s and len(supp) == n >> s and all(f % (2 ** s) == 0 for f in supp)
            assert sum(ind) * len(supp) == n
            if s <= 2:
                assert all(k % 4 == 1 for k in range(n) if ind[k])


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) eta - xi = 2/x: the Hilbert pair of every chiral point agrees for exactly one turn (n = 32, 64, 128)")
    print(f"(2) Lagrange identity exact; legs never tie, v(T) - v(D) = 4 mod 8, min = half the norm depth: {claim_2()}")
    print(f"(3) 2-adic zero-ISI criterion: skeleton 0 iff odd cheapest multiplicity: {claim_3()}")
    print(f"(3b) skeleton vs first odd tier over all 11 440 class sets at 64 (=, <, >) and odd-gap distribution: {claim_3b()}")
    claim_4()
    print("(4) full 2-adic balls are Donoho-Stark extremal: |supp| |supp^| = n for cosets of order 2, 4, 8 at n = 64")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
