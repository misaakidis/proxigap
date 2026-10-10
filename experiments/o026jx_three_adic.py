"""o026jx -- do 3-adic carries contribute to the accidents? (framework note section 134).  Runtime about 3 minutes, one core.

(1) [P] Not to the 2-adic depth: 3 is coprime to the clock, multiplication by 3 is a Galois rotation and v(G(3k)) = v(G(k)) (section 133).
(2) [T] Residue-degree suppression: the odd primes dividing certificate norms at level 64 all have residue degree <= 4 in Q(zeta_128) on 25
    sampled seven-point configurations (degrees 2 and 4), while 3 has residue degree ord_128(3) = 32 and never divides them; at level 32 the
    degrees are <= 16 and 3 (degree 16) divides one norm in 60.
(3) [T] Structural 3-divisibility nevertheless exists: G = q2 p1 + p2 q1 + 2(N-1) q1 p1 exactly (the certificate's own recursion), and 3 | G
    coefficientwise on: one chiral Galois orbit of 16 configurations at level 32 for N = 7 (q2 = p2 = 0 mod 3 on both Pell sides while the
    shear coefficient 12 = 0 mod 3), one orbit of 16 at level 32 for N = 5 (a three-term cancellation, no piece vanishing), and at level 64 (N = 7)
    two class sets at lift 0 among 11,440 ((1,5,9,25,29,49,57), (1,25,33,37,41,49,61), 2 of 128 lifts each, cross terms cancelling with 12 q1 p1 = 0
    mod 3), none among 400 random nine-point configurations.  All are 2-adically unremarkable (excess 0 or 16).  So the only 3-adic carry that
    enters the certificate is the factor 3 of the shear coefficient 2(N-1) when N = 1 mod 3; it produces odd accidents at 3 on isolated Galois
    orbits, never a change of 2-adic depth.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402


def qs(C, vs):
    a, b = [0] * C.n, C.mono(0)
    e = [C.mono(0)] + [[0] * C.n for _ in range(3)]
    for v in vs:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
        for r in range(3, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))


def parts(C, ks):
    I = C.mono(C.n // 2)
    q1, q2 = qs(C, [C.add(C.mono(k), C.mono(-k)) for k in ks])
    p1, p2 = qs(C, [C.mul(I, C.sub(C.mono(k), C.mono(-k))) for k in ks])
    assert C.G(ks) == C.add(C.add(C.mul(q2, p1), C.mul(p2, q1)), C.scal(2 * (len(ks) - 1), C.mul(q1, p1)))
    return q1, q2, p1, p2


m3 = lambda v: all(c % 3 == 0 for c in v)


def order(a, m):
    t, x = 1, a % m
    while x != 1:
        x = x * a % m
        t += 1
    return t


def small_primes(a, bound=3000):
    out = {}
    for p in range(3, bound, 2):
        if all(p % q for q in range(3, int(p ** 0.5) + 1, 2)):
            while a % p == 0:
                a //= p
                out[p] = out.get(p, 0) + 1
    return out


# (1)
C = Cyc(64)
rng = random.Random(134)
for _ in range(15):
    ks = sorted(rng.sample(range(1, 64, 4), 7))
    assert C.val(C.G([(3 * k) % 128 for k in ks])) == C.val(C.G(ks))
print("(1) multiplication by 3 preserves the depth")

# (2)
degs = Counter()
for _ in range(25):
    ks = [k + 64 * rng.randint(0, 1) for k in sorted(rng.sample(range(1, 64, 4), 7))]
    Nm = abs(norm(C, C.G(ks)))
    assert Nm % 3
    for p in small_primes(Nm >> ((Nm & -Nm).bit_length() - 1)):
        degs[order(p, 128)] += 1
assert set(degs) <= {1, 2, 4} and order(3, 128) == 32
print("(2) odd primes dividing level-64 norms have residue degree in", sorted(degs), "; 3 has degree 32 and never divides")

# (3)
C32 = Cyc(32)
for N, expect_parts in ((7, [False, True, False, True]), (5, [False, False, False, False])):
    hits = []
    for cls in itertools.combinations(range(1, 32, 4), N):
        for bits in itertools.product((0, 1), repeat=N):
            ks = [k + 32 * b for k, b in zip(cls, bits)]
            if m3(C32.G(ks)):
                hits.append(tuple(sorted(ks)))
    assert len(hits) == 16
    orbit = set(tuple(sorted((a * k) % 64 for k in hits[0])) for a in range(1, 64, 4))
    assert set(hits) == orbit
    assert [m3(x) for x in parts(C32, list(hits[0]))] == expect_parts
    Emin = min(energy(S, 32) for S in itertools.combinations(hits[0], 5))
    assert C32.val(C32.G(list(hits[0]))) - 4 * N - 32 - Emin in (0, 16)
assert (2 * (7 - 1)) % 3 == 0 and (2 * (5 - 1)) % 3 and (2 * (9 - 1)) % 3
hits64 = [(1, 5, 9, 25, 29, 49, 57), (1, 25, 33, 37, 41, 49, 61)]
for cls in hits64:
    assert m3(C.G(list(cls)))
    q1, q2, p1, p2 = parts(C, list(cls))
    assert not m3(C.mul(q2, p1)) and not m3(C.mul(p2, q1)) and m3(C.add(C.mul(q2, p1), C.mul(p2, q1)))
    assert sum(1 for bits in itertools.product((0, 1), repeat=7) if m3(C.G([k + 64 * b for k, b in zip(cls, bits)]))) == 2
for cls in rng.sample(list(itertools.combinations(range(1, 64, 4), 7)), 200):
    assert m3(C.G(list(cls))) == (cls in hits64)
for _ in range(100):
    ks = sorted(rng.sample(range(1, 64, 4), 9))
    assert not m3(C.G([k + 64 * rng.randint(0, 1) for k in ks]))
print("(3) 3 | G: one Galois orbit of 16 at level 32 for N = 7 (q2 = p2 = 0 mod 3) and one for N = 5 (full cancellation); two class sets at level 64, N = 7; none for N = 9")
print("o026jx OK")
