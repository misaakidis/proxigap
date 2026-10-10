"""o026it -- the pair-sum ceiling: exhaustive slack census, the cap as a native-level effect, and two refuted cancellation mechanisms
(framework note section 104).  Runtime about 5 minutes.  Conventions of o026ig (classes range(1, n, 4), lifts k + n).

slack := n + P_all + 20 - v(G), P_all = sum over all pairs of v(eta_i - eta_j); the visibility bound v(G) <= n + P_all + 20 is slack >= 0.

(1) [T] Exhaustive over class sets (lift k < n): level 32, N = 7: slack 98 on all 8; level 64, N = 7: slack >= 66 on all 11,440 (min 66 once,
    then 74, 82, 82, then 98 on 1,156), max 162; level 64, N = 9: slack >= 248 on all 11,440 (1,152 at 248), max 328.  On the deep seven-point
    family (excess >= 80) slack = 178 - excess exactly: the whole deep tail is one shape with varying lifts.
(2) [T] The cap is a native-level effect: over all 128 lifts of the deep shape at level 64 the excess takes 48 (64 lifts), 80 (32), 96 (16),
    104 (8), 112 (8), u = excess - skeleton up to 68 and slack down to 66; the same shape dilated to level 128 has u <= 12 and slack >= 218;
    the level-128 extremal seven-point shape has u <= 4 (slack >= 162); the extremal nine-point shapes have u = 0 on all 512 lifts at levels 64
    and 128 (slack >= 328, 440).
(3) [T] Two mechanisms for the cancellation between adjacent committees S and S' = S - a + b are refuted on 40 random level-64 configurations
    (1,322 tied pairs): the gain v(t_S +- t_S') - v(t_S) reaches 88 with E(a, b) = 6 = min_c E(a, c) (swapped points as far apart as possible),
    and among the 47 pairs with gain >= 48 only 7 are Galois-conjugate committees.
"""
import itertools
import json
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gx_committee_expansion import weight  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402


def pe(C, a, b):
    return C.val(C.sub(C.add(C.mono(a), C.mono(-a)), C.add(C.mono(b), C.mono(-b))))


def slack_of(C, ks):
    n = C.n
    P = sum(pe(C, a, b) for a, b in itertools.combinations(ks, 2))
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    vG = C.val(C.G(ks))
    return n + P + 20 - vG, vG - 4 * len(ks) - n - Emin, P, Emin


# (1)
for n, N, expect_min, expect_max, cnt_min in ((32, 7, 98, 98, 8), (64, 7, 66, 162, 1), (64, 9, 248, 328, 1152)):
    C = Cyc(n)
    sl = Counter()
    deep = []
    for cls in itertools.combinations(range(1, n, 4), N):
        s, exc, P, Emin = slack_of(C, list(cls))
        sl[s] += 1
        if N == 7 and exc >= 80:
            deep.append((s, exc))
    assert min(sl) == expect_min and max(sl) == expect_max and sl[expect_min] == cnt_min, (n, N, min(sl), max(sl), sl[min(sl)])
    if (n, N) == (64, 7):
        assert sorted(sl.items())[:4] == [(66, 1), (74, 1), (82, 2), (98, 1156)]
        assert deep and all(s + exc == 178 for s, exc in deep)
    print(f"(1) level {n} N={N}: slack in [{min(sl)}, {max(sl)}] over {sum(sl.values())} class sets")


# (2)
def scan(n, base):
    C = Cyc(n)
    base = [k % n for k in base]
    Emin = min(energy(S, n) for S in itertools.combinations(base, 5))
    P = sum(pe(C, a, b) for a, b in itertools.combinations(base, 2))
    skel = (C.val(D5(C, base)) - 40 - 2 * Emin) // 2
    ex, smin = Counter(), 10 ** 9
    for bits in itertools.product((0, 1), repeat=len(base)):
        ks = [k + n * b for k, b in zip(base, bits)]
        vG = C.val(C.G(ks))
        ex[vG - 4 * len(ks) - n - Emin] += 1
        smin = min(smin, n + P + 20 - vG)
    return skel, dict(ex), max(ex) - skel, smin


seven = [1, 9, 17, 49, 69, 97, 101]
assert scan(64, seven) == (44, {48: 64, 80: 32, 96: 16, 104: 8, 112: 8}, 68, 66)
assert scan(128, [2 * k - 1 for k in seven])[2:] == (12, 218)
assert scan(128, [1, 13, 61, 69, 73, 77, 125])[2:] == (4, 162)
assert scan(64, [1, 9, 17, 25, 29, 33, 41, 49, 57])[2:] == (0, 328)
assert scan(128, [1, 13, 29, 33, 61, 65, 93, 97, 125])[2:] == (0, 440)
print("(2) cap u = 68 only at the deep shape's native level 64; u <= 12 at 128; nine-point extremals u = 0 on all lifts")

# (3)
n = 64
C = Cyc(n)
rng = random.Random(21)
units = list(range(1, 2 * n, 2))


def galois_related(S, S2):
    s2 = set(x % (2 * n) for x in S2) | set((x + n) % (2 * n) for x in S2)
    return any(all((t * x) % (2 * n) in s2 for x in S) for t in units)


rows = []
for _ in range(40):
    ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7))
    terms = {S: C.mul(C.G(list(S)), weight(C, ks, S)) for S in itertools.combinations(ks, 5)}
    for S in terms:
        for a in S:
            for b in ks:
                if b in S:
                    continue
                S2 = tuple(sorted(set(S) - {a} | {b}))
                if S2 < S or C.val(terms[S]) != C.val(terms[S2]):
                    continue
                g = max(C.val(C.add(terms[S], terms[S2])), C.val(C.sub(terms[S], terms[S2]))) - C.val(terms[S])
                rest = [c for c in S if c != a]
                rows.append((g, pe(C, a, b), min(pe(C, a, c) for c in rest), galois_related(S, S2)))
assert len(rows) == 1322
assert max(g for g, Eab, Eac, _ in rows if Eab == 6 and Eac == 6) == 88
big = [r for r in rows if r[0] >= 48]
assert len(big) == 47 and sum(1 for r in big if r[3]) == 7
print("(3) two-committee gain not controlled by swap closeness (88 at E(a,b)=E(a,c)=6) nor by Galois conjugacy (7 of 47 deep pairs)")
print("o026it OK")
