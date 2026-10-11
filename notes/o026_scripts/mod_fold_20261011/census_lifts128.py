"""Level 128, all 128 lifts per class set: (1) all 3276 class sets through the octagon {1, 33, 65, 97}; (2) 2500 two-pair sets
(no octagon) at random offsets; (3) 2500 random class sets.  Records v(G^L) for every lift, E_min, v(S1), sk."""
import sys, itertools, json, time, random
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from fastcyc import Batch, Fast, energy
n = 128; B = Batch(n); F = Fast(n)
cls = list(range(1, n, 4))
rng = random.Random(128)
jobs = []
octo = [1, 33, 65, 97]
for rest in itertools.combinations([c for c in cls if c not in octo], 3):
    jobs.append(('oct', sorted(octo + list(rest))))
while len([j for j in jobs if j[0] == 'two']) < 2500:
    a, b = rng.sample(range(1, 64, 4), 2)
    if (b - a) % 32 == 0: continue
    pts = {a, a + 64, b, b + 64}
    rest = rng.sample([c for c in cls if c not in pts and (c + 64) % n not in pts], 3)
    s = sorted(pts | set(rest))
    if len(s) == 7 and len({c % 64 for c in s}) >= 5: jobs.append(('two', s))
while len([j for j in jobs if j[0] == 'rnd']) < 2500:
    jobs.append(('rnd', sorted(rng.sample(cls, 7))))
out = open(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/census_lifts128.jsonl', 'w'); t0 = time.time()
for i, (kind, cs) in enumerate(jobs):
    if len({c % (n // 2) for c in cs}) < 6:   # two disjoint quarter-turn ... skip degenerate (two antipodal coincidences impossible here)
        pass
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    vS1 = F.skeleton_raw(cs)
    try:
        vs = [int(x) for x in B.vG(cs, list(range(128)))]
    except AssertionError as e:
        out.write(json.dumps(dict(kind=kind, cs=cs, err=str(e))) + '\n'); continue
    out.write(json.dumps(dict(kind=kind, cs=cs, E=E, vS1=vS1, sk=vS1 - 20 - E, v=vs)) + '\n')
    if i % 500 == 0: print(i, len(jobs), round(time.time() - t0), flush=True)
print('done', len(jobs), round(time.time() - t0))
