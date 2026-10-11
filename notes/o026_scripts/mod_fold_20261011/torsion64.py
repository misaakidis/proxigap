import sys, json, collections
sys.path.insert(0, '.')
from torsion import analyse, Cyc
C = Cyc(64)
R = [json.loads(l) for l in open('seeds_64_7.jsonl')]
tab = collections.Counter()
for r in R:
    excT, d1, b1, d2, b2, bs = analyse(C, r['ks'])
    tab[(r['split'], excT, d1, d2, bs)] += 1
for k in sorted(tab): print(k, tab[k])
