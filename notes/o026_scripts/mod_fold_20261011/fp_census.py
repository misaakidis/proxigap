import sys, random, itertools, collections
sys.path.insert(0, '.')
from fp import foldplane, Cyc
n = int(sys.argv[1]); M = int(sys.argv[2]); seed = int(sys.argv[3])
C = Cyc(n); rng = random.Random(seed)
classes = list(range(1, n, 4))
def qpairs(ks):
    cs = [k % n for k in ks]
    return sum(1 for a, b in itertools.combinations(cs, 2) if (a - b) % n == n // 2)
tab = collections.Counter(); rows = []
for it in range(M):
    cs = rng.sample(classes, 7)
    ks = [c + n * rng.randrange(2) for c in cs]
    f = foldplane(C, ks)
    split = f['excT'] >= n - 4
    ex = f['pell_ex'] + f['excT']
    p = qpairs(ks)
    tab[(p, split)] += 1
    rows.append((p, split, f['pell_ex'], f['excT'], ex))
for k in sorted(tab): print('pairs', k[0], 'split' if k[1] else 'ramified', tab[k])
for p in range(4):
    sub = [r for r in rows if r[0] == p]
    if sub:
        print('pairs', p, 'max floor-excess', max(r[4] for r in sub), 'max excT', max(r[3] for r in sub), 'pell_ex range', min(r[2] for r in sub), max(r[2] for r in sub))
sp = [r for r in rows if r[1]]
print('split rows (pairs, pell_ex, excT, excess):', sorted(set((r[0], r[2], r[3], r[4]) for r in sp))[:40])
