"""Dyadic Calderon-Zygmund stopping on the fold tree, applied to bad supports of forced adversarial lines.

Tree: cosets of mu_M in mu_N (M = 2, 4, ..., N/2) [rotation tree]; reflection-adapted tree for c: orbits of the dihedral
group <mu_M, x -> w^c / x> (coset of mu_M united with its reflection).  CZ at threshold theta: take the maximal cells
whose density |E cap cell|/|cell| exceeds theta; close part = E inside them (filled in), far part = the rest of E.
far_rot(E), far_dih(E) = min over c of the far size; also the stopping scale (largest M of a stopping cell).
Hypothesis: amplified (unforced) bad supports have min(far_rot, far_dih) <= a - 1; forced spread targets do not.
usage: python3 cz.py N D a p trials seed kinds   (kinds include rot-res, rot4-res, dih-res, random, rot-free, near-rot)
"""
import sys, collections
src = open(__file__.replace('cz.py', 'adv.py')).read().split("print(f\"N={N}")[0]
exec(src)
import os
THETA = float(os.environ.get("THETA", "0.75"))


def cells_rot():
    out = []
    M = N // 2
    while M >= 2:
        step = N // M
        out.append([frozenset((i + step * t) % N for t in range(M)) for i in range(step)])
        M //= 2
    return out                      # coarse to fine


def cells_dih(c):
    out = []
    for level in cells_rot():
        seen = set(); lv = []
        for cell in level:
            orb = frozenset(cell | {(c - i) % N for i in cell})
            if orb not in seen:
                seen.add(orb); lv.append(orb)
        out.append(lv)
    return out


TREES = {'rot': cells_rot()}
for c in range(N):
    TREES[('dih', c)] = cells_dih(c)


def far(E, tree):
    E = set(E); covered = set(); scale = 1
    for level in tree:                      # coarse to fine: maximal cells first
        for cell in level:
            if cell <= covered:
                continue
            if len(E & cell) > THETA * len(cell):
                covered |= cell; scale = max(scale, len(cell))
    return len(E - covered), scale


import functools
@functools.lru_cache(maxsize=None)
def far_all(E):
    fr, sr = far(E, TREES['rot'])
    fd, sd = min(far(E, TREES[('dih', c)]) for c in range(N))
    return fr, fd, sr


_old = struct_targets
def struct_targets(k, kind):
    if kind != 'rot4-res':
        return _old(k, kind)
    out = set(); R = tuple(sorted(rng.sample(range(N), e % 4)))
    pool = [o for o in cosets(4) if not set(o) & set(R)]
    while len(out) < k:
        S = set(R)
        for o in rng.sample(pool, (e - len(R)) // 4):
            S |= set(o)
        out.add(tuple(sorted(S)))
    return list(out)


for kind in KINDS:
    forced = collections.Counter(); extra = collections.Counter(); nl = 0
    for _ in range(TR):
        tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)] if kind == 'random' else struct_targets(K, kind)
        if len(set(tg)) < len(tg):
            continue
        ls = rand_lams(len(tg)); f = force(tg, ls)
        if f is None:
            continue
        b = bad(f[0], f[1])
        if b is None:
            continue
        nl += 1
        fr_ = radius(f[0], f[1])
        for lam, ks in b.items():
            v = min((far_all(subs[k]) for k in ks), key=lambda t: min(t[0], t[1]))
            key = ('close' if min(v[0], v[1]) <= a - 1 else 'FAR', 'f=e+1' if fr_ == e + 1 else 'f>=e+2')
            (forced if lam in ls else extra)[key] += 1
    print(f"{kind:9s} lines={nl}  forced (CZ class, line radius): {dict(sorted(forced.items()))}"
          f"  | extra: {dict(sorted(extra.items()))}", flush=True)
