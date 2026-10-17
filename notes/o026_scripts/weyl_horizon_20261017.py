"""Weyl sums of the minor over the slice (scratch): conductor N = 16, all 8008 6-subsets, minor of the untuned (0,1) monomial pencil
D(E) = e_4 e_1 - e_2 e_3 mod p for p = 1 mod 16; Phi(a) = sum_E psi(a D(E)); report max_{a != 0} |Phi(a) - Z| / sqrt(|S| - Z) with Z the
number of exact zeros (the a-independent part), against the random expectation sqrt(2 ln p)."""
import sys, itertools, math, numpy as np
from sympy import primerange
N = int(sys.argv[1]); t = N // 2 - 2; n = t // 2 + 1
PMIN, PMAX, SAMPLE = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 0
rng = np.random.default_rng(1)
if SAMPLE:
    fam = np.array(list({tuple(sorted(rng.choice(N, t, replace=False))) for _ in range(2 * SAMPLE)})[:SAMPLE], dtype=np.int64)
else:
    fam = np.array(list(itertools.combinations(range(N), t)), dtype=np.int64)
def records_mod(xs, p):
    E = np.zeros((xs.shape[0], t + 1), dtype=np.int64); E[:, 0] = 1
    for k in range(t):
        x = xs[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E
def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: return r
out = []
for p in primerange(PMIN, PMAX):
    if (p - 1) % N: continue
    r = prim_root(p); pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
    E = records_mod(pw[fam], p)
    D = (E[:, n] * E[:, n - 3] - E[:, n - 2] * E[:, n - 1]) % p      # e_4 e_1 - e_2 e_3 at n = 4
    h = np.bincount(D, minlength=p).astype(float)
    Z = h[0]
    Phi = np.fft.fft(h)                                              # Phi(a) = sum_v h(v) e(-a v / p): same max modulus
    thermal = np.abs(Phi[1:] - Z)
    mx = thermal.max(); amax = int(np.argmax(thermal)) + 1
    norm = math.sqrt(len(fam) - Z)
    out.append((p, int(Z), mx / norm, math.sqrt(2 * math.log(p))))
    print(f"p={p}: exact zeros {int(Z)}, max_a |Phi(a)-Z|/sqrt(|S|-Z) = {mx/norm:.2f} (random ~ {math.sqrt(2*math.log(p)):.2f}), mean {thermal.mean()/norm:.2f}, at a={amax}", flush=True)
r = np.array([o[2] for o in out]); print(f"{len(out)} primes: max normalised Weyl sum {r.max():.2f}, mean {r.mean():.2f}, random expectation {np.mean([o[3] for o in out]):.2f}")
