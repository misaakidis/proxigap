#!/usr/bin/env python3
"""R127: the HOLE-MASS SPECTRUM.  R63 banked fibre = PTE-equivalence class,
Lambda_max = max class size, MOUTHS = Lambda_max - 1.  A "hole" is a DEGENERATE
FIBRE (class size >= 2); its size in bits is log2(class size).  This measures the
full fibre-size distribution -- the hole-mass spectrum -- exactly.
House conventions; exact modular arithmetic."""
import itertools, math
from collections import defaultdict, Counter

def gen(p, n):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if g != 1 and pow(g, n//2, p) != 1: return g
    raise RuntimeError

def spectrum(n, t, q, p):
    g = gen(p, n)
    pw = [[pow(g, (r*x) % n, p) for x in range(n)] for r in range(q+1)]
    B = defaultdict(int)
    for S in itertools.combinations(range(n), t):
        B[tuple(sum(pw[r][x] for x in S) % p for r in range(1, q+1))] += 1
    sizes = Counter(B.values())
    tot_fib = len(B); deg = sum(c for s, c in sizes.items() if s >= 2)
    hidden = sum(c * math.log2(s) for s, c in sizes.items() if s >= 2)
    return sizes, tot_fib, deg, hidden

print("THE HOLE-MASS SPECTRUM: fibre-size distribution (size = configurations per syndrome)")
print("  a HOLE is a fibre of size >= 2;  hole size in bits = log2(fibre size);")
print("  MOUTHS = size - 1 (R63).  Total hidden information = sum over holes of log2(size).\n")
for (n, t) in [(16, 4), (16, 8)]:
    for q in [1, 2, 3]:
        for p in [17, 97, 193]:
            if p % n != 1: continue
            sizes, tot, deg, hid = spectrum(n, t, q, p)
            top = sorted(sizes.items())[:6]
            lam = max(sizes)
            print(f"  n={n} t={t} q={q} p={p:>4}: fibres={tot:>5}  degenerate(holes)={deg:>5}"
                  f"  Lambda_max={lam:>4} (mouths {lam-1})  hidden={hid:>9.2f} bits")
            print(f"       size->count {dict(top)}{' ...' if len(sizes)>6 else ''}")
