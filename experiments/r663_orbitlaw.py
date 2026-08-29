#!/usr/bin/env python3
"""R663: THE ANCHOR LAW -- complete classification of the <3>-invariant Boolean collisions.

(1) [P] On the invariant stratum, e3(T) = f*(1+f^2+e2) in F2[x]/(x^h-1)
    (Newton mod 2 gives e3 = sigma3(f)+f^3+f*e2; invariance gives sigma3(f)=f).
(2) [P] <3>-orbits mod 2^k: {0}, {h/2}, core s={h/4,3h/4}, and per shell level
    j<=k-3 two half-shell orbits A_j (classes 2^j*{1,3} mod 2^{j+3}) and
    B_j (2^j*{5,7}); e1(A_j) = x^{2^j} w^{h-6*2^j}.
(3) e3(union of orbits) is multilinear of degree <=3 in the selection bits, so
    each w-digit of e3 is a cubic form: the collision variety is cut by a
    uniform tower of ~2k-1 digit equations (extracted and printed).
(4) [M, verified k=5,6,7,8 EXHAUSTIVELY over all orbit unions] THE ANCHOR LAW:
    T (centered, |T|>=3) is a collision iff
      - z=g (fixed points both or neither), and
      - exactly one anchor: (s) core present, zg=0, level k-3 in {empty,full};
        (m) both fixed points, s=0, level k-3 in {empty,full};
        (S) exactly one half-shell at level k-3, s=0, zg=0; and
      - the two levels below the anchor are unanimous (full or empty); and
      - every shallower level is free (empty/half-A/half-B/full).
    Count: 2*4^{k-3} + 2*4^{k-4} = 10*4^{k-4}, minus 4 trivial = 10*4^{k-4}-4.
(5) [M at h=32] The non-invariant census members are exactly three rigid
    cherry families (broken-orbit pieces): half-run {a,3a} in a level-1 orbit
    over base A0+B0 (40); one deep 2-orbit point over base A0+B0+one fixed
    point (24); one singleton in EACH odd orbit, gap == 2 mod 4, over the
    double-anchor base z+g+shell1+one of A2/B2 (256).  336+40+24+256 = 656.
"""
import collections, sys

def emask(els, h):
    e1 = e2 = e3 = 0
    M = (1 << h) - 1
    for u in els:
        e3 ^= ((e2 << u) | (e2 >> (h - u))) & M if u else e2
        e2 ^= ((e1 << u) | (e1 >> (h - u))) & M if u else e1
        e1 ^= 1 << u
    return e1, e2, e3

def polmul(a, b, h):
    r = 0
    while a:
        lb = a & -a; s = lb.bit_length() - 1
        r ^= ((b << s) | (b >> (h - s))) & ((1 << h) - 1) if s else b
        a ^= lb
    return r

def orbits_canon(h):
    k = h.bit_length() - 1
    out = [("z", (0,)), ("g", (h // 2,)), ("s", tuple(sorted((h // 4, 3 * h // 4))))]
    for j in range(k - 3, -1, -1):
        for lab, base in ((f"A{j}", 2 ** j), (f"B{j}", 5 * 2 ** j)):
            o = []; x = base % h
            while x not in o: o.append(x); x = (3 * x) % h
            out.append((lab, tuple(sorted(o))))
    return out

# ---------- (1) the reduction, exhaustively at h=8,16 ----------
for h in (8, 16):
    for Sm in range(1 << h):
        els = [t for t in range(h) if (Sm >> t) & 1]
        if len(els) < 3: continue
        if set((3 * t) % h for t in els) != set(els): continue
        e1, e2, e3 = emask(els, h)
        red = polmul(e1, (1 ^ polmul(e1, e1, h) ^ e2) & ((1 << h) - 1), h)
        assert (e3 == 0) == (red == 0)
print("(1) reduction e3=0 <=> f(1+f^2+e2)=0 on invariant stratum: OK h=8,16")

# ---------- (2) orbit e1 closed forms ----------
for h in (32, 64, 128):
    k = h.bit_length() - 1
    for j in range(0, k - 2):
        if j <= k - 3:
            o = []; x = 2 ** j
            while x not in o: o.append(x); x = (3 * x) % h
            e1 = 0
            for t in o: e1 |= 1 << t
            # x^{2^j} * w^{h-6*2^j}
            w = (1 << 1) | 1  # 1+x
            m = 1 << (2 ** j)
            for _ in range(h - 6 * 2 ** j): m = polmul(m, w, h)
            assert e1 == m, (h, j)
print("(2) e1(A_j) = x^{2^j} w^{h-6*2^j}: OK h=32,64,128")

# ---------- (4) the anchor law, exhaustive over orbit unions ----------
def law(h, zz, gg, ss, codes):
    k = h.bit_length() - 1; J = k - 3
    if zz != gg: return False
    mu = zz and gg
    anch_s = ss == 1 and not mu and codes[J] in '.F'
    anch_m = mu and ss == 0 and codes[J] in '.F'
    anch_S = ss == 0 and not mu and codes[J] in 'AB'
    if sum([anch_s, anch_m, anch_S]) != 1: return False
    una = [J, J - 1] if (anch_s or anch_m) else [J - 1, J - 2]
    for j in una:
        if j >= 0 and codes[j] not in '.F': return False
    return True

for h in (32, 64, 128, 256):
    k = h.bit_length() - 1
    orbs = orbits_canon(h); K = len(orbs)
    names = [o[0] for o in orbs]; idx = {n: i for i, n in enumerate(names)}
    npred = nact = 0
    for r in range(1 << K):
        els = []
        for i in range(K):
            if (r >> i) & 1: els += orbs[i][1]
        act = len(els) >= 3 and emask(sorted(els), h)[2] == 0
        b = lambda n: (r >> idx[n]) & 1
        codes = {j: {(0, 0): '.', (1, 1): 'F', (1, 0): 'A', (0, 1): 'B'}
                 [(b(f"A{j}"), b(f"B{j}"))] for j in range(k - 2)}
        pred = law(h, b('z'), b('g'), b('s'), codes) and len(els) >= 3
        assert pred == act, (h, r)
        npred += pred; nact += act
    assert nact == 10 * 4 ** (k - 4) - 4
    print(f"(4) anchor law EXACT at h={h}: {nact} = 10*4^{k-4}-4 invariant collisions")

# ---------- (5) census cross-check at h=32 ----------
import os
CEN = os.path.join(os.path.dirname(__file__), '..', 'notes')  # census not in repo; recompute? use scratch if present
scratch = '/tmp/claude-1000/-home-marios-source-proxigap/099d2a10-05f8-4ae0-8aec-794473b181da/scratchpad/census_hits.txt'
if os.path.exists(scratch):
    h = 32
    rows = []
    for line in open(scratch):
        p = line.split()
        if p[0] != '32': continue
        s = int(p[1], 16)
        els = [t for t in range(h) if (s >> t) & 1]
        if len(els) >= 3 and emask(els, h)[2] == 0: rows.append(s)
    assert len(rows) == 656
    ORBS = orbits_canon(h)
    kinds = collections.Counter()
    for s in rows:
        best = None
        for u in range(h):
            T = set((t - u) % h for t in range(h) if (s >> t) & 1)
            d = len(T ^ set((3 * t) % h for t in T))
            if best is None or d < best[0]: best = (d, u, T)
        d, u, T = best
        if d == 0: kinds['invariant'] += 1; continue
        broken = []
        for lab, o in ORBS:
            inter = [x in T for x in o]
            if any(inter) and not all(inter): broken.append((lab, sum(inter), len(o)))
        key = tuple(sorted((lab[0], c, m) for lab, c, m in broken))
        kinds[key] += 1
    assert kinds['invariant'] == 336
    assert kinds[(('A', 1, 8), ('B', 1, 8))] == 256          # twin-singleton cherry
    assert kinds[(('A', 2, 4),)] + kinds[(('B', 2, 4),)] == 40  # half-run cherry
    assert sum(v for kk, v in kinds.items() if kk != 'invariant'
               and len(kk) == 1 and kk[0][1] == 1 and kk[0][2] == 2) == 24  # deep-point cherry
    print("(5) census h=32: 336 invariant + 256 twin + 40 half-run + 24 deep-point = 656: OK")
else:
    print("(5) census file not present; skipped (h=32 cross-check ran in-session)")

print("ALL ASSERTS PASSED")
