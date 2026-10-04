# Summaries of census.py output: rung-by-rung exact orders vs the explicit leading-coefficient prediction, the horizon tests,
# and the five-point bounds  min_S Vfive <= v <= max_S Vfive  with Vfive(S) = sum_{pairs in S} min(M, m) + 20 + 8(r-1).
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import M, mn, rung_data, leading_prediction
from collections import Counter
def five_bounds(ks, m, idxs):
    r = (len(ks) - 3) // 2; vals = []
    for S in itertools.combinations(idxs, 5):
        vals.append(sum(mn(M(a, b), m) + 2 for a, b in itertools.combinations([ks[i] for i in S], 2)) + 8 * (r - 1))
    return min(vals), max(vals)
def reduced_indices(ks, m):
    """indices of the points left after merging min(a,b) per class at rung m (choice irrelevant for the M data up to coincidence)"""
    from rigid import rung_data
    return rung_data(ks, m)['free']
def summarise(path):
    rows = json.load(open(path)); n = rows[0]['n']; n1 = len(rows[0]['ks']); r = (n1 - 3) // 2
    print(f"== {path}: {len(rows)} configurations, horizon {n}, n1 = {n1}")
    deg = Counter(); nondeg = Counter(); bounds = Counter(); hz = Counter(); degrungs = Counter()
    for row in rows:
        ks = row['ks']; ndeg = 0
        for ms, d in row['rungs'].items():
            m = int(ms); q = d['q']; e = d['e']
            if q in (1, 3):
                ndeg += 1
                k0, cands, prv, u = leading_prediction(ks, m, rung_data(ks, m))
                if prv is None:
                    deg[(m, 'all-dead', 'e-k0=%d' % (e - k0), 'red=%s' % (tuple(d['red']),))] += 1; continue
                key = (m, 'unique' if u else 'tie', 'e=k0' if e == k0 else ('e<k0' if e < k0 else 'e>k0'))
                deg[key] += 1
                if e == k0:
                    deg[(m, 'unique' if u else 'tie', 'vQ=pred' if d['vQ'] == prv else ('vQ>pred' if d['vQ'] > prv else 'vQ<pred'))] += 1
            else:
                nondeg[(m, 'e=%d' % e)] += 1
                # five-point bounds on the reduced configuration (q >= 5 points, coincidences allowed)
                if e == 0:
                    idx = reduced_indices(ks, m) if m < n else list(range(n1))
                    lo, hi = five_bounds(ks, m, idx)
                    v = d['vQ']
                    # the merged pairs contribute 8 each exactly; the reduced certificate has r' = (q-3)/2 so adjust 8(r-1) -> 8(r'-1) + 8p
                    bounds[(m, 'v<=max' if v <= hi else 'v>max', 'v>=min' if v >= lo else 'v<min')] += 1
                    if m == n:
                        bounds[('hz', 'v=max' if v == hi else ('v<max' if v < hi else 'v>max'))] += 1
                        if v > hi: print('   horizon v > max five-point:', ks, 'v =', v, 'max =', hi, 'min =', lo)
        degrungs[ndeg] += 1
        h = row['hz']; v = row['v']
        hz['viol>0' if h['viol'] else 'viol=0'] += 1
        hz['eq_unique>0' if h['eq_unique'] else 'eq_unique=0'] += 1
        hz['v=maxlast' if v == h['maxlast'] else ('v<maxlast' if v < h['maxlast'] else 'v>maxlast')] += 1
    print(" degenerate rungs per configuration (rungs >= 8):", dict(sorted(degrungs.items())))
    print(" degenerate rungs (m, min-type, order vs k0 / cofactor vs prediction):")
    for k in sorted(deg, key=lambda x: (x[0], x[1], x[2])): print("   ", k, deg[k])
    print(" non-degenerate rungs (m, exact order):", dict(sorted(nondeg.items())))
    print(" five-point bounds at non-degenerate rungs:", dict(sorted(bounds.items(), key=str)))
    print(" horizon wall-inequality tests:", dict(hz))
    print(" horizon valuation histogram:", dict(sorted(Counter(r['v'] for r in rows).items())))
if __name__ == "__main__":
    for p in sys.argv[1:]: summarise(p)
