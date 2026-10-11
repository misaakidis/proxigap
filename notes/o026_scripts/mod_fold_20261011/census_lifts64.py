"""All 715 Galois representatives of seven-class sets at level 64 x all 128 lifts: v(G), fe, u = fe - sk, absolute turns/position."""
import sys, itertools, json, time
import numpy as np
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from fastcyc import Batch, Fast, energy
n = 64
B = Batch(n); F = Fast(n)
HERE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
reps = {}
for cs in itertools.combinations(range(1, n, 4), 7):          # all 11,440 seven-class sets, one per Galois orbit (dilations a = 1 mod 4)
    key = min(tuple(sorted((a * c) % n for c in cs)) for a in range(1, n, 4))
    reps.setdefault(key, dict(cs=list(cs)))
out = open(HERE + '/census_lifts64.jsonl', 'w')
t0 = time.time()
for i, (key, r) in enumerate(sorted(reps.items())):
    cs = r['cs']
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    vS1 = F.skeleton_raw(cs)
    sk = vS1 - 20 - E
    vs = [int(x) for x in B.vG(cs, list(range(128)))]
    out.write(json.dumps(dict(cs=cs, E=E, vS1=vS1, sk=sk, v=vs)) + '\n')
    if i % 100 == 0: print(i, time.time() - t0, flush=True)
print('done', len(reps), time.time() - t0)
