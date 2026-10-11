import json, collections, sys
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kt_square_waves import W_tree
n = 64
R = [json.loads(l) for l in open('acc64.jsonl')]
def colpar(ks, j): 
    x = 0
    for k in ks: x ^= (k >> j) & 1
    return x
for name, cond in (('cousins W40 equality', lambda r, w: w == 40 and r['sk'] == 36), ('octagon W48', lambda r, w: w == 48)):
    tab = collections.defaultdict(collections.Counter)
    for r in R:
        w = W_tree(r['cs'], n)
        if not cond(r, w): continue
        par = tuple(colpar(r['cs'], j) for j in range(2, 6))
        tab[(r['p'], r['sk'], par)][r['fe']] += 1
    print(name)
    for k in sorted(tab): print('   pairs, sk, column parities of digits 2..5:', k, dict(sorted(tab[k].items())))
