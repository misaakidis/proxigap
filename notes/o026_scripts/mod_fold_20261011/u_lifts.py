import json, sys, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kt_square_waves import W_tree
from o026kj_rotation_pencil import energy
n = 64; C = Cyc(n); N2 = 2 * n; M = 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
R = [json.loads(l) for l in open('acc64.jsonl')]
reps = {}
for r in R:
    w = W_tree(r['cs'], n)
    fam = 'cousin' if (w == 40 and r['sk'] == 36) else ('octagon' if (w == 48 and r['p'] == 2 and r['sk'] == 44) else None)
    if not fam: continue
    key = min(tuple(sorted((a * c) % n for c in r['cs'])) for a in range(1, n, 4))
    reps.setdefault((fam, key), (r['cs'], r['sk'], r['fe']))
out = open('u_lifts.jsonl', 'w')
for (fam, key), (cs, sk, fe0) in sorted(reps.items()):
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
    rows = []
    for L in range(128):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        fe = C.val(C.G(ks)) - (28 + n + E)
        lk = dict(zip(cs, ks))
        h = orient(lk[prs[0][0]], lk[prs[0][1]]) ^ orient(lk[prs[1][0]], lk[prs[1][1]])
        rows.append((L, h, fe - sk))
    out.write(json.dumps(dict(fam=fam, cs=cs, sk=sk, fe0=fe0, rows=rows)) + '\n'); out.flush()
print('done', len(reps))
