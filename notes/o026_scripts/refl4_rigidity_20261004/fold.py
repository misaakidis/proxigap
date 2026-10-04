import sys, os, json, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import *
sys.path.insert(0, os.path.join(HERE, '..', 'refl4_20261002')); from resid import x_coeffs
from analyse import five_bounds
n = 64; base = [1, 17, 33, 49, 5, 37, 9]; rows = []
for lift in itertools.product((0, 1), repeat=7):
    ks = [k + 64 * l for k, l in zip(base, lift)]
    f = phi(ks); v = val_rung(f, n); c = x_coeffs(f); w0 = next(j for j in range(len(c)) if c[j] % 2)
    lo, hi = five_bounds(ks, n, list(range(7)))
    rows.append((ks, v, w0, lo, hi))
from collections import Counter
print("lifts of the failing fold at 64:", Counter((v == w0, 'v<=max' if v <= hi else 'v>max') for _, v, w0, lo, hi in rows))
print("v, w0, max five-point:", sorted(Counter((v, w0, hi) for _, v, w0, lo, hi in rows).items()))
json.dump(rows, open('fold64.json', 'w'))
