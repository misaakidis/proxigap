import sys, os, json, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import *
from analyse import five_bounds
n = 64; base = [1, 17, 33, 49, 5, 37, 9]; rows = []; t0 = time.time()
for lift in itertools.product((0, 1), repeat=7):
    ks = [k + 64 * l for k, l in zip(base, lift)]
    f = phi(ks); v = val_rung(f, n)
    lo = min(f); odd = [e - lo for e, g in f.items() if g % 2]          # Lucas: c_j odd iff #{odd g_e : j subset of bits of E} is odd
    w0 = next(j for j in range(max(odd) + 1) if sum(1 for E in odd if E & j == j) % 2)
    lo, hi = five_bounds(ks, n, list(range(7)))
    rows.append((ks, v, w0, lo, hi))
from collections import Counter
print("lifts of the failing fold at 64:", Counter((v == w0, 'v<=max' if v <= hi else 'v>max') for _, v, w0, lo, hi in rows))
print("v, w0, max five-point:", sorted(Counter((v, w0, hi) for _, v, w0, lo, hi in rows).items()))
json.dump(rows, open('fold64.json', 'w'))
