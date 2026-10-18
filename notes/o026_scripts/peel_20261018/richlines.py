"""scratch: rich fibration lines among E(T) = (e1,e2,e3)(T), T 3-subsets of mu_L: group collinear disjoint triples into lines,
report the number of disjoint points per line and the two affine equations a0 + a1 e1 + a2 e2 + a3 e3 = 0 of each line (as a
row-reduced 2x4 matrix), to see which moments the rich cubic pencils read."""
import sys, itertools
from collinear import prime_1modL
L = int(sys.argv[1]); p = prime_1modL(L, 61, 0)
g = 2
while True:
    z = pow(g, (p - 1) // L, p)
    if pow(z, L // 2, p) != 1: break
    g += 1
X = [pow(z, a, p) for a in range(L)]
trip = list(itertools.combinations(range(L), 3))
E = {}
for T in trip:
    a, b, c = (X[i] for i in T)
    E[T] = ((a + b + c) % p, (a * b + a * c + b * c) % p, a * b * c % p)
def rref(rows):
    rows = [list(r) for r in rows]; piv = []; r = 0
    for c in range(len(rows[0])):
        pr = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if pr is None: continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], -1, p); rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    return tuple(tuple(x) for x in rows[:r]), piv
def line_eqs(T1, T2):
    # affine functionals (a0..a3) vanishing at E(T1), E(T2): kernel of [[1,E1],[1,E2]] -> 2-dim; rref of kernel basis
    A = [[1] + list(E[T1]), [1] + list(E[T2])]
    R, piv = rref(A)
    free = [c for c in range(4) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * 4; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-R[i][fc]) % p
        basis.append(v)
    return rref(basis)[0]
lines = {}
for T1 in trip:
    if T1[0] != 0: continue
    s1 = set(T1); buckets = {}
    for T2 in trip:
        if s1 & set(T2): continue
        d = [(E[T2][i] - E[T1][i]) % p for i in range(3)]
        k = next(i for i in range(3) if d[i]); inv = pow(d[k], -1, p)
        buckets.setdefault((k,) + tuple(x * inv % p for x in d), []).append(T2)
    for key, Ts in buckets.items():
        if len(Ts) < 2: continue
        pts = [T1] + Ts
        # disjoint check (fibration lines have pairwise disjoint points)
        ok = all(not (set(a) & set(b)) for a, b in itertools.combinations(pts, 2))
        eq = line_eqs(T1, Ts[0])
        lines.setdefault(eq, set()).update(pts)
from collections import Counter
rich = Counter(len(v) for v in lines.values())
print(f"L = {L}: {len(lines)} rich lines through a set containing 0; points per line: {dict(sorted(rich.items()))}")
def nice(x):
    # express x as +- zeta^a if possible, else small int, else '*'
    for a in range(L):
        if X[a] == x: return f"z^{a}"
        if (p - X[a]) == x: return f"-z^{a}"
    if x < 1000: return str(x)
    if p - x < 1000: return str(x - p)
    return "*"
pattern = Counter()
for eq, pts in sorted(lines.items(), key=lambda kv: -len(kv[1]))[:12]:
    print(len(pts), [[nice(x) for x in row] for row in eq], sorted(pts)[:6])
for eq, pts in lines.items():
    pattern[tuple(tuple(int(x != 0) for x in row) for row in eq)] += 1
print("support patterns of the two equations (a0,a1,a2,a3):", dict(pattern))
