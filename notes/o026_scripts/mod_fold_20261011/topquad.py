import sys, json, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kt_square_waves import W_tree
from o026kj_rotation_pencil import skeleton
from o026gi_coset_law import Cyc
C = Cyc(64)
R = [json.loads(l) for l in open('census64.jsonl')]
tab = collections.Counter(); out = []
for cs, p, o, off, excT in R:
    w = W_tree(cs, 64)
    sq = excT >= 60
    if w in (40, 48) or sq:
        sk = skeleton(C, cs)
        tab[(w, sk, sq, p, o, off, excT)] += 1
for k in sorted(tab): print(k, tab[k])
