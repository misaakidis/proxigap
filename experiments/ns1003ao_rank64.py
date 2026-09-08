#!/usr/bin/env python3
"""
NS1003 section 71 [T] -- (K2) certified outright at ranks 32, 64, 72, 80: no nonzero {-2..2}-vector in the ideal lattice at conductor 2h.
"""
"""(K2) at rank h = 64 (conductor 128) for r_BLS12-381: is there a nonzero v in {-2..2}^64 with sum v_i g^i = 0 mod r,
g of order 128?  Lattice L = {v : sum v_i g^i = 0 mod r}, det r, dimension 64; box radius 2*sqrt(64) = 16;
GH = sqrt(64/(2 pi e)) r^{1/64} ~ 30.7.  Certify lambda_1 > 16 by exact enumeration after BKZ.  Also rank 80 and 84."""
import sys, time, math
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
def cert(h, R):
    order = 2 * h
    for t in range(2, 200):
        g = pow(t, (r - 1) // order, r)
        if pow(g, order // 2, r) == r - 1: break
    ys = [pow(g, i, r) for i in range(h)]; inv0 = pow(ys[0], -1, r)
    B = IntegerMatrix(h, h); B[0, 0] = r
    for k in range(1, h): B[k, 0] = (-ys[k] * inv0) % r; B[k, k] = 1
    t0 = time.time(); LLL.reduction(B)
    beta = min(40, h - 2)
    BKZ.reduction(B, BKZ.Param(block_size=beta, max_loops=8, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS))
    M = GSO.Mat(B, float_type="ld"); M.update_gso()
    b1 = math.sqrt(M.get_r(0, 0)); gh = math.sqrt(h / (2 * math.pi * math.e)) * r ** (1.0 / h)
    print(f"h={h}: after BKZ-{beta} shortest basis vector {b1:.2f}, GH {gh:.2f}, box radius {R:.2f}  [{time.time()-t0:.0f}s]", flush=True)
    t0 = time.time()
    try:
        E = Enumeration(M, nr_solutions=20); sols = E.enumerate(0, h, R * R, 0)
        print(f"   FOUND {len(sols)} vectors of norm <= {R}: shortest norm^2 {min(s[0] for s in sols):.1f}  [{time.time()-t0:.0f}s]", flush=True)
        return False
    except EnumerationError:
        print(f"   NONE: certified lambda_1 > {R:.2f}  [{time.time()-t0:.0f}s]", flush=True)
        return True
for h in (32, 64, 72, 80):
    cert(h, 2 * math.sqrt(h))
