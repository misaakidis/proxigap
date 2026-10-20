"""T3_arakelov.py -- the Arakelov picture of the minor (test of G4): Log(D(T)) = (log2|sigma_k D(T)|)_k over the pair classes
k = 1, 3, ..., N/2 - 1, with the (1 - zeta)-adic part removed (Log(D) - v Log(1 - zeta), v = v_2(N(D))), projected to the trace-zero
hyperplane and reduced modulo the log-unit lattice of the cyclotomic units u_a = (1 - zeta^a)/(1 - zeta), a = 3, 5, ..., N/2 - 1
(rank N/4 - 1; full unit group of Z[zeta]^+ for N = 16, 32 since h^+ = 1).  Torus point x(T) in R^r/Z^r, r = N/4 - 1.
Coincident points with equal odd part of the norm = associate candidates (same odd-part ideal); verified exactly by division in Z[zeta].
Sets: N = 16 all 7712 nonzero 6-subsets; N = 32: 3000 random, 20 bulks x all 180 defect pairs (antipodal bulk + 2 defects),
1500 random reflection-symmetric sets (seeded).  Types: B2 = antipodal bulk + 2 defects, R = reflection-symmetric (kappa/T = T), G = other.
Output: T3_N{N}.npz, T3.out (numbers).  Runtime: ~2-4 min."""
import itertools, random, math, json, sys
from collections import defaultdict, Counter
import numpy as np
import minor_core as M

def unit_lattice(N):
    ks = np.arange(1, N // 2, 2)
    lg = lambda m: np.log2(2 * np.abs(np.sin(np.pi * m / N)))
    B = np.array([lg(a * ks) - lg(ks) for a in range(3, N // 2, 2)])          # r x (N/4)
    q = lg(ks)                                                               # Log(1 - zeta)
    return B, q

def torus_point(L, v, B, q):
    l = L - v * q
    l = l - l.mean()
    x, res, rk, _ = np.linalg.lstsq(B.T, l, rcond=None)
    assert np.abs(B.T @ x - l).max() < 1e-7
    return np.mod(x, 1.0)

def conj(c):
    n = len(c); return [c[0]] + [-c[n - i] for i in range(1, n)]

def mulq(c, v):
    """c * (1 - zeta)^v"""
    for _ in range(v):
        n = len(c); sh = [-c[-1]] + c[:-1]          # zeta * c
        c = [a - b for a, b in zip(c, sh)]
    return c

def sigma(c, s):
    n = len(c); N = 2 * n; r = [0] * n
    for i, ci in enumerate(c):
        if ci:
            e = (i * s) % N
            if e < n: r[e] += ci
            else: r[e - n] -= ci
    return r

def divides(b, a):
    """exact: quotient a/b in Z[zeta] if it exists (a * prod_{s != 1} sigma_s(b) / N(b)), else None."""
    n = len(b); N = 2 * n
    bstar = [1] + [0] * (n - 1)
    for s_ in range(3, N, 2): bstar = M.nmul(bstar, sigma(b, s_))
    nb = M.norm(b)
    num = M.nmul(list(a), bstar)
    if any(x % nb for x in num): return None
    return [x // nb for x in num]

def is_associate(a, va, b, vb):
    A = mulq(list(a), vb); Bq = mulq(list(b), va)
    for cand in (Bq, conj(Bq)):
        if abs(M.norm(cand)) != abs(M.norm(A)): continue
        y = divides(cand, A)
        if y is not None and abs(M.norm(y)) == 1: return True
    return False

def build_sets(N, rng):
    t = N // 2 - 2
    if N == 16:
        return [list(T) for T in itertools.combinations(range(N), t)], ['all'] * 8008
    sets, src = [], []
    for _ in range(3000): sets.append(M.random_T(N, t, rng)); src.append('random')
    h = N // 2
    for _ in range(20):
        pairs = rng.sample(range(h), (t - 2) // 2)
        A = sorted(pairs + [p + h for p in pairs])
        rest = [x for x in range(N) if x not in A]
        for x, y in itertools.combinations(rest, 2):
            if (x - y) % N == h: continue
            sets.append(sorted(A + [x, y])); src.append('bulk')
    while sum(1 for s in src if s == 'refl') < 1500:
        kap = rng.randrange(N)
        orbits = {}
        for x in range(N): orbits.setdefault(frozenset({x, (kap - x) % N}), None)
        orbs = [sorted(o) for o in orbits]
        fixed = [o for o in orbs if len(o) == 1]; dbl = [o for o in orbs if len(o) == 2]
        nf = rng.choice([0, 2]) if fixed else 0
        if (t - nf) % 2: continue
        T = sorted(sum(rng.sample(dbl, (t - nf) // 2), []) + sum(fixed[:nf], []))
        sets.append(T); src.append('refl')
    return sets, src

out = open('T3.out', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')

for N in (16, 32):
    rng = random.Random(7 + N)
    B, q = unit_lattice(N)
    sets, src = build_sets(N, rng)
    recs = []
    for T, s in zip(sets, src):
        c = M.minor(N, T)
        if not any(c): continue
        nm = M.norm(c); lg = M.log2abs_int(nm); v = M.v2(nm)
        L = M.embeddings_log2(c, N, lg)
        x = torus_point(L, v, B, q)
        odd = abs(nm) >> v
        recs.append(dict(T=T, src=s, c=c, v=v, odd=odd, x=x, typ=M.set_type(N, T)))
    say(f"N={N}: {len(recs)} nonzero minors; types {dict(Counter(r['typ'] for r in recs))}; sources {dict(Counter(r['src'] for r in recs))}")
    # coincidence groups
    groups = defaultdict(list)
    for i, r in enumerate(recs):
        key = (r['odd'], tuple(np.round(np.mod(np.round(r['x'], 5), 1.0), 4)))
        groups[key].append(i)
    ntriv = 0; nontriv = []
    for key, idx in groups.items():
        dcls = {M.dihedral_class(N, recs[i]['T']) for i in idx}
        if len(dcls) >= 2: nontriv.append(idx)
        elif len(idx) >= 2: ntriv += 1
    say(f"  coincidence groups (same odd norm, same torus point to 1e-4): {sum(1 for g in groups.values() if len(g) >= 2)}; "
        f"within one dihedral orbit only (rotation/reflection images): {ntriv}; across >= 2 dihedral orbits: {len(nontriv)}")
    # classify the nontrivial groups, verify associates exactly on representative pairs
    cat = Counter(); ver = Counter(); examples = []
    for idx in nontriv:
        reps = {}
        for i in idx: reps.setdefault(M.dihedral_class(N, recs[i]['T']), i)
        R = list(reps.values())
        typs = Counter(recs[i]['typ'] for i in R)
        bulks = set()
        for i in R:
            if recs[i]['typ'] == 'B2': bulks.add(M.rot_class(N, M.antipodal_bulk(N, recs[i]['T'])[0]))
        if all(recs[i]['typ'] == 'B2' for i in R) and len(bulks) == 1: kind = 'shared bulk (all B2, one bulk rotation class)'
        elif all(recs[i]['typ'] == 'B2' for i in R): kind = 'B2, different bulks'
        else: kind = 'mixed/other: ' + ','.join(sorted(typs))
        cat[kind] += 1
        pairs = list(itertools.combinations(R, 2))[:12]
        okc = sum(is_associate(recs[a]['c'], recs[a]['v'], recs[b]['c'], recs[b]['v']) for a, b in pairs)
        ver[(kind, okc == len(pairs))] += 1
        if kind.startswith('mixed') or kind.startswith('B2, diff'):
            if len(examples) < 6: examples.append([recs[i]['T'] for i in R[:3]] + [recs[R[0]]['odd'], okc, len(pairs)])
    for k, v in cat.items(): say(f"    {k}: {v} groups")
    for (k, allok), v in ver.items(): say(f"      verified associates on every tested pair = {allok}: {v} groups [{k}]")
    for e in examples: say("      example (sets, odd norm, associate pairs ok/tested):", e)
    # group sizes for the shared-bulk clusters
    sizes = Counter(len({M.dihedral_class(N, recs[i]['T']) for i in idx}) for idx in nontriv)
    say(f"    dihedral orbits per nontrivial group: {dict(sorted(sizes.items()))}")
    np.savez(f"T3_N{N}.npz", x=np.array([r['x'] for r in recs]), typ=np.array([r['typ'] for r in recs]),
             src=np.array([r['src'] for r in recs]), odd_bits=np.array([r['odd'].bit_length() for r in recs]),
             v=np.array([r['v'] for r in recs]), odd=np.array([str(r['odd']) for r in recs]),
             dcl=np.array([str(M.dihedral_class(N, r['T'])) for r in recs]),
             member=np.array([any(i in g for g in nontriv) for i in range(len(recs))]))
out.close()
