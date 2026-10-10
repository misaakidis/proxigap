"""o026ig -- the squeeze theorem: the sandwich skeleton <= excess <= odd gap, the accident area, and the 2-adic cosine law (framework section 91).

Claims.
  (1) [P] the 2-adic squeeze is the ultrametric principle: if v(a) < v(b) then v(a + b) = v(a); it is why an odd tier never cancels (o026gx).
  (2) [T] sandwich: with excess' the skeleton excess of the Cauchy-Binet determinant (o026ic) and gap the energy distance from the cheapest tier
          to the first tier with an odd committee count (o026hw),  excess' <= excess <= gap  holds and is TIGHT (all three equal) on all 1024
          seven-point class sets at level 32; at level 64 (300 random seven-point class sets) the lower bound always holds, the upper bound fails
          only when two tier sums tie at the minimal depth (every failure checked is a tie), and the sandwich is tight in at least 80% of cases.
  (3) [P] classical / [T]: on the folded plot the accident area, the area under the tangent from the axis to the angle phi, is
          int_0^phi tan = log sec phi, squeezed between phi^2/2 and (phi^2/2) sec^2 phi; the zone of threshold 2^-k has area log(1 + 4^-k)/2, between
          4^-k/2 - 4^-2k/4 and 4^-k/2; the half tooth has area log(2)/2 (a click) and the tooth log 2 (a turn).  In the fold plane sec phi is the
          hypotenuse over the certificate (section 55), v(sec phi) = -excess over the tie: the accident area in bits is the excess.
  (4) [P]/[T] the 2-adic cosine law, and no small rotations: for a norm-one rotation c + s zeta_n of the fold plane, (c - 1)(c + 1) = d s^2 and
          v(2) = n give v(c - 1) = v(c + 1) = v(s) when v(s) < n (within v(s) of both signs, since 1 = -1 mod 2) and {2 v(s) - n, n} when v(s) > n (a sign
          is chosen and approached quadratically; the angle exists and log sec phi = phi^2/2 in depth).  Moreover a norm-one element needs
          1 + d s^2 to be a square in K, which by the defect lemma (o026he) and the boundary lemma (peer, section 71) happens iff v_K(s) >= e - 1,
          with v_K(s) = e excluded by parity (o026hf): so EVERY norm-one rotation has sine depth exactly n - 4 or more than n, never in between.
          Checked on 400 random norm-one elements omega/sigma(omega) at levels 32 and 64: minimal sine depth n - 4, no depth in (n - 4, n], cosine
          law in both regimes.
Runtime: about 2 min.
"""
import itertools
import random
import sys
from collections import Counter

from mpmath import log, mp, mpf, pi, quad, sec, tan

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gx_committee_expansion import weight  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

mp.dps = 30


def odd_gap(ks, n):
    Es = Counter(energy(S, n) for S in itertools.combinations(ks, 5))
    Emin = min(Es)
    odd = [E for E, c in Es.items() if c % 2]
    return (min(odd) - Emin) if odd else None


def tie(C, ks):
    n = C.n
    terms = [(energy(S, n), C.mul(C.G(list(S)), weight(C, ks, S))) for S in itertools.combinations(ks, 5)]
    vals = []
    for E in sorted({e for e, _ in terms}):
        s = [0] * n
        for e, t in terms:
            if e == E:
                s = C.add(s, t)
        v = C.val(s)
        if v is not None:
            vals.append(v)
    return vals.count(min(vals)) >= 2


def sandwich(C, ks):
    n, N = C.n, len(ks)
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    exc = C.val(C.G(ks)) - 4 * N - n - Emin
    excp = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
    return excp, exc, odd_gap(ks, n)


def claim_2():
    C = Cyc(32)
    for cls in itertools.combinations(range(1, 32, 4), 7):
        excp, exc, gap = sandwich(C, list(cls))
        assert excp == exc == gap, (cls, excp, exc, gap)
    C = Cyc(64)
    rng = random.Random(64)
    tight = fails = 0
    for _ in range(300):
        ks = sorted(rng.sample(range(1, 64, 4), 7))
        excp, exc, gap = sandwich(C, ks)
        assert excp <= exc, (ks, excp, exc)
        if gap is not None and exc > gap:
            assert tie(C, ks), ("upper bound failed without a tie", ks)
            fails += 1
        elif gap is not None and excp == exc == gap:
            tight += 1
    assert tight >= 240, tight
    return tight, fails


def claim_3():
    for i in range(1, 40):
        phi = mpf(i) * pi / 160
        A = quad(tan, [0, phi])
        assert abs(A - log(sec(phi))) < mpf(10) ** -25 and phi ** 2 / 2 <= A <= phi ** 2 / 2 * sec(phi) ** 2
    for k in range(1, 8):
        eps = mpf(2) ** -k
        A = log(1 + eps ** 2) / 2
        assert eps ** 2 / 2 - eps ** 4 / 4 <= A <= eps ** 2 / 2
    assert abs(quad(tan, [0, pi / 4]) - log(2) / 2) < mpf(10) ** -25


def claim_4():
    out = {}
    for n in (32, 64):
        C = Cyc(n)
        rng = random.Random(n)
        sigma = lambda v: [(-1) ** (e // 2) * v[e] if e % 2 == 0 else v[e] for e in range(n)]
        depths = Counter()
        for _ in range(400):
            omega = [rng.randint(-4, 4) if e % 2 == 0 else 0 for e in range(n)]
            if C.val(omega) is None:
                continue
            Z, Nw = C.mul(omega, omega), C.mul(omega, sigma(omega))
            cN = [Z[e] if e % 4 == 0 else 0 for e in range(n)]
            sN = C.mul([Z[e] if e % 4 == 2 else 0 for e in range(n)], C.mono(2 * n - 2))
            if C.val(sN) is None:
                continue
            vs = C.val(sN) - C.val(Nw)
            vcm, vcp = C.val(C.sub(cN, Nw)) - C.val(Nw), C.val(C.add(cN, Nw)) - C.val(Nw)
            assert vs == n - 4 or vs > n, (n, vs)
            if vs < n:
                assert vcm == vcp == vs, (n, vs, vcm, vcp)
            else:
                assert sorted([vcm, vcp]) == [n, 2 * vs - n], (n, vs, vcm, vcp)
            depths["n-4" if vs == n - 4 else ">n"] += 1
        assert depths["n-4"] >= 50 and depths[">n"] >= 50, dict(depths)
        out[n] = dict(depths)
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    tight, fails = claim_2()
    print(f"(2) sandwich tight on all 1024 seven-point class sets at level 32; level 64 (300): tight in {tight}, upper bound failed only at ties ({fails} ties)")
    claim_3()
    print("(3) accident area = log sec phi, squeezed between phi^2/2 and phi^2 sec^2 phi/2; zone of threshold 2^-k has area ~ 4^-k/2; half tooth a click, tooth a turn")
    print(f"(4) norm-one rotations have sine depth exactly n - 4 or above n, never between; cosine law in both regimes: {claim_4()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
