"""2-adic Chebotarev (Evans-Isaacs at Phi_{2^m}(1) = 2): a k x k minor of the Fourier matrix F_N (N = 2^m) with row set A
vanishes in characteristic 0 only if the Weyl dimension d_A = prod_{i<j}(a_j - a_i)/(j - i) is even.
Exact: det(zeta^{a_i b_j}) = sum_sigma sgn * zeta^{sum a_i b_sigma(i)} reduced in Z[x]/(x^{N/2}+1). Also counts minors that vanish
mod a split prime p (zeta -> omega) but not in characteristic 0. Translation invariance: 0 in A and 0 in B.
usage: python3 parity.py N kmax p1 p2 ...
"""
import sys, itertools
import numpy as np
from math import prod

N, kmax = int(sys.argv[1]), int(sys.argv[2]); primes = list(map(int, sys.argv[3:]))
H = N // 2


def weyl(A):
    num = prod(A[j] - A[i] for i in range(len(A)) for j in range(i + 1, len(A)))
    den = prod(j - i for i in range(len(A)) for j in range(i + 1, len(A)))
    return num // den


for k in range(2, kmax + 1):
    perms = list(itertools.permutations(range(k)))
    sgn = np.array([1 if sum(1 for i in range(k) for j in range(i + 1, k) if s[i] > s[j]) % 2 == 0 else -1 for s in perms])
    P = np.array(perms)
    rows = [A for A in itertools.combinations(range(N), k) if A[0] == 0]
    cols = [B for B in itertools.combinations(range(N), k) if B[0] == 0]
    Bm = np.array(cols)                                       # (nB, k)
    stats = {'odd': [0, 0], 'even': [0, 0]}; acc = {p: [0, 0] for p in primes}
    roots = {}
    for p in primes:
        g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), H, p) != 1)
        roots[p] = pow(g, (p - 1) // N, p)
    for A in rows:
        Av = np.array(A)
        # exponents for each column set and permutation: sum_i a_i * b_{sigma(i)}
        E = (Bm[:, P] * Av[None, None, :]).sum(2) % N          # (nB, k!)
        coeff = np.zeros((len(cols), H), dtype=np.int64)
        sign = np.where(E >= H, -1, 1) * sgn[None, :]
        Er = E % H
        for t in range(len(perms)):
            np.add.at(coeff, (np.arange(len(cols)), Er[:, t]), sign[:, t])
        zero0 = np.all(coeff == 0, axis=1)
        par = 'odd' if weyl(A) % 2 else 'even'
        stats[par][0] += len(cols); stats[par][1] += int(zero0.sum())
        for p in primes:
            w = roots[p]; pw = np.array([pow(w, j, p) for j in range(H)], dtype=np.int64)
            val = (coeff % p * pw[None, :] % p).sum(1) % p
            acc[p][0] += int(((val == 0) & ~zero0 & (par == 'odd')).sum())
            acc[p][1] += int(((val == 0) & ~zero0 & (par == 'even')).sum())
    print(f"N={N} k={k}: odd-Weyl rows: minors {stats['odd'][0]}, vanishing in char 0: {stats['odd'][1]} | "
          f"even-Weyl rows: minors {stats['even'][0]}, vanishing in char 0: {stats['even'][1]} | "
          + " ".join(f"p={p}: accidental (odd,even)={tuple(acc[p])}" for p in primes), flush=True)
