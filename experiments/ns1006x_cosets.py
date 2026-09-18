"""Identify the one-dimensional torsion cosets in the linear families of ns1006w (t = 3, a = 2, integer lines, exact over Q-bar).
A coset is {(a,b,c) = offset + s*m : s in Z/n} in exponents, i.e. x = eta1 u^m1, y = eta2 u^m2, z = eta3 u^m3.
For every primitive direction m in {-2..2}^3 the ordered piercing triples are grouped by the invariants of m; groups of size >= n/4 are
reported greedily until the scalene pair-free sets are covered."""
import itertools, sys, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006w_integer_lines import mvec, count
REPS = {"n/2-2": ((-1,-1,-1,-1,0), (-1,0,0,1,-1)), "n-4": ((-1,-1,0,-1,1), (-1,0,-1,0,-1)), "n-2": ((-1,-1,0,1,1), (-1,0,1,0,-1)),
        "2n-12": ((-1,-1,-1,-1,1), (-1,0,0,-1,1)), "5n/2-16": ((-1,-1,-1,-1,1), (-1,0,0,1,1))}
def plucker(u, w): return tuple(u[i]*w[j] - u[j]*w[i] for i, j in itertools.combinations(range(5), 2))
def dirs():
    out = []
    for m in itertools.product(range(-2, 3), repeat=3):
        if not any(m) or all(x % 2 == 0 for x in m): continue
        k = next(i for i, x in enumerate(m) if x % 2)
        if m[k] < 0: continue
        out.append(m)
    return out
def analyse(name, u, w, n, data):
    sets, M, cls, _ = data; _, z = count(M, cls, plucker(u, w))
    pier = [sets[i] for i in np.nonzero(z)[0]]; S = {sets[i] for i in np.nonzero(z & (cls == 'S'))[0]}
    pts = [p for T in pier for p in itertools.permutations(T)]
    print(f"\n[{name}] u={u} w={w}  n={n}: {len(pier)} piercing sets, {len(S)} scalene pair-free")
    remaining = set(S); found = []
    cand = []
    for m in dirs():
        k = next(i for i, x in enumerate(m) if x % 2); inv = pow(m[k], -1, n)
        groups = collections.defaultdict(list)
        for p in pts:
            s = (p[k] * inv) % n
            key = tuple((p[j] - m[j] * s) % n for j in range(3) if j != k)
            groups[key].append(p)
        for key, g in groups.items():
            if len(g) >= n // 4: cand.append((m, k, key, g))
    while remaining:
        best = max(cand, key=lambda c: len({tuple(sorted(p)) for p in c[3]} & remaining), default=None)
        if best is None: break
        cov = {tuple(sorted(p)) for p in best[3]} & remaining
        if len(cov) < 3: break
        m, k, key, g = best; remaining -= cov; found.append((m, k, key, len(g), len(cov)))
    for m, k, key, size, cov in found:
        others = [j for j in range(3) if j != k]
        rel = ",  ".join(f"x{j} = x{k}^{m[j]}·ζ^{key[i]}" if m[k] == 1 else f"x{j}^{m[k]} ~ x{k}^{m[j]} (offset {key[i]})" for i, j in enumerate(others))
        print(f"    coset direction {m}: {rel}   [{size} ordered points, covers {cov} scalene pair-free sets]")
    print(f"    uncovered scalene pair-free sets: {len(remaining)}  {sorted(remaining)[:6]}")
if __name__ == "__main__":
    for n in (32, 64):
        data = mvec(n)
        for name, (u, w) in REPS.items(): analyse(name, u, w, n, data)
