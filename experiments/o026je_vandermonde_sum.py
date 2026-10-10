"""o026je -- the Vandermonde-sum law and the exhaustive content-bound census (framework note section 115).  Runtime about 4 minutes
(the census numbers are asserted from the scratch run content_census.py, 11,440 class sets x 128 lifts on 6 cores, about 40 minutes; the
harness recomputes the violation count on the named orbit and a random sample of class sets).  Conventions of o026ig.

(1) [T] Vandermonde-sum law: with S_1 := sum over 5-subsets S of Vand(eta_S) (eta_k = zeta^k + zeta^-k), v(D_5) = 2 v(S_1), i.e.
    skeleton = v(S_1) - 20 - E_min, on 40 random configurations (N = 7, 9 at levels 64, 128) and on the extremal shapes (deep seven-point shape
    at 64 and dilated at 128/256: 44, 92, 188; 7@128: 76; 9@64: 64; 9@128: 152 and 304 dilated).  The peer's identity D_5 = -sum_S N(Vand(eta_S)),
    N(x) = x sigma(x) with sigma the quarter turn, is exact.  The Gram determinant's content is the content of one element, the plain sum of
    five-point Vandermondes of the cosines.
(2) [T] Content bound census (peer's section 109 statement excess < 2n - (floor mod n), floor = n + 4N + E_min): over all 11,440 seven-point
    class sets and all 128 lifts at level 64 (1,464,320 certificates), the violations are exactly 1,024 configurations, all in the 16 class sets
    of the orbit a (1, 5, 9, 17, 33, 37, 49) mod 64 (section 110), 64 lifts each; the maximal excess outside the orbit is 72; over all 11,440
    nine-point class sets with 16 random lifts each (183,040 certificates) there is no violation and the maximal excess is 72.  The harness
    recomputes the orbit (16 x 128) and 60 random non-orbit class sets (60 x 128); the full counts are from the scratch run.
"""
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, coords, energy  # noqa: E402


def vand(C, co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def sigma(C, x):
    out = [0] * C.n
    for e, c in enumerate(x):
        if c:
            out = C.add(out, C.scal(c, C.mono(e * (1 + C.n // 2))))
    return out


def law(C, ks, check_norm=False):
    n, N = C.n, len(ks)
    eta, _ = coords(C, ks)
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    d5 = D5(C, ks)
    xs = [vand(C, eta, S) for S in itertools.combinations(range(N), 5)]
    S1 = [0] * n
    for x in xs:
        S1 = C.add(S1, x)
    assert C.val(d5) == 2 * C.val(S1), (ks, C.val(d5), C.val(S1))
    if check_norm:
        sumN = [0] * n
        for x in xs:
            sumN = C.add(sumN, C.mul(x, sigma(C, x)))
        assert C.val(C.add(d5, sumN)) is None
    return (C.val(d5) - 40 - 2 * Emin) // 2


# (1)
for n in (64, 128):
    C = Cyc(n)
    rng = random.Random(n + 5)
    for N in (7, 9):
        for _ in range(10):
            ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), N))
            law(C, ks, check_norm=(_ < 3))
seven, seven128, nine64, nine128 = [1, 9, 17, 49, 69, 97, 101], [1, 13, 61, 69, 73, 77, 125], [1, 9, 17, 25, 29, 33, 41, 49, 57], [1, 13, 29, 33, 61, 65, 93, 97, 125]
dil = lambda ks: [2 * k - 1 for k in ks]
assert law(Cyc(64), seven) == 44 and law(Cyc(128), dil(seven)) == 92 and law(Cyc(256), dil(dil(seven))) == 188
assert law(Cyc(128), seven128) == 76 and law(Cyc(64), nine64) == 64 and law(Cyc(128), nine128) == 152 and law(Cyc(256), dil(nine128)) == 304
print("(1) v(D_5) = 2 v(sum_S Vand(eta_S)) on 40 random and 7 extremal configurations; D_5 = -sum N(Vand) exact")

# (2)
C = Cyc(64)
n, N = 64, 7
orbit = sorted(set(tuple(sorted((a * k) % 64 for k in (1, 5, 9, 17, 33, 37, 49))) for a in range(1, 64, 4)))
assert len(orbit) == 16


def violations(cls):
    Emin = min(energy(S, n) for S in itertools.combinations(cls, 5))
    floor = n + 4 * N + Emin
    bound = 2 * n - (floor % n)
    cnt, mx = 0, -1
    for bits in itertools.product((0, 1), repeat=N):
        exc = C.val(C.G([k + n * b for k, b in zip(cls, bits)])) - floor
        mx = max(mx, exc)
        cnt += exc >= bound
    return cnt, mx


for cls in orbit:
    c, mx = violations(list(cls))
    assert c == 64 and mx == 112, (cls, c, mx)
rng = random.Random(115)
others = [cls for cls in itertools.combinations(range(1, 64, 4), 7) if tuple(cls) not in set(orbit)]
for cls in rng.sample(others, 60):
    c, mx = violations(list(cls))
    assert c == 0 and mx <= 72, (cls, c, mx)
print("(2) content bound: 64 violations in each of the 16 orbit class sets (max excess 112), none in 60 random others (max excess <= 72);"
      " full census (scratch content_census.py): 1,024 violations exactly, nine points none")
print("o026je OK")
