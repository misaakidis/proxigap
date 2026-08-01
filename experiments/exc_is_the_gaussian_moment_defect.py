#!/usr/bin/env python3
"""Conj:SA is a GAUSSIAN MOMENT-MATCHING statement, and the sliver's sqrt(pi) is Rayleigh.

DEEP.BIRTHDAY.PREFACTOR names local-CLT/saddle-point as an untried prefactor-sensitive
tool and dispatches the falsifier "sub-leading corrections to exact fibre counts at small n
vs theta/local-CLT predictions".  It turns out the corpus ALREADY has the exact
character-orthogonality identity (exc_is_a_sixth_moment.md):

    S(u,v) := sum_{x in mu_n} e_p(u x + v x^2),   R_3(n,p) = (1/p^2) sum_{u,v} |S(u,v)|^6
    Exc(p) = R_3(n,p) - D_3,      D_3 = 6n^3 - 9n^2 + 4n

so the transform is banked, not missing.  WHAT IS MISSING IS THE READING OF IT.

THE OBSERVATION, one line.  Parseval gives (1/p^2) sum_{u,v} |S|^2 = n exactly.  For a
COMPLEX GAUSSIAN Z with E|Z|^2 = n, the moments are E|Z|^{2k} = k! * n^k.  So

        k=1:  1! n   = n         k=2:  2! n^2 = 2n^2       k=3:  3! n^3 = 6n^3

AND D_3'S LEADING TERM IS EXACTLY 6n^3 = 3! n^3.  So D_3 IS THE GAUSSIAN SIXTH MOMENT
(plus exact lower-order corrections), and therefore

        Exc(p) = R_3 - D_3   IS PRECISELY THE LOCAL-CLT RESIDUAL,

and Conj:SA -- Exc <= C n^3 -- says exactly: S(u,v) IS GAUSSIAN AT THE SIXTH MOMENT TO
WITHIN A CONSTANT FACTOR OF THE MAIN TERM.  That is a prefactor statement about a
Gaussian defect, not an exponent statement, which is what DEEP predicted the real question
would be.

TWO THINGS THIS SCRIPT MEASURES, exactly, no sampling.
  (1) THE MOMENT LADDER.  M_k := (1/p^2) sum_{u,v} |S(u,v)|^{2k} against the Gaussian
      k! n^k, for k = 1..4.  k=1 must be EXACT (Parseval).  k=3 gives Exc directly.
  (2) THE RAYLEIGH FIRST MOMENT.  mean |S| / sqrt(n) must be sqrt(pi)/2 = 0.8862 if S is
      Gaussian.  DEEP's separate finding is that the 4.83-bit sliver is "a sqrt(pi), not an
      exponent" -- the gap between the induction's best constant 4 and the true Gaussian
      pi.  If mean|S|/sqrt(n) lands on sqrt(pi)/2, THE SAME sqrt(pi) IS SHOWING UP ON THE
      EXPONENTIAL-SUM SIDE, which is the independent corroboration DEEP asks for.

BIT-GAIN ON harith: ZERO.  This reframes Conj:SA and corroborates a reading; it bounds
nothing.
"""
import numpy as np
from math import sqrt, pi, factorial

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f

def legal(n, k=3):
    out, p = [], n*n
    while len(out) < k and p <= 4*n*n:
        if p > 2 and p % n == 1 and all(p % d for d in range(2, int(p**0.5)+1)): out.append(p)
        p += 1
    return out

def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            return np.array([pow(z, j, p) for j in range(n)], dtype=np.int64)
    raise RuntimeError

def S_all(n, p, xs):
    """|S(u,v)| for every (u,v) in F_p^2, exactly. Chunked over v."""
    x2 = (xs*xs) % p
    u = np.arange(p, dtype=np.int64)
    out = np.empty((p, p), dtype=np.float64)
    for v in range(p):
        ph = np.exp(2j*np.pi*((u[:, None]*xs[None, :] + v*x2[None, :]) % p)/p)
        out[:, v] = np.abs(ph.sum(axis=1))
    return out

print("="*80)
print("Exc IS THE LOCAL-CLT RESIDUAL:  D_3's leading term 6n^3 = 3! n^3 = Gaussian 6th moment")
print("="*80)
print(f"\n{'n':>4} {'p':>6} {'k':>2} {'M_k measured':>16} {'Gaussian k! n^k':>16} {'ratio':>8} {'defect M_k - k!n^k':>19}")
for n in (8, 16, 32):
    for p in legal(n, 1):
        A = S_all(n, p, mun(n, p))
        A2 = A**2
        for k in (1, 2, 3, 4):
            Mk = (A2**k).sum()/p**2
            G = factorial(k)*n**k
            print(f"{n:>4} {p:>6} {k:>2} {Mk:>16.4f} {G:>16.4f} {Mk/G:>8.5f} {Mk-G:>19.4f}")
        D3 = 6*n**3 - 9*n**2 + 4*n
        R3 = (A2**3).sum()/p**2
        print(f"{'':>4} {'':>6} -> D_3 = 6n^3-9n^2+4n = {D3:>12.0f}   R_3 = {R3:>14.4f}"
              f"   Exc = R_3 - D_3 = {R3-D3:>12.4f}   Exc/n^3 = {(R3-D3)/n**3:>9.5f}")
        print(f"{'':>4} {'':>6} -> Gaussian 6th = 6n^3 = {6*n**3:>12.0f};"
              f"  D_3 - 6n^3 = {D3-6*n**3:>10.0f} (exact lower order, = -(9n^2-4n))")

print(f"\nRAYLEIGH FIRST MOMENT:  mean|S|/sqrt(n) should be sqrt(pi)/2 = {sqrt(pi)/2:.6f}")
print(f"{'n':>4} {'p':>6} {'mean|S|':>10} {'sqrt(n)':>9} {'ratio':>10} {'vs sqrt(pi)/2':>15}")
for n in (8, 16, 32, 64):
    ps = legal(n, 1)
    if not ps: continue
    p = ps[0]
    if p*p > 30_000_000: 
        print(f"{n:>4} {p:>6}  (skipped: p^2 = {p*p} too large)")
        continue
    A = S_all(n, p, mun(n, p))
    r = A.mean()/sqrt(n)
    print(f"{n:>4} {p:>6} {A.mean():>10.5f} {sqrt(n):>9.5f} {r:>10.6f} {r/(sqrt(pi)/2):>15.6f}")
print("\nIf the last column is 1.000, the same sqrt(pi) DEEP identifies in the 4.83-bit")
print("sliver is present on the exponential-sum side, independently.")
