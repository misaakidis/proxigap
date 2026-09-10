#!/usr/bin/env python3
"""
NS1003 section 62 -- a reproducible partial certificate at the named prime.

L_I = { u in Z^82 : sum_{i<82} u_i g^i = 0 mod r },  r = the BLS12-381 scalar prime,  g of order 256.
Section 61: the injective-subfamily certificate for (C_p) is lambda_1(L_I) > 2 sqrt(82) = 18.11.
This harness rebuilds L_I from r and g, LLL/BKZ-reduces it, and runs an EXACT (unpruned)
enumeration to radius R; an EnumerationError is the certificate  lambda_1(L_I) > R.
Effective meaning: no two admissible certificates on I = [0,82) whose difference has energy
<= R^2 collide mod r.  R = 12 (energy 144) runs in a few minutes; section 59's energy floor was 16.
The GSO is computed in long double where available.  Usage: [R]  (default 12).
"""
import sys, time, math
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError

R_PRIME = 52435875175126190479447740508185965837690552500527637822603658699938581184513

def root_of_order_256(r):
    for t in range(2, 1000):
        g = pow(t, (r-1)//256, r)
        if pow(g, 128, r) == r-1: return g
    raise RuntimeError

def build(r, g, I):
    d = len(I); ys = [pow(g, i, r) for i in I]; inv0 = pow(ys[0], -1, r)
    B = IntegerMatrix(d, d); B[0, 0] = r
    for k in range(1, d): B[k, 0] = (-ys[k]*inv0) % r; B[k, k] = 1
    return B, ys

def main():
    R = float(sys.argv[1]) if len(sys.argv) > 1 else 12.0
    r = R_PRIME; g = root_of_order_256(r); I = list(range(82)); d = 82
    assert (r-1) % 256 == 0 and pow(g, 256, r) == 1
    B, ys = build(r, g, I); t0 = time.time()
    LLL.reduction(B)
    for beta in (20, 30, 40):
        BKZ.reduction(B, BKZ.Param(block_size=beta, max_loops=8, flags=BKZ.AUTO_ABORT|BKZ.MAX_LOOPS))
    # every basis vector is a genuine relation
    for i in range(d):
        assert sum(B[i, j]*ys[j] for j in range(d)) % r == 0
    shortest = min(math.sqrt(sum(B[i, j]**2 for j in range(d))) for i in range(d))
    print(f"lattice rebuilt and BKZ-40 reduced: shortest basis vector {shortest:.3f}  [{time.time()-t0:.0f}s]")
    try:
        M = GSO.Mat(B, float_type="ld"); prec = "long double"
    except Exception:
        M = GSO.Mat(B); prec = "double"
    M.update_gso()
    E = Enumeration(M, nr_solutions=100); t1 = time.time()
    try:
        sols = E.enumerate(0, d, R*R, 0)
        print(f"radius {R}: vector(s) FOUND, shortest {math.sqrt(sols[0][0]):.3f} -- no certificate at this radius")
        assert False, "a lattice vector of norm <= R exists"
    except EnumerationError:
        print(f"radius {R}: NONE -- CERTIFIED lambda_1(L_I) > {R} at the named prime "
              f"(exact enumeration, GSO in {prec})  [{time.time()-t1:.0f}s]")
    print("PASS")

if __name__ == "__main__":
    main()
