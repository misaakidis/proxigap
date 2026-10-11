import sys, random, itertools, collections, json
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kj_rotation_pencil import skeleton
from o026gi_coset_law import Cyc
import lucasrule as L
n, N2 = 128, 256
L.n, L.N2 = n, N2; L.POW.clear()
C = Cyc(n)
rng = random.Random(8)
sets = [sorted(rng.sample(range(1, n, 4), 7)) for _ in range(60)]
for f in ('two128v_21.jsonl', 'oct_128_11.jsonl'):
    for i, l in enumerate(open(f)):
        if i < 20: sets.append(sorted(k % n for k in json.loads(l)['ks']))
c = collections.Counter(); mx = 0
for cs in sets:
    a = skeleton(C, cs); b = L.skeleton_lucas(cs, window=128)
    c[a == b] += 1; mx = max(mx, a)
    if a != b: print('mismatch', cs, 'actual', a, 'lucas', b)
print(dict(c), 'max skeleton', mx)
