import sys, random, itertools, json, time
sys.path.insert(0, '.')
from fp import foldplane, Cyc
n = int(sys.argv[1]); M = int(sys.argv[2]); seed = int(sys.argv[3]); mode = sys.argv[4]
C = Cyc(n); rng = random.Random(seed)
classes = list(range(1, n, 4))
def qpairs(cs):
    return sum(1 for a, b in itertools.combinations([c % n for c in cs], 2) if (a - b) % n == n // 2)
out = open(f'{mode}_{n}_{seed}.jsonl', 'w')
done = 0
while done < M:
    if mode == 'oct':
        c = rng.choice(classes)
        octo = [(c + j * n // 4) % n for j in range(4)]
        rest = rng.sample([x for x in classes if x not in octo], 3)
        cs = octo + rest
    else:   # two quarter-turn pairs, no octagon
        cs = rng.sample(classes, 7)
        if qpairs(cs) != 2: continue
        if any(all((c + j * n // 4) % n in cs for j in range(4)) for c in cs): continue
    ks = [x + n * rng.randrange(2) for x in cs]
    t = time.time(); f = foldplane(C, ks)
    rec = dict(ks=ks, pairs=qpairs(cs), excT=f['excT'], pell=f['pell_ex'], ex=f['pell_ex'] + f['excT'], square=f['excT'] >= n - 4)
    out.write(json.dumps(rec) + '\n'); out.flush(); done += 1
