"""post-process colmod output: collinear disjoint triples (T1 containing 0) and max points per line through T1."""
import sys, itertools
L = int(sys.argv[1])
trip = [t for t in itertools.combinations(range(L), 3) if sum(x % 2 == 0 for x in t) >= 2]
triples = set(); maxline = 0; hist = {}
for line in open(sys.argv[2]):
    if not line.startswith("G"): continue
    v = list(map(int, line.split()[1:]))
    t1, n, ids = v[0], v[1], v[2:]
    pts = [trip[i] for i in ids]
    # maximal pairwise-disjoint subfamily (lines are fibrations or pointed; report both)
    disj = all(not (set(a) & set(b)) for a, b in itertools.combinations(pts, 2))
    for a, b in itertools.combinations(pts, 2):
        if not (set(a) & set(b)):
            triples.add(tuple(sorted((trip[t1], a, b))))
    k = 1 + len(pts)
    hist[(k, disj)] = hist.get((k, disj), 0) + 1
    if disj: maxline = max(maxline, k)
print(f"collinear disjoint triples: {len(triples)}; lines through T1 by (points, pairwise disjoint): {dict(sorted(hist.items()))}; max disjoint points on a line: {maxline}")
if len(sys.argv) > 3:
    import pickle; pickle.dump(triples, open(sys.argv[3], "wb"))
# type census of the collinear triples: number of odd points per configuration
from collections import Counter
typ = Counter(sum(x % 2 for T in tr for x in T) for tr in triples)
print("odd points per collinear configuration (9 points):", dict(sorted(typ.items())))
