"""o026jv -- the fold chain: how many folds a configuration survives, the depth ladder along the chain, and the exact death criterion
(framework note section 132).  Runtime about 3 minutes, one core.  Conventions of o026ig; the j-th fold of a configuration ks at level n
is the configuration 2^j k mod 2n at the same level (section 130's one-level reading of the lower level).

(1) [T] Level 64: every class set dies (G = 0) at fold 1 if it has >= 2 quarter-turn pairs and at fold 2 if it has <= 1 (1,500 sampled in the
    scratch run, 300 here); along every surviving step the octave identity v(G(2k)) = 2 v(G(k)) - n holds exactly.
(2) [T] Which folded multisets kill the certificate: (x, -x, y, -y) and (x, x, -x, -x) vanish (15/15 each); (x, x, -x), (x, x, x), (x, x, x, -x),
    a single antipodal pair, a repeated point, and (x, x, x, x, -x) do not (0/15 each).  Criterion: two DISJOINT antipodal pairs.
(3) [T] Level 128: the death fold equals the first fold at which the folded multiset contains two disjoint antipodal pairs, on 60 random class
    sets (deaths at folds 1..4; the naive pigeonhole "forced at fold 3" is false because folded points may coincide and coincidences do not
    kill).  Dilated level-64 class sets (k -> 2k - 1) die at the SAME fold index as their originals (a finest-octave pair stays finest), with the
    octave identity holding along surviving steps except for occasional deviations of exactly -n (7 of 105 steps in the scratch run).
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def chain(C, ks, folds):
    return [C.val(C.G([(2 ** j * k) % (2 * C.n) for k in ks])) for j in range(folds)]


def disjoint_antipodal_pairs(pts, M2):
    cnt = Counter(pts)
    return sum(min(cnt[s], cnt[(s + M2 // 2) % M2]) for s in cnt if s < (s + M2 // 2) % M2)


# (1)
n = 64
C = Cyc(n)
rng = random.Random(132)
for cls in rng.sample(list(itertools.combinations(range(1, n, 4), 7)), 300):
    ks = list(cls)
    pairs = sum(1 for a, b in itertools.combinations(ks, 2) if (b - a) % 64 == 32)
    ch = chain(C, ks, 4)
    death = next(j for j, v in enumerate(ch) if v is None)
    assert death == (1 if pairs >= 2 else 2), (cls, pairs, ch)
    for j in range(death - 1):
        assert ch[j + 1] == 2 * ch[j] - n, (cls, ch)
print("(1) level 64: death at fold 1 (>= 2 pairs) or 2 (<= 1 pair); octave identity exact along surviving steps, 300 class sets")

# (2)
rng = random.Random(21)
Z = lambda ks: C.val(C.G(ks)) is None
for _ in range(15):
    pts = rng.sample(range(1, n, 4), 7)
    x, y = pts[5], pts[6]
    assert Z([x, x, x + n, x + n] + pts[:3]) and Z([x, x + n, y, y + n] + pts[:3])
    assert not Z([x, x, x + n] + pts[:4]) and not Z([x, x, x] + pts[:4]) and not Z([x, x, x, x + n] + pts[:3])
    assert not Z([x, x + n] + pts[:5]) and not Z([x, x] + pts[:5]) and not Z([x, x, x, x, x + n] + pts[:2])
print("(2) the certificate of a multiset vanishes iff it has two disjoint antipodal pairs (eight patterns, 15 draws each)")

# (3)
n2, M22 = 128, 256
C2 = Cyc(n2)
rng = random.Random(13)
allc = list(itertools.combinations(range(1, n2, 4), 7))
deaths = Counter()
for cls in rng.sample(allc, 60):
    ks = list(cls)
    ch = chain(C2, ks, 8)
    death = next(j for j, v in enumerate(ch) if v is None)
    crit = next(j for j in range(8) if disjoint_antipodal_pairs([(2 ** j * k) % M22 for k in ks], M22) >= 2)
    assert death == crit, (cls, death, crit)
    deaths[death] += 1
assert max(deaths) >= 4
rng = random.Random(12)
dev = Counter()
for cls in rng.sample(list(itertools.combinations(range(1, n, 4), 7)), 40):
    pairs = sum(1 for a, b in itertools.combinations(cls, 2) if (b - a) % 64 == 32)
    ch = chain(C2, [2 * k - 1 for k in cls], 4)
    death = next(j for j, v in enumerate(ch) if v is None)
    assert death == (1 if pairs >= 2 else 2), (cls, ch)
    for j in range(death - 1):
        dev[ch[j + 1] - (2 * ch[j] - n2)] += 1
assert set(dev) <= {0, -n2}
print("(3) level 128: death fold = first fold with two disjoint antipodal pairs (60 class sets, deaths", dict(sorted(deaths.items())), "); dilated class sets keep their death index; deviations", dict(dev))
print("o026jv OK")
