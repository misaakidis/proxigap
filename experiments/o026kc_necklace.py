"""o026kc -- accidents as bitstrings: the 16-bit necklace, its dyadic autocorrelation, and the symmetry and periodicity of the depth
(framework note section 139).  Runtime about 3 minutes, one core.  Level 64; dlog = discrete logarithm base 5 on the chiral residues mod 64.

(1) [P] The chiral residues k = 1 mod 4 (mod 64) are 5^a, a in Z/16: a class set is a 16-bit word of weight 7, the chiral Galois group is rotation of
    the word, and the pair energy is 2^v2(k_i - k_j) = 2^(2 + v2(d)) with d the necklace distance of the two bits.  A quarter-turn pair (k, k + 32) is two
    antipodal bits (distance 8); the fold merges antipodal positions; the exact zero of section 132 is two antipodal bit-pairs.  The deep orbit of section
    110 is the necklace 1100101011001000 (positions 0,1,4,6,8,9,12), one bit away from period 8, with three antipodal pairs.
(2) [T] Dyadic profile (pairs at odd distance, 2 mod 4, 4 mod 8, 8): over all 11,440 class sets (scratch content_event_64_7.jsonl) the skeleton is a
    function of the profile in 22 of 25 profiles; the three others are split exactly by position parity (= the class mod 8): two antipodal pairs at
    equal parity give skeleton 16 / 36 (unequal: 8 / 24) for profiles (10,6,3,2) / (12,6,1,2), and for (12,6,2,1) a 3:2 parity split of the five single
    bits gives 8, a 4:1 split gives 16.  The harness recomputes 40 class sets per ambiguous profile.
(3) [T] Correlation of the skeleton with the necklace autocorrelation at shift s over all class sets: +0.577 at s = 8 and |corr| < 0.09 at s = 1..7 (scratch);
    the harness checks > 0.4 and < 0.2 on 600 random class sets: the only periodicity the depth sees is the half-turn.
"""
import itertools
import json
import random
import statistics
import sys
from collections import Counter, defaultdict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n = 64
C = Cyc(n)
dlog = {pow(5, a, 64): a for a in range(16)}
v2 = lambda a: (a & -a).bit_length() - 1
assert sorted(dlog) == list(range(1, 64, 4))
rng = random.Random(139)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def skeleton(cls):
    eta, _ = coords(C, list(cls))
    s = [0] * n
    for S in itertools.combinations(range(7), 5):
        s = C.add(s, vand(eta, S))
    return C.val(s) - 20 - min(energy(S, n) for S in itertools.combinations(cls, 5))


def profile(cls):
    c = [0, 0, 0, 0]
    for a, b in itertools.combinations(cls, 2):
        c[v2((dlog[a] - dlog[b]) % 16)] += 1
    return tuple(c)


def word(cls):
    w = 0
    for k in cls:
        w |= 1 << dlog[k]
    return w


def autocorr(w, s):
    c = sum(1 for i in range(16) if (w >> i) & 1 and (w >> ((i + s) % 16)) & 1)
    return c // 2 if s == 8 else c


# (1)
allc = list(itertools.combinations(range(1, n, 4), 7))
for cls in rng.sample(allc, 100):
    for a, b in itertools.combinations(cls, 2):
        assert 2 ** v2((a - b) % 64) == 2 ** (2 + v2((dlog[a] - dlog[b]) % 16))
        assert ((b - a) % 64 == 32) == ((dlog[a] - dlog[b]) % 16 == 8)
    w = word(cls)
    assert word(tuple(sorted((5 * k) % 64 for k in cls))) == ((w << 1) | (w >> 15)) & 0xFFFF      # Galois = rotation
orbit = (1, 5, 9, 17, 33, 37, 49)
assert format(word(orbit), '016b')[::-1] == '1100101011001000' and autocorr(word(orbit), 8) == 3
print("(1) necklace model: energy = 2^(2 + v2(distance)), Galois = rotation, quarter-turn pair = antipodal bits; deep orbit 1100101011001000")

# (2)
groups = defaultdict(list)
for cls in allc:
    groups[profile(cls)].append(cls)
assert len(groups) == 25
def parity_key(cls):
    pos = sorted(dlog[k] for k in cls)
    pairs8 = sorted(i % 2 for i in pos if (i + 8) % 16 in pos and i < 8)
    singles = sorted(i % 2 for i in pos if (i + 8) % 16 not in pos)
    return tuple(pairs8), tuple(singles)
expect = {(10, 6, 3, 2): lambda pk: 16 if pk[0][0] == pk[0][1] else 8,
          (12, 6, 1, 2): lambda pk: 36 if pk[0][0] == pk[0][1] else 24,
          (12, 6, 2, 1): lambda pk: 16 if min(pk[1].count(0), pk[1].count(1)) == 1 else 8}
for prof, rule in expect.items():
    for cls in rng.sample(groups[prof], 40):
        assert skeleton(cls) == rule(parity_key(cls)), (prof, cls)
for prof, skel_exp in (((10, 4, 4, 3), 44), ((12, 5, 3, 1), 0), ((6, 9, 4, 2), 36)):
    for cls in rng.sample(groups[prof], 6):
        assert skeleton(cls) == skel_exp
print("(2) skeleton = f(dyadic profile, parity pattern): three ambiguous profiles split by position parity as stated; determined profiles rechecked")

# (3)
sample = rng.sample(allc, 600)
sk = [skeleton(cls) for cls in sample]
def corr(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / ((sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** .5)
cs = {s: corr([autocorr(word(cls), s) for cls in sample], sk) for s in range(1, 9)}
assert cs[8] > 0.4 and all(abs(cs[s]) < 0.2 for s in range(1, 8)), cs
print("(3) skeleton correlates only with the antipodal autocorrelation:", {s: round(c, 3) for s, c in cs.items()})
print("o026kc OK")
