"""Summary of the all-line census at every sampled prime (sweepC_*.txt from toy16_census_sweep).
Columns: p a maxLambda argmaxLine nLinesDiffering nExtra nLost nMerge maxDelta minDelta."""
import glob, math, collections
rows = collections.defaultdict(dict)
for fn in glob.glob("sweepC_*.txt"):
    for line in open(fn):
        w = list(map(int, line.split()))
        if len(w) == 10:
            rows[w[0]][w[1]] = w[2:]
ps = sorted(p for p in rows if len(rows[p]) == 5)
print(f"{len(ps)} primes complete, from {ps[0] if ps else None} to {ps[-1] if ps else None}")
ref = {2: 449, 3: 22, 4: 6, 5: 4, 6: 2}
agree = {a: [] for a in ref}
for p in ps:
    for a in ref:
        mx, arg, nd, ne, nl, nm, dmax, dmin = rows[p][a]
        agree[a].append((p, mx, nd, ne, nl, nm, dmax, dmin))
for a in ref:
    L = agree[a]
    same = [x for x in L if x[1] == ref[a]]
    diffs = [x for x in L if x[2] > 0]
    print(f"rung {a}: max Lambda equals the char-0 max {ref[a]} at {len(same)}/{len(L)} primes; primes where some line differs: {len(diffs)}"
          f"; largest max {max(x[1] for x in L)} at p = {max(L, key=lambda x: x[1])[0]}; lost-set events {sum(x[4] for x in L)}, merge events {sum(x[5] for x in L)}")
    big = [x for x in L if x[1] != ref[a]]
    print("   primes where the class maximum moves:", [(x[0], x[1]) for x in big[:25]], "..." if len(big) > 25 else "")
# smallest rung attacked within the binomial class, versus the threshold sqrt(p)
att = collections.Counter()
for p in ps:
    s = math.sqrt(p)
    worst = max([a for a in ref if rows[p][a][0] > s], default=None)
    att[worst] += 1
print("highest rung attacked by a binomial pencil (None = rung 2 safe within the class):", dict(att))
