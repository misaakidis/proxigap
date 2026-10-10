"""o026kd -- the harmonic of a configuration and when subharmonics collide (framework note section 140).  Runtime about 2 minutes, one core.
Level 64; necklace coordinates a = dlog_5(k) in Z/16 (section 139); the Fourier modes r of Z/16 come in dyadic octaves v2(r) = 0, 1, 2, 3 and DC.

(1) [P]/[T] The dyadic power spectrum P_t = sum over modes r with v2(r) = t of |w^(r)|^2 (t = 0..3) plus the DC term N^2 determines and is determined by
    the dyadic profile (pairs at distance classes v2(d) = 0..3) of section 139: a bijection on all 11,440 class sets (25 profiles, 25 spectra); the deep
    orbit (1,5,9,17,33,37,49) has spectrum (8, 20, 26, 9, 49).  So the skeleton is a function of the necklace's harmonic content by octave plus parity.
(2) [P]/[T] Collision schedule: two bits at necklace distance d with v2(d) = t are antipodal (differ by the half turn 64 on the 128-clock) exactly after
    fold 4 - t and coincident from fold 5 - t on, for every pair of 300 class sets.  The number of pairs colliding at fold s is the profile count c_{5-s}.
(3) [T] Death = the first fold at which two disjoint antipodal pairs exist on the folded multiset (section 132): predicted from the folded multiset's
    antipodal matching and equal to the measured first exact zero on 200 class sets.
"""
import cmath
import itertools
import random
import sys
from collections import Counter, defaultdict
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
dlog = {pow(5, a, 64): a for a in range(16)}
v2 = lambda a: (a & -a).bit_length() - 1
rng = random.Random(140)


def profile(cls):
    c = [0, 0, 0, 0]
    for a, b in itertools.combinations(cls, 2):
        c[v2((dlog[a] - dlog[b]) % 16)] += 1
    return tuple(c)


def spectrum(cls):
    pos = [dlog[k] for k in cls]
    P = [0.0] * 5
    for r in range(16):
        amp = sum(cmath.exp(2j * cmath.pi * a * r / 16) for a in pos)
        P[4 if r == 0 else v2(r)] += abs(amp) ** 2
    return tuple(round(x, 6) for x in P)


# (1)
allc = list(itertools.combinations(range(1, n, 4), 7))
p2s, s2p = defaultdict(set), defaultdict(set)
for cls in allc:
    p, s = profile(cls), spectrum(cls)
    p2s[p].add(s)
    s2p[s].add(p)
assert len(p2s) == len(s2p) == 25 and all(len(v) == 1 for v in p2s.values()) and all(len(v) == 1 for v in s2p.values())
assert spectrum((1, 5, 9, 17, 33, 37, 49)) == (8.0, 20.0, 26.0, 9.0, 49.0) and profile((1, 5, 9, 17, 33, 37, 49)) == (10, 4, 4, 3)
print("(1) dyadic profile <-> dyadic power spectrum is a bijection (25 <-> 25); deep orbit spectrum (8, 20, 26, 9, 49)")

# (2)
for cls in rng.sample(allc, 300):
    for a, b in itertools.combinations(cls, 2):
        t = v2((dlog[a] - dlog[b]) % 16)
        for s in range(6):
            pa, pb = (2 ** s * a) % M2, (2 ** s * b) % M2
            assert ((pa - pb) % M2 == 64) == (s == 4 - t) and (pa == pb) == (s >= 5 - t)
print("(2) bits at distance class t are antipodal exactly at fold 4 - t and coincident from fold 5 - t")


# (3)
def death(ks):
    return next(s for s in range(7) if C.val(C.G([(2 ** s * k) % M2 for k in ks])) is None)


def predicted(cls):
    for s in range(1, 7):
        folded = Counter((2 ** s * k) % M2 for k in cls)
        if sum(min(folded[x], folded[(x + 64) % M2]) for x in folded if x < (x + 64) % M2) >= 2:
            return s


for cls in rng.sample(allc, 200):
    assert death(list(cls)) == predicted(cls), cls
print("(3) death fold = first fold with two disjoint antipodal pairs on the folded multiset, 200/200")
print("o026kd OK")
