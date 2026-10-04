# Orbit test: <5> = {c = 1 mod 4} acts on configurations by k -> c k mod 2 n0 (rebalanced to (-n0, n0], k = 1 mod 4).
# Claim: the action is free (orbits of size n0/2) and (w0, exact content, Newton polygon) are constant on orbits.
import sys, itertools, time
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from galois1 import build, mod_1pi, ord_at_1, newton, taylor_vals, exact_content

def canon(ks, n0):
    out = []
    for k in ks:
        k %= 2 * n0
        if k % 4 == 3: k = (-k) % (2 * n0)          # choose the representative = 1 mod 4 of the pair {k, -k}
        if k > n0: k -= 2 * n0                      # balanced lift in (-n0, n0]
        out.append(k)
    return tuple(sorted(out))

def orbit(ks, n0):
    cs = [c for c in range(1, 2 * n0, 4)]
    return {canon([c * k for k in ks], n0) for c in cs}

def invariants(ks, n0):
    Q1, Q2, G = build(list(ks))
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    w0 = ord_at_1(mod_1pi(G2))
    segs = tuple((str(s), L, int(h)) for s, L, h in newton(taylor_vals(G2)) if s <= 1)
    es, M = exact_content(G2, n0)
    return w0, M, segs, tuple(sorted((m, e) for m, e in es.items() if e))

if __name__ == "__main__":
    n0 = int(sys.argv[1]); n1 = int(sys.argv[2])
    labels = [1 + 4 * j for j in range(n0 // 4)]
    configs = set()
    for labs in itertools.combinations(labels, n1):
        for bits in itertools.product((0, 1), repeat=n1 - 1):
            configs.add(canon([labs[0]] + [l + n0 * bt for l, bt in zip(labs[1:], bits)], n0))
    print(f"n0={n0} n1={n1}: {len(configs)} configurations")
    seen = set(); orbits = []
    for c in sorted(configs):
        if c in seen: continue
        o = orbit(c, n0); orbits.append(o); seen |= o
    sizes = sorted({len(o) for o in orbits})
    print(f"  {len(orbits)} orbits, sizes {sizes}  (free action iff sizes == [{n0//2}])")
    t0 = time.time(); bad = 0; summary = {}
    for o in orbits:
        vals = {invariants(c, n0) for c in o}
        if len(vals) != 1: bad += 1; print("  NON-INVARIANT orbit:", sorted(o)[:2], vals)
        inv = next(iter(vals)); summary[min(o)] = inv
    print(f"  orbits with non-constant invariants: {bad}   ({time.time()-t0:.0f}s)")
    from collections import Counter
    print("  near counts over orbits:", Counter(w - M for (w, M, _, _) in summary.values()))
    print("  w0 over orbits:", Counter(w for (w, M, _, _) in summary.values()))
    for rep, (w0, M, segs, es) in sorted(summary.items())[:6]:
        print(f"  rep={rep}: w0={w0} M={M} e_m={es} polygon={segs}")
