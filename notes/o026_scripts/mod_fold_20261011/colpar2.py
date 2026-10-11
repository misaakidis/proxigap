import json, collections, sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kt_square_waves import W_tree
n = 64
R = [json.loads(l) for l in open('acc64.jsonl')]
bit = lambda x, j: (x >> j) & 1
def tiles(cs):
    occ = collections.defaultdict(list)
    for c in cs: occ[c % 32].append(c)
    return sorted(t for t, v in occ.items() if len(v) == 2), [c for c in cs if len([d for d in cs if d % 32 == c % 32]) == 1]
# cousin family: frame c = full tile with the other at +8 mod 32
tab = collections.defaultdict(collections.Counter)
for r in R:
    if not (W_tree(r['cs'], n) == 40 and r['sk'] == 36): continue
    full, rest = tiles(r['cs'])
    ta, tb = full
    c = ta if (tb - ta) % 32 == 8 else tb
    P = [0] * 6
    for k in r['cs']:
        for j in range(2, 6): P[j] ^= bit((k - c) % n, j)
    tab[tuple(P[2:])][r['fe']] += 1
print('cousins (W40 equality): relative column parities P2..P5 (frame = full tile with the other at +8 mod 32) -> fe')
for k in sorted(tab): print('  ', k, dict(tab[k]))
# octagon family, two pairs, skeleton 44: frame = octagon base c0 (min octagon class), parities over the free points
tab = collections.defaultdict(collections.Counter)
for r in R:
    if not (W_tree(r['cs'], n) == 48 and r['p'] == 2 and r['sk'] == 44): continue
    cs = r['cs']
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    octo = {(c0 + 16 * j) % n for j in range(4)}
    rest = [k for k in cs if k not in octo]
    P = [0] * 6
    for k in rest:
        for j in range(2, 6): P[j] ^= bit((k - c0) % n, j)
    tab[tuple(P[2:])][r['fe']] += 1
print('octagon (2 pairs, sk 44): free-point column parities P2..P5 relative to the octagon base -> fe')
for k in sorted(tab): print('  ', k, dict(tab[k]))
