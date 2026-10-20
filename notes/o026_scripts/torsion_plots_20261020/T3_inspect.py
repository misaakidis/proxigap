"""T3_inspect.py -- per-group anatomy of the N = 32 associate coincidences of T3 (same sets, same seed): odd-norm size, member types,
bulk relations (rotation class of the antipodal bulk A, and of its mu_4-periodic part), reflection reality (D = root of unity * conj D),
and the pigeonhole measure: sets in the sample with that odd norm vs distinct odd-part ideals among them.  Runtime ~2 min."""
import random, itertools, math
from collections import defaultdict, Counter
import numpy as np
import minor_core as M
ns = {}
exec(open('T3_arakelov.py').read().split("out = open('T3.out', 'w')")[0], ns)
N = 32; rng = random.Random(7 + N)
B, q = ns['unit_lattice'](N)
sets, src = ns['build_sets'](N, rng)
recs = []
for T, s in zip(sets, src):
    c = M.minor(N, T)
    if not any(c): continue
    nm = M.norm(c); v = M.v2(nm); L = M.embeddings_log2(c, N, M.log2abs_int(nm))
    recs.append(dict(T=T, src=s, c=c, v=v, odd=abs(nm) >> v, x=ns['torus_point'](L, v, B, q), typ=M.set_type(N, T)))
groups = defaultdict(list)
for i, r in enumerate(recs):
    groups[(r['odd'], tuple(np.round(np.mod(np.round(r['x'], 5), 1.0), 4)))].append(i)
by_norm = defaultdict(set); cnt_norm = Counter()
for key, idx in groups.items():
    by_norm[key[0]].add(key); cnt_norm[key[0]] += len(idx)
def mu4_part(T):
    S = set(T); return tuple(sorted(x for x in T if all((x + 8 * r) % N in S for r in range(4))))
def is_real_up_to_root(c):
    cc = ns['conj'](list(c))
    for m in range(N):
        sh = list(cc)
        for _ in range(m): sh = [-sh[-1]] + sh[:-1]
        if sh == list(c): return True
    return False
rows = []
for key, idx in groups.items():
    dcls = {}
    for i in idx: dcls.setdefault(M.dihedral_class(N, recs[i]['T']), i)
    if len(dcls) < 2: continue
    R = list(dcls.values()); typs = Counter(recs[i]['typ'] for i in R)
    bulks = {M.rot_class(N, M.antipodal_bulk(N, recs[i]['T'])[0]) for i in R if recs[i]['typ'] == 'B2'}
    deep = {M.rot_class(N, mu4_part(recs[i]['T'])) if mu4_part(recs[i]['T']) else () for i in R}
    real = sum(is_real_up_to_root(recs[i]['c']) for i in R)
    rows.append((key[0].bit_length(), len(R), dict(typs), len(bulks), len(deep), real, cnt_norm[key[0]], len(by_norm[key[0]])))
rows.sort(key=lambda r: (r[0], r[1]))
print("odd-norm bits | dihedral orbits | types | #bulk classes(B2) | #mu4-part classes | #real-up-to-root | sets with this odd norm | distinct ideals at this norm")
for r in rows: print(r)
# summary
big = [r for r in rows if r[0] > 20]
print(f"\ngroups: {len(rows)}; odd norm <= 2^20: {len(rows)-len(big)}; > 2^20: {len(big)}")
print("groups with odd norm > 2^20:", big)
print("R sets: odd-norm bits quantiles", np.percentile([r['odd'].bit_length() for r in recs if r['typ']=='R'], [10,50,90]),
      "; G:", np.percentile([r['odd'].bit_length() for r in recs if r['typ']=='G'], [10,50,90]),
      "; B2:", np.percentile([r['odd'].bit_length() for r in recs if r['typ']=='B2'], [10,50,90]))
