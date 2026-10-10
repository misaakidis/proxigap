"""o026in -- the area of interest in the fold plane and fair darts (framework note section 98).  Runtime about 5 minutes
(the census of 20,000 + 3,000 + 3,000 + 1,024 certificates is regenerated with the seeds named below).

Area of interest.  The accident of excess >= e is the event that the certificate's vector lies within e ticks of the anti-certificate's axis
in the fold plane; for independent uniform legs on a line with residue field F_2 the Haar measure of {v(T) - v(D) >= e} is (2/3) 2^-e per digit.
Fair darts.  (1) [T] Uniform random integral elements of K = Q_2(zeta_{n/2}) (the channel field, pi_K = 4 ticks): the sum of an even number of
    random units has depth in {0, 4} mod 8 and P(v >= 4j) = 2^-j, one bit per 4 ticks.  On the conjugation-twisted line kappa(x) = -x/d the depth is
    4 mod 8 only and P(v >= 4 + 8j) = 2^-j: one bit per 8 ticks, the fair-dart law the parity law (section 66) allows.  20,000 darts each at level 64.
Census (excess = v(G) - 4N - n - E_min, N = 7 unless stated).
    (2) [T] Tier law exact: every configuration with an odd number of cheapest committees has excess 0 and every one with an even number has
        excess >= 8, in all four censuses (level 32 exhaustive 1024; level 64 seed 2, 20,000; level 128 seed 3, 3,000; level 64 N = 9 seed 4, 3,000).
    (3) [T] The body is not fair darts: at level 64 the counts of excess 8, 16, ..., 112 are
        [2698, 6117, 2351, 991, 446, 802, 96, 170, 140, 5, 0, 2, 1, 2] (peaks at 16 and 48, the skeleton's shape distribution), and the tail
        beyond excess 72 (one turn + 8) holds 10 of 20,000: a cliff.  At level 128 the counts of 8..128 are
        [277, 618, 286, 244, 129, 150, 70, 50, 18, 16, 3, 8, 2, 1, 0, 1]: no cliff within one turn in 3,000 draws, decay about one bit per
        12 ticks, slower than fair darts.
    (4) [M] Relative to the turn the tail thins with the level: P(excess >= n/2) = 2655/20000 at 64 and 99/3000 at 128;
        P(excess >= n) = 320/20000 at 64 and 1/3000 at 128.
    (5) [T] The dart is the unit part: with the skeleton excess' of the Cauchy-Binet determinant (section 87), u = excess - excess' on the
        first 600 configurations of the level-64 census and the first 300 of the level-128 census is 0 in 534/600 and 282/300 and otherwise in {4, 12, 20, 28}, always 4 mod 8
        (the parity law lives in the dart, the skeleton being 0 or 4 mod 8 by shape), so the randomness fair darts describe is in u, not in the excess.
"""
import itertools
import json
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hf_conjugation_parity import kappa  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402


def excess(C, ks):
    n, N = C.n, len(ks)
    Es = Counter(energy(S, n) for S in itertools.combinations(ks, 5))
    Emin = min(Es)
    return C.val(C.G(ks)) - 4 * N - n - Emin, Es[Emin], Emin


def census(n, N, count, seed):
    C = Cyc(n)
    classes = list(range(1, n, 4))
    rng = random.Random(seed)
    rows = []
    if count == 0:
        for cls in itertools.combinations(classes, N):
            for bits in itertools.product((0, 1), repeat=N):
                ks = [k + n * b for k, b in zip(cls, bits)]
                rows.append((ks,) + excess(C, ks))
    else:
        for _ in range(count):
            cls = rng.sample(classes, N)
            ks = sorted(k + n * rng.randint(0, 1) for k in cls)
            rows.append((ks,) + excess(C, ks))
    return C, rows


# (1)
n = 64
C = Cyc(n)
rng = random.Random(5)
rand_K = lambda: [rng.randint(-8, 7) if e % 4 == 0 else 0 for e in range(n)]
cnt = Counter()
for _ in range(20000):
    s = [0] * n
    for _ in range(2):
        u = rand_K()
        u[0] |= 1
        s = C.add(s, u)
    cnt[C.val(s)] += 1
assert set(k % 8 for k in cnt) == {0, 4}
tail = [sum(c for k, c in cnt.items() if k >= 4 * j) / 20000 for j in range(1, 5)]
assert all(abs(t - 2 ** -j) < 0.02 for j, t in enumerate(tail, 1)), tail
d = C.mono(4)
cnt = Counter()
for _ in range(20000):
    y = rand_K()
    x = C.sub(y, C.mul(d, kappa(C, y)))
    if C.val(x) is not None:
        cnt[C.val(x)] += 1
tot = sum(cnt.values())
assert set(k % 8 for k in cnt) == {4} and min(cnt) == 4
tail = [sum(c for k, c in cnt.items() if k >= 4 + 8 * j) / tot for j in range(1, 5)]
assert all(abs(t - 2 ** -j) < 0.02 for j, t in enumerate(tail, 1)), tail
print("(1) fair darts: K darts one bit per 4 ticks, twisted-line darts 4 mod 8 and one bit per 8 ticks")

# (2), (3), (4)
expected = {
    (64, 7): [2698, 6117, 2351, 991, 446, 802, 96, 170, 140, 5, 0, 2, 1, 2],
    (128, 7): [277, 618, 286, 244, 129, 150, 70, 50, 18, 16, 3, 8, 2, 1, 0, 1],
    (64, 9): [385, 883, 340, 250, 215, 108, 0, 2, 6],
    (32, 7): [0, 1024],
}
data = {}
for (nn, N, count, seed) in ((32, 7, 0, 1), (64, 7, 20000, 2), (128, 7, 3000, 3), (64, 9, 3000, 4)):
    Cn, rows = census(nn, N, count, seed)
    data[(nn, N)] = (Cn, rows)
    for ks, exc, cheapest, Emin in rows:
        assert (exc == 0) == (cheapest % 2 == 1) and exc % 8 == 0, (nn, N, ks, exc, cheapest)
    dist = Counter(exc for _, exc, _, _ in rows)
    got = [dist.get(8 * j, 0) for j in range(1, max(dist) // 8 + 1)]
    assert got == expected[(nn, N)], (nn, N, got)
print("(2) tier law exact in all four censuses; (3) excess distributions as recorded")
rows64 = data[(64, 7)][1]
rows128 = data[(128, 7)][1]
assert sum(1 for r in rows64 if r[1] >= 32) == 2655 and sum(1 for r in rows64 if r[1] >= 64) == 320
assert sum(1 for r in rows128 if r[1] >= 64) == 99 and sum(1 for r in rows128 if r[1] >= 128) == 1
assert sum(1 for r in rows64 if r[1] > 72) == 10
print("(4) P(exc >= n/2): 2655/20000 at 64, 99/3000 at 128; P(exc >= n): 320/20000, 1/3000; beyond one turn + 8 at level 64: 10")

# (5)
U_EXPECTED = {64: {0: 534, 4: 34, 12: 23, 20: 6, 28: 3}, 128: {0: 282, 4: 10, 12: 6, 20: 1, 28: 1}}
for nn, lim in ((64, 600), (128, 300)):
    Cn, rows = data[(nn, 7)]
    u = Counter()
    for ks, exc, cheapest, Emin in rows[:lim]:
        excp = (Cn.val(D5(Cn, ks)) - 40 - 2 * Emin) // 2
        assert exc >= excp
        u[exc - excp] += 1
    assert dict(u) == U_EXPECTED[nn], (nn, dict(u))
    assert all(k % 8 == 4 for k in u if k)
print("(5) u = excess - skeleton: zero in 534/600 (level 64) and 282/300 (level 128), otherwise 4 mod 8 and at most 28 in the subsamples")
print("o026in OK")
