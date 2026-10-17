"""resonance spectroscopy on the prime axis (scratch): conductor 32, pair-free 7-subsets of mu_32 (11440 x 128 = 1464320 sets),
record accidents e_j(E) = 0 mod P for j = 1..7 at every prime p = 1 mod 32 in [PMIN, PMAX], against lambda_1 of the level-32 lattice
(p, zeta_32 - r) (dim 16, exact by fpylll enumeration) and the Poisson mean |family|/p."""
import sys, time, itertools, math
import numpy as np
from sympy import isprime
from fpylll import IntegerMatrix, LLL, GSO, Enumeration
PMIN, PMAX = int(sys.argv[1]), int(sys.argv[2])
n = 16
pairs = list(itertools.combinations(range(16), 7))
signs = np.array(list(itertools.product((0, 1), repeat=7)), dtype=np.int64)  # sheet bits
P = np.array(pairs, dtype=np.int64)                                            # 11440 x 7
# exponents: pair i on sheet s -> exponent i + 16 s  (mu_32: x^16 = -1)
EXP = (P[:, None, :] + 16 * signs[None, :, :]).reshape(-1, 7)                   # 1464320 x 7
def records_mod(xs, p):
    """e_j for j = 0..7 of the rows of xs (N x 7) mod p."""
    N = xs.shape[0]
    E = np.zeros((N, 8), dtype=np.int64); E[:, 0] = 1
    for k in range(7):
        x = xs[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E
def lam1(p, r):
    rows = [[p] + [0] * (n - 1)] + [[(-pow(r, g, p)) % p] + [1 if i == g else 0 for i in range(1, n)] for g in range(1, n)]
    A = IntegerMatrix.from_matrix(rows); LLL.reduction(A)
    M = GSO.Mat(A); M.update_gso()
    R2 = float(sum(int(t) ** 2 for t in A[0]))
    sol = Enumeration(M, nr_solutions=1).enumerate(0, n, R2 + 0.5, 0)
    return math.sqrt(sol[0][0])
def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // 32, p)
        if pow(r, 16, p) != 1: return r
t0 = time.time()
out = []
p = PMIN - (PMIN % 32) + 1
while p <= PMAX:
    if isprime(p):
        r = prim_root(p)
        pw = np.array([pow(r, m, p) for m in range(32)], dtype=np.int64)
        E = records_mod(pw[EXP], p)
        acc = [int(np.count_nonzero(E[:, j] == 0)) for j in range(1, 8)]
        out.append((p, lam1(p, r), acc))
        print(p, f"{out[-1][1]:.3f}", acc, flush=True)
    p += 32
print(f"done {len(out)} primes in {time.time()-t0:.0f} s", flush=True)
