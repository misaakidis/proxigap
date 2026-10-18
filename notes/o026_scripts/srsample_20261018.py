"""(SR) sampled test: uniform sample of M configurations from the pair-poor slice (conductor 32, size 13, <= 4 pairs), first window minor
at s = 0, 2, 4, 6 for primes of ~20, 24, 28, 31 bits; largest sample fibre (all values / nonzero) and its scaled value against sqrt|Z|."""
import math, time, sys, numpy as np
from sympy import nextprime
N, h, t = 32, 16, 13
TOTAL = 341447680
M = int(sys.argv[1])
rng = np.random.default_rng(7)
from math import comb
weights = np.array([comb(16, w) * comb(16 - w, t - 2 * w) * 2 ** (t - 2 * w) for w in range(5)], dtype=float)
assert int(weights.sum()) == TOTAL
ws = rng.choice(5, size=M, p=weights / weights.sum())
EXP = np.zeros((M, t), dtype=np.int64)
for w in range(5):
    idx = np.nonzero(ws == w)[0]
    if idx.size == 0: continue
    u = t - 2 * w
    keys = rng.random((idx.size, h)).argsort(axis=1)[:, :w + u]   # random distinct classes
    P = keys[:, :w]; Sg = keys[:, w:]
    sheets = rng.integers(0, 2, size=(idx.size, u))
    EXP[idx] = np.concatenate([P, P + h, Sg + h * sheets], axis=1)
def prime_near(bits):
    q = 2**bits
    while True:
        q = nextprime(q)
        if (q - 1) % N == 0: return q
for bits in (20, 24, 28, 31):
    p = prime_near(bits)
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: break
    pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
    t0 = time.time()
    R = np.zeros((M, 11), dtype=np.int64); R[:, 0] = 1
    for i0 in range(0, M, 2_000_000):
        X = pw[EXP[i0:i0 + 2_000_000]]; Rc = R[i0:i0 + 2_000_000]
        for k in range(t):
            for j in range(min(k + 1, 10), 0, -1):
                Rc[:, j] = (Rc[:, j] + X[:, k] * Rc[:, j - 1]) % p
    out = []
    for s in (0, 2, 4):
        D = (R[:, s] * R[:, s + 5] - R[:, s + 1] * R[:, s + 4]) % p
        v, c = np.unique(D, return_counts=True)
        z = int(c[0]) if v[0] == 0 else 0
        cnz = c[1:] if v[0] == 0 else c
        scale = TOTAL / M
        out.append(f"s={s}: zero-fibre {z} (scaled {z*scale/math.sqrt(TOTAL):.3f} sqrt|Z|), max nonzero fibre {int(cnz.max())} (scaled {cnz.max()*scale/math.sqrt(TOTAL):.3f} sqrt|Z|), sample mean {M/p:.3f}")
    print(f"p ~ 2^{bits} ({p}): " + "; ".join(out) + f"  ({time.time()-t0:.0f} s)", flush=True)
