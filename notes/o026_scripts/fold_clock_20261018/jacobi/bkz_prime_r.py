"""How short is the shortest vector of the prime ideal P_r = (r, zeta - w) in Z[zeta_256] (coefficient norm)?  LLL gave norm^2 = 1226;
Gaussian heuristic 118.  A TERNARY vector (entries in {-1,0,1}) in P_r would be an accidental signed vanishing sum of 256th roots of
unity modulo r, which is exactly what the linear warm-up (note section 48) needs to exclude.  BKZ with increasing block size on the
LLL-reduced basis (entries are small after LLL, so double precision is fine); report the shortest norm^2 found, its entry profile,
and whether any basis vector is ternary."""
import random, time, sys
from flint import fmpz_mat
from fpylll import IntegerMatrix, LLL, BKZ, GSO
from fpylll.algorithms.bkz2 import BKZReduction
from jacobi_tower import ideal_basis
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
random.seed(1)
while True:
    x0 = random.randrange(2, r); w0 = pow(x0, (r-1)//256, r)
    if pow(w0, 128, r) != 1: break
phi = 128
B = fmpz_mat(ideal_basis(r, w0, 256, [1])).lll()
rows = [[int(B[i, j]) for j in range(phi)] for i in range(phi)]
A = IntegerMatrix.from_matrix(rows)
def report(tag):
    best = min(sum(A[i, j]**2 for j in range(phi)) for i in range(phi))
    bi = min(range(phi), key=lambda i: sum(A[i, j]**2 for j in range(phi)))
    v = [A[bi, j] for j in range(phi)]
    tern = any(all(abs(A[i, j]) <= 1 for j in range(phi)) for i in range(phi))
    print("%s: shortest norm^2 %d, max|entry| %d, support %d, ternary basis vector present: %s" % (tag, best, max(abs(c) for c in v), sum(1 for c in v if c), tern), flush=True)
report("LLL")
M = GSO.Mat(A, float_type="ld"); M.update_gso()
for bs in (10, 20, 30, 40, 50):
    t0 = time.time(); BKZReduction(M)(BKZ.Param(block_size=bs, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS, max_loops=6)); report("BKZ-%d (%.0fs)" % (bs, time.time()-t0))
