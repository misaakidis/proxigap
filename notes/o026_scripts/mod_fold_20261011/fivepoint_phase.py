import sys, random, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
n = 64; C = Cyc(n); N2 = 2 * n
def vand(ks):
    r = C.mono(0)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    for i, j in itertools.combinations(range(len(ks)), 2):
        r = C.mul(r, C.sub(eta[i], eta[j]))
    return r
rng = random.Random(3)
tab = collections.Counter(); ex = []
for _ in range(60):
    ks = [c + n * rng.randrange(2) for c in rng.sample(range(1, n, 4), 5)]
    G5, V = C.G(ks), vand(ks)
    base = C.val(G5)
    best = (-1, None)
    for a in range(N2):
        for s in (1, -1):
            d = C.val(C.sub(G5, C.scal(2 * s, C.mul(V, C.mono(a)))))
            rel = (d - base) if d is not None else 999
            if rel > best[0]: best = (rel, (s, a))
    tab[best[0]] += 1
    if len(ex) < 6: ex.append((ks, best))
print('best agreement of G5 with +-2 zeta^a Vand(eta), relative depth beyond the leading term:', sorted(tab.items()))
for e in ex: print('  ', e)
