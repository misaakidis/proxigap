"""Spectral flatness of the minor modulo split primes (the Fourier form of the conjecture, note 10.9).
Conductor 32, line (x^20,x^18), |T| = 14, minor D in Z[zeta_32]; for each split prime p = 1 mod 32 pick omega of order 32, reduce
D(T) mod p over a sample of configurations, form the histogram H(v), and compute S(t) = sum_v H(v) e(tv/p) for all t.
Flat spectrum (uniform values) predicts |S(t)|^2 ~ n * Exp(1) for t != 0, so max_t |S(t)|^2 ~ n * ln p and the fraction of t with
|S(t)|^2 > 3n is ~ e^{-3} = 5%.  Also the mass at zero (accidents) against n/p.
"""
import sys, random, math
import numpy as np
sys.argv = [sys.argv[0]]
exec(open("notes/o026_scripts/fold_clock_20261018/ideal_mass_c32.py").read().split('if __name__ == "__main__":')[0])
rng = random.Random(9)
h = 14; c = 17; A, B = 20 - c, 18 - c
n = 40000
minors = []
while len(minors) < n:
    T = sorted(rng.sample(range(N), h))
    E = esym(T); e = lambda k: E[k] if 0 <= k <= h else [0]*PHI
    m = sub(mul(e(A), e(B+1)), mul(e(A+1), e(B)))
    if any(m): minors.append(m)
M = np.array(minors, dtype=object)
def root32(p):
    for g in range(2, p):
        w = pow(g, (p-1)//32, p)
        if pow(w, 16, p) == p-1: return w
primes = [97, 193, 257, 449, 1153, 2017, 4001, 8161, 16033, 32801, 65537, 131009]
primes = [p for p in primes if all(p % q for q in range(2, int(p**0.5)+1)) and p % 32 == 1]
print(f"n = {n} sampled configurations, conductor 32")
print(f"{'p':>7} {'omega':>6} | {'acc':>4} {'n/p':>7} | {'max|S|^2/n':>10} {'ln p':>5} | {'frac>3n':>8} {'mean|S|^2/n':>12}")
for p in primes:
    w = root32(p); pw = [pow(w, k, p) for k in range(PHI)]
    vals = np.zeros(p, dtype=np.int64)
    for m in minors:
        v = 0
        for k in range(PHI): v = (v + int(m[k]) * pw[k]) % p
        vals[v] += 1
    S = np.fft.fft(vals.astype(float))
    pw2 = np.abs(S[1:])**2 / n
    print(f"{p:>7} {w:>6} | {vals[0]:>4} {n/p:>7.2f} | {pw2.max():>10.2f} {math.log(p):>5.2f} | {np.mean(pw2 > 3):>8.3f} {pw2.mean():>12.3f}")
