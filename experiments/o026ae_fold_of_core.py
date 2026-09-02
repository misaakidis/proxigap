"""O026ae -- THE FOLD OF A CORE, the collision alternative, and a negative on square twists  [P + T + M].

FOLD-OF-CORE LEMMA [P].  Let S be a phase shadow with deep circles (every circle level l has 6*2^l <= h/2), fibre representatives
Pbar, core C, and suppose the fold C -> Cbar = C mod h/2 is injective (C has no pair at distance h/2 by construction; injectivity means
no pair at distance h/4 either... no: injectivity mod h/2 means no two elements of C differ by h/2, which holds; the LEMMA needs the
fold to be injective as stated: |Cbar| = |C|).  Then at conductor h/2:
       e3(Cbar) = F(pbar) e1(Cbar)          -- Cbar is a HOST for the twist F(pbar) = e1(2 Pbar).
Proof: o026ac's fold law gives e3(C) = F(pbar) e1(C) mod w^{h/2} at conductor h; reducing mod (1 + x^{h/2}) is the fold, which maps
e_k(C) to e_k of the multiset C mod h/2, a set when the fold is injective.  QED
COLLISION ALTERNATIVE.  If the fold is not injective, C contains a pair {t, t + h/2}: impossible (fibres were removed) -- so the fold of a
core is always injective at ONE fold; two folds collide exactly when C has a quarter-turn pair {t, t + h/4}, a fibre one octave down.
Census h = 32 (deep circles): every core of size <= 4 folds injectively and satisfies the lemma (218 members); every core of size 6 has
a quarter-turn pair (32 members).
NEGATIVE [M].  "Host for SOME square twist" is far too weak an object: at n = 16 thousands of sets X satisfy e3(X) = tau e1(X) for a
square tau (e.g. 384 of size 8 with two twists).  The twist is not free: it is the fibre-representative set of the parent, and the
parent's upper half-digits impose the CARRY LAW linking pbar and C:  [e3(C) + F(pbar) c1]/w^{h/2} + Gamma(pbar) + F(pbar) c1 + pbar e2(C)
+ (circle terms) = 0 mod w^{h/2}.  The tower is two equations per level (fold law + carry law), the node system of SAFETY §2.
Run: python3 experiments/o026ae_fold_of_core.py   (~1 min)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, mul
from o026_radial_escape import phase_shadows
from collections import Counter, defaultdict
def circle_coords(t, mod):
    L = mod // 4; p = 1
    for i in range(L):
        if p == t % mod: return (+1, i)
        if (-p) % mod == t % mod: return (-1, i)
        p = (p * 3) % mod
def split(S, h):
    circles = defaultdict(set); small = []; levels = []; pairs = []; core = []
    for t in S:
        if t == 0: small.append(0); continue
        l = (t & -t).bit_length() - 1; mod = h >> l; tp = (t >> l) % mod
        if mod >= 8: circles[(l, circle_coords(tp, mod)[0])].add(t)
        else: small.append(t)
    for (l, s), ts in circles.items():
        L = (h >> l) // 4
        if len(ts) == L: levels.append(l); continue
        left = set(ts)
        for t in sorted(ts):
            if t in left and (t + h // 2) % h in left: pairs.append(t % (h // 2)); left -= {t, (t + h // 2) % h}
        core += sorted(left)
    left = set(small)
    for t in sorted(small):
        if t in left and (t + h // 2) % h in left: pairs.append(t % (h // 2)); left -= {t, (t + h // 2) % h}
    core += sorted(left)
    return levels, sorted(pairs), sorted(core)
def F(f, n):
    r = [0] * n
    for i, b in enumerate(f):
        if b: r[(2 * i) % n] ^= 1
    return r
h = 32; n = 16; C = Counter()
for S in phase_shadows(h):
    if len(S) < 6: continue
    lv, Pb, Cc = split(S, h); deep = all(6 * (1 << l) <= h // 2 for l in lv)
    Cb = sorted(set(t % n for t in Cc)); inj = len(Cb) == len(Cc)
    quarter = any((t + h // 4) % h in Cc for t in Cc)
    ok = ek(Cb, 3, n) == mul(F(ek(Pb, 1, n), n), ek(Cb, 1, n), n)
    if deep and inj: assert ok, S
    if deep and not inj: assert quarter
    C[(len(Cc), deep, inj, ok)] += 1
print("h=32 (|core|, deep circles, one-fold injective, lemma) ->", dict(sorted(C.items())))
sq = []
for m in range(1 << (n // 2)):
    sq.append(F([(m >> i) & 1 for i in range(n // 2)] + [0] * (n // 2), n))
hosts = Counter()
for m in range(1, 1 << n):
    X = [j for j in range(n) if m >> j & 1]; e1 = ek(X, 1, n); e3 = ek(X, 3, n)
    k = sum(1 for s in sq if mul(s, e1, n) == e3)
    if k: hosts[len(X)] += 1
assert hosts[8] >= 1000
print("n=16 sets that are hosts for some square twist, by size:", dict(sorted(hosts.items())))
print("all assertions passed")
