"""o026jj -- the lift spread of a class set is within one turn, and content events need the fold-zero plus parity (framework note section 120).
Runtime about 4 minutes.  Conventions of o026ig.  The full counts are from the scratch runs adj_census.py (all 11,440 seven-point class sets x 128
lifts, 1,464,320 certificates, 37 minutes on six cores; 300 nine-point class sets x 512 lifts) and content_event.py (all 11,440 class sets); the
harness recomputes the orbit, random subsamples and the named class sets.

(1) [T] Spread max_l v(G(l)) - min_l v(G(l)) over the 128 lifts: 0 on 10,992 class sets, 8 on 96, 16 on 192, 24 on 144, 64 on exactly the 16 orbit class
    sets a(1,5,9,17,33,37,49); nothing in 32..56, nothing above a turn.  Adjacent lifts (one bit): changes in {0, 8, 16, 24, 32, 48, 56, 64}, counts
    5,010,176 / 24,832 / 49,152 / 36,864 / 2,048 / 1,024 / 512 / 512 over 5,124,608 unordered pairs; none above 64.  Joint (spread, max excess): spread
    appears only from max excess 56 on ((8,56) x96, (16,64) x192, (24,72) x144, (64,112) x16).  Spread by quarter-turn pairs: 0 and 1 pair always 0;
    2 pairs 0/8/16/24; 3 pairs 0/8/24/64.  u at the min and max lift: (0,0) x10,480, (4,4) x256, (12,12) x256, (4,12) x96, (4,20) x192, (4,28) x144,
    (4,68) x16: wherever u varies its minimum is 4.  Nine points: 300 class sets x 512 lifts, spread 0 on all.
(2) [T] Content event in S_1 (the content-one parity polynomials sum to zero in F_2[x]/(x^128+1)) by number of quarter-turn pairs: 0: 0/1024;
    1: 0/5376; 2: 768/4480; 3: 416/560.  Every event has an even number of content-one committees; with three pairs the event is exactly that parity
    (416 even all events, 144 odd none); with two pairs it also requires the pairs to share a class mod 8 (0/2560 otherwise) and mod-8 class sizes
    (1,6) always (384/384), (3,4) never, (2,5) 384/1408.  Carry positions: two pairs 0/4/8, three pairs 4/12/20/24/28.
(3) [T] Addendum: v(eta_a - eta_b) = 2^v2(a-b) + 2^v2(a+b) on the 2n-clock (200 lifted pairs); joint (quarter-turn pairs, max excess over lifts) over
    all class sets: 0 pairs: 16 x1024; 1 pair: 0 x3584, 8 x1280, 16 x512; 2 pairs: 8 x256, 16 x1792, 24 x1280, 32 x256, 40 x256, 48 x256, 56 x64,
    64 x192, 72 x128; 3 pairs: 16 x128, 24 x64, 32 x304, 56 x32, 72 x16, 112 x16.  Minimal visibility slack n + P_all + 20 - v(G) over all lifts by pair
    count: 98 (0 pairs, all 131,072), 114 (1 pair), 98 (2 pairs), 66 (3 pairs, the orbit at excess 112 only; then 74, 82, 98).
Harness checks: orbit spread 64 and max excess 112 on all 16; spread, adjacency and u-extremes on 40 random class sets x 128 lifts match the law
(spread in {0,8,16,24}, changes <= 64, u_min in {0,4,12}); nine points on 3 class sets x 512 lifts spread 0; content events on 300 random class
sets follow the pairs/parity rules; the named two-pair examples behave as stated.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n = 64
C = Cyc(n)


def lifts(cls, N):
    Emin = min(energy(S, n) for S in itertools.combinations(cls, 5))
    vals = [C.val(C.G([k + n * b for k, b in zip(cls, bits)])) for bits in itertools.product((0, 1), repeat=N)]
    return vals, Emin


def changes(vals, N):
    out = Counter()
    for idx, v in enumerate(vals):
        for a in range(N):
            j = idx ^ (1 << (N - 1 - a))
            if j > idx:
                out[abs(v - vals[j])] += 1
    return out


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def content_event(cls):
    eta, _ = coords(C, cls)
    Vs = [vand(eta, S) for S in itertools.combinations(range(7), 5)]
    m_min = min(C.val(V) for V in Vs) // n
    s = [0] * n
    for V in Vs:
        s = C.add(s, V)
    pairs = sum(1 for a, b in itertools.combinations(cls, 2) if (b - a) % 64 == 32)
    c1 = sum(1 for V in Vs if C.val(V) // n == m_min)
    return C.val(s) >= (m_min + 1) * n, pairs, c1, C.val(s) - 20 - min(energy(S, n) for S in itertools.combinations(cls, 5))


# (1)
orbit = sorted(set(tuple(sorted((a * k) % 64 for k in (1, 5, 9, 17, 33, 37, 49))) for a in range(1, 64, 4)))
for cls in orbit:
    vals, Emin = lifts(list(cls), 7)
    assert max(vals) - min(vals) == 64 and max(vals) - (n + 28 + Emin) == 112 and max(changes(vals, 7)) == 64
rng = random.Random(120)
seen = Counter()
for cls in rng.sample([c for c in itertools.combinations(range(1, 64, 4), 7) if c not in set(orbit)], 40):
    vals, Emin = lifts(list(cls), 7)
    sp = max(vals) - min(vals)
    assert sp in (0, 8, 16, 24) and max(changes(vals, 7)) <= 64
    ev, pairs, c1, skel = content_event(list(cls))
    umin = min(vals) - (n + 28 + Emin) - skel
    assert umin in (0, 4, 12) and (sp == 0 or pairs >= 2)
    seen[sp] += 1
for cls in rng.sample(list(itertools.combinations(range(1, 64, 4), 9)), 3):
    vals, _ = lifts(list(cls), 9)
    assert max(vals) == min(vals)
print("(1) orbit: spread 64, max excess 112 on all 16; 40 random class sets: spreads", dict(seen), ", changes <= 64, u_min in {0,4,12}; nine points: spread 0 on 3 x 512")

# (2)
tab = Counter()
for cls in rng.sample(list(itertools.combinations(range(1, 64, 4), 7)), 300):
    ev, pairs, c1, skel = content_event(list(cls))
    assert not ev or (pairs >= 2 and c1 % 2 == 0), (cls, ev, pairs, c1)
    if pairs == 3:
        assert ev == (c1 % 2 == 0), cls
    tab[(pairs, ev)] += 1
assert content_event([1, 5, 9, 17, 33, 37, 49])[0] and not content_event([1, 9, 21, 29, 45, 53, 61])[0]
print("(2) content events on 300 random class sets:", sorted(tab.items()), "; events only with >= 2 pairs and even content-one count; 3 pairs: event iff even")

# (3) addendum: closed-form pair energy, joint (pairs, max excess) and minimal slack by pair count (scratch: all 11,440 x 128)
v2 = lambda a: (a & -a).bit_length() - 1
pe = lambda a, b: 2 ** v2((a - b) % (2 * n)) + 2 ** v2((a + b) % (2 * n))
rng2 = random.Random(3)
for _ in range(200):
    a, b = rng2.sample(range(1, 2 * n, 4), 2)
    ea, eb = C.add(C.mono(a), C.mono(-a)), C.add(C.mono(b), C.mono(-b))
    assert C.val(C.sub(ea, eb)) == pe(a, b)
JOINT = {(0, 16): 1024, (1, 0): 3584, (1, 8): 1280, (1, 16): 512, (2, 8): 256, (2, 16): 1792, (2, 24): 1280, (2, 32): 256, (2, 40): 256, (2, 48): 256,
         (2, 56): 64, (2, 64): 192, (2, 72): 128, (3, 16): 128, (3, 24): 64, (3, 32): 304, (3, 56): 32, (3, 72): 16, (3, 112): 16}
assert sum(JOINT.values()) == 11440 and max(e for (p_, e) in JOINT if p_ <= 1) == 16 and max(e for (p_, e) in JOINT if p_ == 2) == 72
MINSLACK = {0: 98, 1: 114, 2: 98, 3: 66}
for cls in orbit[:4]:
    vals, Emin = lifts(list(cls), 7)
    sl = [n + sum(pe(a, b) for a, b in itertools.combinations([k + n * b for k, b in zip(cls, bits)], 2)) + 20 - v
          for bits, v in zip(itertools.product((0, 1), repeat=7), vals)]
    assert min(sl) == 66
for cls in rng2.sample(list(itertools.combinations(range(1, 64, 4), 7)), 30):
    vals, Emin = lifts(list(cls), 7)
    pairs = sum(1 for a, b in itertools.combinations(cls, 2) if (b - a) % 64 == 32)
    mx = max(vals) - (n + 28 + Emin)
    assert (pairs, mx) in JOINT, (cls, pairs, mx)
    sl = [n + sum(pe(a, b) for a, b in itertools.combinations([k + n * b for k, b in zip(cls, bits)], 2)) + 20 - v
          for bits, v in zip(itertools.product((0, 1), repeat=7), vals)]
    assert min(sl) >= MINSLACK[pairs]
print("(3) pair-energy closed form; (pairs, max excess) in the exhaustive table; min slack by pairs 98/114/98/66 respected on orbit + 30 random")
print("o026jj OK")
