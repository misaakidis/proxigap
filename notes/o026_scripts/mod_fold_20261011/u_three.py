import json, sys, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kt_square_waves import W_tree
from o026kj_rotation_pencil import energy
n = 64; C = Cyc(n); N2 = 128; M = 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
R = [json.loads(l) for l in open('acc64.jsonl')]
reps = {}
for r in R:
    if not (W_tree(r['cs'], n) == 48 and r['p'] == 3): continue
    key = min(tuple(sorted((a * c) % n for c in r['cs'])) for a in range(1, n, 4))
    reps.setdefault(key, (r['cs'], r['sk']))
out = open('u_three.jsonl', 'w')
for key, (cs, sk) in sorted(reps.items()):
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    octo = {(c0 + 16 * j) % n for j in range(4)}
    prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
    op = [p for p in prs if p[0] in octo]; tp = [p for p in prs if p[0] not in octo]
    rows = []
    for L in range(128):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        lk = dict(zip(cs, ks))
        h = orient(lk[op[0][0]], lk[op[0][1]]) ^ orient(lk[op[1][0]], lk[op[1][1]])
        o3 = orient(lk[tp[0][0]], lk[tp[0][1]])
        rows.append((L, h, o3, C.val(C.G(ks)) - (28 + n + E) - sk))
    out.write(json.dumps(dict(cs=cs, sk=sk, rows=rows)) + '\n'); out.flush()
print('reps', len(reps))
