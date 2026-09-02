"""O026ac -- ANTIPODAL-PAIR BACKGROUNDS, THE GENERAL CORE EQUATION, AND THE FOLD LAW  [P + T].

An antipodal pair background P = Pbar u (Pbar + h/2) (the fold fibres over Pbar), pbar = e1(Pbar):
   e1(P) = w^{h/2} pbar,   e2(P) = (1 + w^{h/2}) F(pbar),   e3(P) = w^{h/2} Gamma(pbar)          [P, verified]
so unlike circles (all records deep) a pair background has a SHALLOW pair record F(pbar).  With circles G (records g, E, e3 = g as in
o026ab) and a core C:
   e3(G u P u C) = e3(C) + F(pbar) c1 + w^{h/2}[Gamma(pbar) + F(pbar) c1 + pbar e2(C)] + g (e2(C) + 1) + E c1 + (cross terms of depth >= h-6)
FOLD LAW.  If every circle of the background has depth >= h/2 (level l with 6*2^l <= h/2), then phase implies
   e3(C) = F(pbar) e1(C)   (mod w^{h/2}),   i.e.  rho(C) = e1(2 Pbar)  to h/2 digits:
the core's normalized triple record is the sum of the doubled pair representatives -- the pair-host relation e3(X) = eta^c x of
case (i) is its one-pair instance.  Census h = 16, 32: holds on every member with deep circles; the 16 exceptions at h = 32 have a
level-2 circle of depth 8 < 16, as the closed form says.  Cores of size 4 and 6 are NOT phase sets at h = 32 (h < 512, cf. o026ab).
Run: python3 experiments/o026ac_fold_law.py   (~1 min)"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, add, mul, sigma3, superset_zeta, depth
from o026_radial_escape import phase_shadows
from collections import Counter, defaultdict
random.seed(5)
def wpow(k, n):
    v = [0] * n
    for j in range(k + 1):
        if (j & k) == j: v[j % n] ^= 1
    return v
def F(f, n):
    r = [0] * n
    for i, b in enumerate(f):
        if b: r[(2 * i) % n] ^= 1
    return r
def Gam(p, n): return add(sigma3(p, n), mul(mul(p, p, n), p, n))
ok = 0
for h in (16, 32, 64):
    for _ in range(60):
        Pb = sorted(random.sample(range(h // 2), random.randrange(1, 5))); P = sorted(Pb + [t + h // 2 for t in Pb]); p = ek(Pb, 1, h)
        assert ek(P, 1, h) == mul(p, wpow(h // 2, h), h)
        assert ek(P, 2, h) == mul(add([1] + [0] * (h - 1), wpow(h // 2, h)), F(p, h), h)
        assert ek(P, 3, h) == mul(wpow(h // 2, h), Gam(p, h), h)
        rest = [t for t in range(h) if t not in P]; C = sorted(random.sample(rest, random.randrange(1, 7))); c1 = ek(C, 1, h)
        rhs = add(add(ek(C, 3, h), mul(F(p, h), c1, h)), mul(wpow(h // 2, h), add(add(Gam(p, h), mul(F(p, h), c1, h)), mul(p, ek(C, 2, h), h)), h))
        assert ek(sorted(P + C), 3, h) == rhs; ok += 1
print(f"pair-background records and the pair core equation: {ok}/180")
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
for h in (16, 32):
    C = Counter()
    for S in phase_shadows(h):
        if len(S) < 6: continue
        lv, Pb, Cc = split(S, h); deep = all(6 * (1 << l) <= h // 2 for l in lv)
        d = add(ek(Cc, 3, h), mul(F(ek(Pb, 1, h), h), ek(Cc, 1, h), h)); fold_ok = not any(superset_zeta(d, h)[:h // 2])
        if deep: assert fold_ok, (S,)
        C[(len(Cc), deep, fold_ok)] += 1
    print(f"h={h}: (|core|, circles deep, fold law) ->", dict(sorted(C.items())))
print("all assertions passed")
