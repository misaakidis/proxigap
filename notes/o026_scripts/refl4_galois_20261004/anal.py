import json, sys
from collections import Counter
rows = [json.loads(l) for l in open(sys.argv[1])]
n0 = int(sys.argv[2])
print(f"{sys.argv[1]}: {len(rows)} orbits")
# pair-sum bound: v = w0 for steep orbits; failing orbits listed separately
ex = Counter(); fails = []
for r in rows:
    if r['w0'] is None: print("NO w0", r['ks']); continue
    if not r['steep']: fails.append(r)
    ex[r['w0'] - r['P']] += 1
print(" w0 - P distribution:", sorted(ex.items()))
print(" max w0 - P =", max(ex), " min =", min(ex))
print(" failing (Steep) orbits:", len(fails), [(f['ks'], f['w0'], f['P']) for f in fails[:6]])
# band sum
S = [r['S'] for r in rows]
print(" band sum zero count:", sum(1 for s in S if s == 0), " |S| min/max:", min(abs(s) for s in S), max(abs(s) for s in S))
def v2(x): return (x & -x).bit_length() - 1 if x else 99
print(" v2(S) distribution:", sorted(Counter(v2(s) for s in S).items()))
print(" sign distribution:", Counter((s > 0) - (s < 0) for s in S))
# sign vs deep-hole imbalance d, and vs w0
print(" sign by d:", {d: Counter((r['S'] > 0) - (r['S'] < 0) for r in rows if r['d'] == d) for d in sorted(set(r['d'] for r in rows))})
# relation of w0 - P to d
print(" (w0-P) by |d|:", {d: sorted(Counter(r['w0'] - r['P'] for r in rows if abs(r['d']) == d).items()) for d in sorted(set(abs(r['d']) for r in rows))})
# S vs P? S mod something
print(" S mod 8 dist:", sorted(Counter(s % 8 for s in S).items()), " S mod 16:", sorted(Counter(s % 16 for s in S).items()))
