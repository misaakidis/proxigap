"""Sector (quotient-level) resultants at the prize's Planck quotient mu_128 and the squeeze.

Within one channel the minors are quotient Vandermondes ({2}-units: never divisible by an odd prime).  Odd primes enter through
transversal resultants of several incidences on the quotient line; the pencil-concurrency integers
alpha = det[[1, a+b, ab], [1, c+d, cd], [1, e+f, ef]] (a..f distinct quotient points) have at most 12 monomials, so |sigma(alpha)| <= 12
for every embedding and |N_{Q(zeta_n)/Q}(alpha)| <= 12^{phi(n)}.  At n = 128 (phi = 64): 12^64 ~ 2^229.4 < r ~ 2^254.86, so by the
product formula no such alpha can be divisible by a prime above r unless alpha = 0 (a characteristic-0 concurrency).
This script: (1) the monomial bound L(t) for fibre-size-t pencil resultants (3x3 minors of the 3 x (t+1) locator matrix) and
the squeeze threshold L < 2^{log2 r / phi}; (2) a sample of concurrency integers on mu_128: max |sigma|, log2 |N| (float, from
the 64 embeddings), and the fraction that vanish in characteristic 0.
usage: python3 sector.py n samples seed
"""
import sys, itertools, math, cmath, random
from math import comb
n, S, SEED = map(int, sys.argv[1:4]); phi = n // 2
LOG2R = 254.857
rng = random.Random(SEED)
print(f"quotient mu_{n}: degree phi = {phi}; squeeze threshold on the house: H < 2^(log2 r / phi) = {2 ** (LOG2R / phi):.2f}",
      flush=True)
for t in range(2, 6):
    w = [comb(t, j) for j in range(t + 1)]
    L = max(6 * w[i] * w[j] * w[k] for i, j, k in itertools.combinations(range(t + 1), 3))
    print(f"  fibre size t = {t}: pencil resultants have at most L = {L} monomials; certified by the house bound: "
          f"{L ** phi < 2 ** LOG2R} (log2 L^phi = {phi * math.log2(L):.1f})", flush=True)
zs = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
emb_t = [t for t in range(1, n, 2)][:phi]                     # embeddings zeta -> zeta^t, t odd (one per conjugate pair suffices for |N|)
mx = 0.0; logs = []; zero = 0
for _ in range(S):
    a, b, c, d, e, f = rng.sample(range(n), 6)
    def alpha(t):
        Z = lambda k: zs[(k * t) % n]
        A = [[1, Z(a) + Z(b), Z(a + b)], [1, Z(c) + Z(d), Z(c + d)], [1, Z(e) + Z(f), Z(e + f)]]
        return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
    vals = [abs(alpha(t)) for t in range(1, n, 2)]           # all phi(n) = n/2 embeddings
    if min(vals) < 1e-9:
        zero += 1; continue
    mx = max(mx, max(vals))
    logs.append(sum(math.log2(v) for v in vals))
logs.sort()
print(f"  sample of {S} concurrency integers on mu_{n}: vanishing in characteristic 0: {zero}; max |sigma| = {mx:.3f} (bound 12); "
      f"log2|N|: median {logs[len(logs) // 2]:.1f}, max {logs[-1]:.1f} (bound {phi * math.log2(12):.1f}; log2 r = {LOG2R})",
      flush=True)
