import sys, itertools, json
sys.path.insert(0, '.')
from fp import foldplane, Cyc
n = 64; C = Cyc(n)
classes = list(range(1, n, 4))
part, nparts = int(sys.argv[1]), int(sys.argv[2])
out = open(f'census64_{part}.jsonl', 'w')
for idx, cs in enumerate(itertools.combinations(classes, 7)):
    if idx % nparts != part: continue
    f = foldplane(C, list(cs))
    pairs = sum(1 for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2)
    octo = any(all((c + j * 16) % n in cs for j in range(4)) for c in cs)
    out.write(json.dumps([list(cs), pairs, octo, f['pell_ex'], f['excT']]) + '\n')
