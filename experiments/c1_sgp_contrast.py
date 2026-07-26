#!/usr/bin/env python3
"""Across-orbit contrast for the sparsity proxy P(a) = min log-spread over generators.

Within a fixed norm 2^a*p all ideals are Galois-conjugate, so there is no contrast
there. The contrast must be across PRIMES: compare P for ideals over HOT primes
(which admit a sparse generator) against ideals over NON-HOT window primes (which
do not).

Method, at n where h(Q(zeta_n)) = 1 so every ideal is principal (n <= 32):
  q  = window prime, omega = a root of order n mod q
  Q  = ker( O -> F_q,  zeta |-> omega ),  a sublattice of index q in Z^{phi(n)}
       basis: q*e_0  and  e_i - omega^i * e_0
  LLL-reduce, hunt short vectors v with |N(v)| = 2^a * q  (a generator of p_2^a * Q)
  P = min over cyclotomic-unit multiples of the log-spread of v.
"""
import sys, math, itertools
from fractions import Fraction
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c1_pi_newton import norm as pnorm

def lll(B, delta=0.75):
    B = [list(map(int, b)) for b in B]; n = len(B)
    def dot(u, v): return sum(x*y for x, y in zip(u, v))
    def gso(B):
        Bs = []; mu = [[Fraction(0)]*n for _ in range(n)]
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                d = dot(Bs[j], Bs[j])
                mu[i][j] = Fraction(dot([Fraction(x) for x in B[i]], Bs[j]), 1)/d if d else Fraction(0)
                v = [a - mu[i][j]*b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gso(B); k = 1
    while k < n:
        for j in range(k-1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                r = int(mu[k][j] + Fraction(1, 2)) if mu[k][j] > 0 else -int(-mu[k][j] + Fraction(1, 2))
                B[k] = [a - r*b for a, b in zip(B[k], B[j])]
                Bs, mu = gso(B)
        if sum(x*x for x in Bs[k]) >= (Fraction(delta) - mu[k][k-1]**2) * sum(x*x for x in Bs[k-1]):
            k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]; Bs, mu = gso(B); k = max(k-1, 1)
    return B

def spread(vec, n):
    js = [j for j in range(n) if math.gcd(j, n) == 1]
    a = np.array([abs(sum(c*np.exp(2j*np.pi*j*e/n) for e, c in enumerate(vec) if c)) for j in js])
    if a.min() <= 0: return None, None
    return float(np.log(a.max()) - np.log(a.min())), float(a.max())

def vec_to_f(v): return {i: c for i, c in enumerate(v) if c}
def mulmod(f, g, n):
    d = n//2; out = [0]*d
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            k = (e1+e2) % n; s = 1
            if k >= d: k -= d; s = -1
            out[k] += s*c1*c2
    return out

def P_of(vec, n):
    """min log-spread over cyclotomic-unit multiples (h+ = 1 here, so these generate)."""
    best = spread(vec, n)[0]
    f = vec_to_f(vec)
    for c in range(3, n, 2):
        g = mulmod(f, {e: 1 for e in range(c)}, n)
        s, _ = spread(g, n)
        if s is not None and s < best: best = s
    return best

def analyse(n, q):
    d = n//2
    w = None
    for a in range(2, q):
        x = pow(a, (q-1)//n, q)
        if pow(x, n, q) == 1 and pow(x, n//2, q) != 1: w = x; break
    if w is None: return None
    B = [[0]*d for _ in range(d)]
    B[0][0] = q
    for i in range(1, d):
        B[i][i] = 1; B[i][0] = -pow(w, i, q)
    R = lll(B)
    best = None
    for v in R:
        N = pnorm(vec_to_f(v), n)
        if N == 0: continue
        m = abs(N); a2 = 0
        while m % 2 == 0: m //= 2; a2 += 1
        if m != q: continue
        s = P_of(v, n)
        if s is not None and (best is None or s < best[0]): best = (s, a2, abs(N))
    return best

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    from excess_measure_fit import R3_excess, primes_in
    print(f"n={n}: P(ideal over q) for window primes, hot vs non-hot   [h(Q(zeta_{n}))=1]")
    print(f"{'q':>6} {'hot?':>5} {'Exc':>7} {'v2':>3} {'|N|':>10} {'P = min log-spread':>20}")
    for q in primes_in(n, 10**9):
        e = R3_excess(n, q)
        r = analyse(n, q)
        if r is None: print(f"{q:>6} {'HOT' if e>0 else '-':>5} {e:>7}   no generator of norm 2^a q found"); continue
        s, a2, N = r
        print(f"{q:>6} {'HOT' if e>0 else '-':>5} {e:>7} {a2:>3} {N:>10} {s:>20.3f}", flush=True)
