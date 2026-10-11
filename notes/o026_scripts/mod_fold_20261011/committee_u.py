import sys, json, random, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import energy
n = 64; C = Cyc(n); N2 = 2 * n
def expansion(ks):
    tot = [0] * n
    for S in itertools.combinations(range(len(ks)), 5):
        g5 = C.G([ks[i] for i in S])
        w = C.mono(0)
        for k in (ks[i] for i in range(len(ks)) if i not in S):
            w = C.mul(w, C.sub(C.mono(-2 * k), C.mono(2 * k)))
        tot = C.add(tot, C.mul(g5, w))
    return tot
rng = random.Random(5)
R = [json.loads(l) for l in open('acc64.jsonl')]
picks = [r['cs'] for r in R if r['fe'] >= 40][:30] + [r['cs'] for r in rng.sample(R, 30)]
tab = collections.Counter()
for cs in picks:
    for lift in range(4):
        ks = [c + n * ((rng.randrange(2)) if lift else 0) for c in cs]
        G = C.G(ks); X = expansion(ks)
        E = min(energy(S, n) for S in itertools.combinations(ks, 5))
        vG, vX, vR = C.val(G), C.val(X), C.val(C.sub(G, X))
        tab[(vG == vX, (vR - (28 + n + E)) if vR is not None else None)] += 1
for k in sorted(tab, key=str): print('(v(G) == v(expansion), remainder depth above floor):', k, tab[k])
