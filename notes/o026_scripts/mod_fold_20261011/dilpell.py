import sys, json, random, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026ks_hole_fold_plane import pell, Cyc
C64, C128 = Cyc(64), Cyc(128)
R = [json.loads(l) for l in open('census64.jsonl')]
rng = random.Random(int(sys.argv[1]))
tab = collections.Counter(); bad = []
for cs, p, o, off, excT in rng.sample(R, int(sys.argv[2])):
    ks = cs; d = [2 * k - 1 for k in cs]
    a1, a2 = pell(C64, ks); b1, b2 = pell(C128, d)
    at, bt = C64.add(a2, C64.scal(6, a1)), C128.add(b2, C128.scal(6, b1))
    l1 = C128.val(b1) - 2 * C64.val(a1); l2 = C128.val(bt) - 2 * C64.val(at)
    lg = C128.val(C128.G(d)) - 2 * C64.val(C64.G(ks))
    tab[(l1, l2, lg)] += 1
    if (l1, l2) != (-16, -16): bad.append((cs, p, o, l1, l2))
print(dict(tab)); print(bad[:10])
