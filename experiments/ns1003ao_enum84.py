#!/usr/bin/env python3
"""
NS1003 section 71 [R] -- the dimension-84 certificate for the Plotkin closure: usage  ns1003ao_enum84.py 84 12 13.5 14
"""
"""Certificate on I = [0, 84) at radii 12, 13.5, 14: lambda_1(L_I) > R by exact enumeration after BKZ-40.
With Plotkin's clique bound every collision class of the ternary family on I has <= N(R) members,
N(R) = floor((R^2+1)/(R^2+1-2|I|)), so the distinct certificates number >= |F|/N(R)."""
import sys, time, math
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
d = int(sys.argv[1]) if len(sys.argv) > 1 else 84
radii = [float(x) for x in sys.argv[2:]] or [12.0, 13.5, 14.0]
for t in range(2, 200):
    g = pow(t, (r - 1) // 256, r)
    if pow(g, 128, r) == r - 1: break
ys = [pow(g, i, r) for i in range(d)]; inv0 = pow(ys[0], -1, r)
B = IntegerMatrix(d, d); B[0, 0] = r
for k in range(1, d): B[k, 0] = (-ys[k] * inv0) % r; B[k, k] = 1
t0 = time.time(); LLL.reduction(B)
BKZ.reduction(B, BKZ.Param(block_size=40, max_loops=8, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS))
M = GSO.Mat(B, float_type="ld"); M.update_gso()
gh = math.sqrt(d / (2 * math.pi * math.e)) * r ** (1.0 / d)
print(f"I=[0,{d}): BKZ-40 shortest basis vector {math.sqrt(M.get_r(0,0)):.3f}, GH {gh:.2f}, box radius {2*math.sqrt(d):.2f}  [{time.time()-t0:.0f}s]", flush=True)
with open(f"/tmp/basis{d}_bkz40.txt", "w") as f: f.write(str(B))
for R in radii:
    t0 = time.time()
    try:
        E = Enumeration(M, nr_solutions=50); sols = E.enumerate(0, d, R * R, 0)
        print(f"radius {R}: FOUND {len(sols)} vectors, min norm^2 {min(s[0] for s in sols):.1f}  [{time.time()-t0:.0f}s]", flush=True)
        break
    except EnumerationError:
        N = int((R * R + 1) // (R * R + 1 - 2 * d)) if R * R + 1 > 2 * d else None
        print(f"radius {R}: NONE -- certified lambda_1(L_I) > {R}; Plotkin class bound N = {N}  [{time.time()-t0:.0f}s]", flush=True)
