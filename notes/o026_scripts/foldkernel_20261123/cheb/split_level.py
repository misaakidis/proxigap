"""Split-place Chebotarev at level j (§66): rows A = (N/2^j) A', so the minor det(omega^{a_i b_l}) lies in Q(zeta_{2^j})
(degree 2^{j-1}) with Schur factor of absolute value <= d_{A'} at every embedding. Claim: if d_{A'}^{2^{j-1}} < p, the
minor vanishes mod p only if it vanishes in characteristic 0. Exact check over all A' (k <= 4) and all column sets B,
counting accidental zeros (zero mod p, nonzero in char 0) split by whether the norm bound holds.
usage: python3 split_level.py N j p ...
"""
import sys, itertools
import numpy as np
from math import prod

N, j = int(sys.argv[1]), int(sys.argv[2]); primes = list(map(int, sys.argv[3:]))
n = 2 ** j; H = n // 2; step = N // n


def weyl(A):
    k = len(A)
    return prod(A[t] - A[s] for s in range(k) for t in range(s + 1, k)) // prod(t - s for s in range(k) for t in range(s + 1, k))


for k in range(2, 5):
    perms = list(itertools.permutations(range(k)))
    sgn = np.array([1 if sum(1 for a in range(k) for b in range(a + 1, k) if s[a] > s[b]) % 2 == 0 else -1 for s in perms])
    P = np.array(perms)
    cols = np.array([B for B in itertools.combinations(range(N), k) if B[0] == 0])
    res = {p: [0, 0, 0] for p in primes}   # accidents with bound holding, accidents with bound failing, minors checked
    for Ap in itertools.combinations(range(n), k):
        if Ap[0] != 0: continue
        d = weyl(Ap)
        E = (cols[:, P] * np.array(Ap)[None, None, :]).sum(2) % n      # exponents in mu_{2^j}
        coeff = np.zeros((len(cols), H), dtype=np.int64)
        sign = np.where(E >= H, -1, 1) * sgn[None, :]
        for t in range(len(perms)):
            np.add.at(coeff, (np.arange(len(cols)), E[:, t] % H), sign[:, t])
        z0 = np.all(coeff == 0, axis=1)
        for p in primes:
            g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // n, p), H, p) != 1)
            w = pow(g, (p - 1) // n, p); pw = np.array([pow(w, i, p) for i in range(H)], dtype=np.int64)
            val = (coeff % p * pw[None, :] % p).sum(1) % p
            acc = int(((val == 0) & ~z0).sum())
            holds = d ** (2 ** (j - 1)) < p
            res[p][0 if holds else 1] += acc; res[p][2] += len(cols)
    print(f"N={N} level j={j} (mu_{n}) k={k}: " + " | ".join(f"p={p}: accidents where bound holds={r[0]}, where it fails={r[1]} (of {r[2]})" for p, r in res.items()), flush=True)
