import sys, random, itertools, json
sys.path.insert(0, '.')
from fp import foldplane, Cyc
n = 128; C = Cyc(n); seed = int(sys.argv[1]); M = int(sys.argv[2]); lifts = sys.argv[3] == 'lift'
rng = random.Random(seed)
v2 = lambda x: (x & -x).bit_length() - 1
classes = list(range(1, n, 4))
out = open(f'two128v_{seed}.jsonl', 'w'); done = 0
while done < M:
    a = rng.choice(classes); off = rng.choice([8, 16, 24, 40, 48, 56])       # v2 3 or 4 offsets mod 64 (not 32: octagon)
    b = (a + off) % n
    P = [a, (a + 64) % n, b, (b + 64) % n]
    rest = rng.sample([c for c in classes if c not in P], 3)
    cs = P + rest
    if sum(1 for x, y in itertools.combinations(cs, 2) if (y - x) % n == 64) != 2: continue
    if any(all((c + 32 * j) % n in cs for j in range(4)) for c in cs): continue
    ks = [c + n * rng.randrange(2) for c in cs] if lifts else cs
    f = foldplane(C, ks)
    out.write(json.dumps(dict(ks=ks, off=v2(off), pell=f['pell_ex'], excT=f['excT'])) + '\n'); out.flush(); done += 1
