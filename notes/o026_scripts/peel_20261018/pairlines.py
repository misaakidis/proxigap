"""scratch: rich lines among pair points (e1, e2)(T) = (a + b, ab), T = {a, b} a 2-subset of mu_L in F_p.
A line in this plane is a pencil of quadratics = the quotient by a Moebius involution, its points the involution's orbits.
Classify lines with >= 3 disjoint points: e2 = const (reflection s -> c/s), e1 = c*... (rotated antipodal s -> -s type), other."""
import sys, itertools
from collections import defaultdict
L = int(sys.argv[1]); p = int(sys.argv[2], 16)
g = 2
while True:
    z = pow(g, (p - 1) // L, p)
    if pow(z, L // 2, p) != 1: break
    g += 1
X = [pow(z, a, p) for a in range(L)]
pairs = list(itertools.combinations(range(L), 2))
P = [((X[a] + X[b]) % p, X[a] * X[b] % p) for a, b in pairs]
lines = defaultdict(set)
for i in range(len(pairs)):
    if pairs[i][0] != 0: continue
    x0, y0 = P[i]
    for j in range(len(pairs)):
        if set(pairs[i]) & set(pairs[j]): continue
        dx, dy = (P[j][0] - x0) % p, (P[j][1] - y0) % p
        # line a x + b y = c normalised: direction (dx, dy) -> normal (dy, -dx)
        if dx:
            key = ("s", dy * pow(dx, -1, p) % p)  # slope
            c = (y0 - key[1] * x0) % p
            lines[(key, c)].update((i, j))
        else:
            lines[(("v",), x0)].update((i, j))
hist = defaultdict(int); other_max = 0; examples = []
for key, pts in lines.items():
    k = len(pts)
    if k < 3: continue
    typ = "e2=c" if key[0] == ("s", 0) else ("vertical e1=c" if key[0] == ("v",) else "other")
    hist[(typ, k)] += 1
    if typ == "other":
        other_max = max(other_max, k)
        if len(examples) < 5: examples.append([pairs[t] for t in sorted(pts)])
print(f"L = {L}, p = {hex(p)[:12]}..: rich lines through a pair containing 0 by (type, points): {dict(sorted(hist.items()))}; max points on an 'other' line: {other_max}")
for e in examples: print("   ", e)
