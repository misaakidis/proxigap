"""ROUND 315. Claim to check: our RELATION LATTICE, with (p, alpha) -> (N, m), IS the
NFS base-m polynomial-selection lattice.

NFS polynomial selection wants f of degree d with f(m) = 0 (mod N) and small coefficients.
That set is  { (c_0..c_d) in Z^(d+1) : sum c_i m^i = 0 (mod N) }  -- which is exactly
relation_lattice(N, m, d+1), the same matrix used for the prize (p, alpha) and for the
TU Darmstadt Ideal Lattice Challenge (det, alpha).

Test: build it, reduce it, and compare against the classical base-m polynomial.
"""
from fractions import Fraction
import math, random

def lll(B, delta=Fraction(99,100)):
    B = [r[:] for r in B]; n = len(B)
    def gso():
        mu = [[Fraction(0)]*n for _ in range(n)]; Bs = []
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                nj = sum(x*x for x in Bs[j])
                mu[i][j] = (sum(Fraction(B[i][t])*Bs[j][t] for t in range(n))/nj) if nj else Fraction(0)
                v = [v[t]-mu[i][j]*Bs[j][t] for t in range(n)]
            Bs.append(v)
        return mu, [sum(x*x for x in b) for b in Bs]
    mu, nrm = gso(); k = 1
    while k < n:
        for j in range(k-1, -1, -1):
            if abs(mu[k][j]) > Fraction(1,2):
                q = round(mu[k][j])
                B[k] = [B[k][t]-q*B[j][t] for t in range(n)]
                mu, nrm = gso()
        if nrm[k] >= (delta-mu[k][k-1]**2)*nrm[k-1]: k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]; mu, nrm = gso(); k = max(k-1, 1)
    return B

def relation_lattice(p, alpha, h):
    B = [[0]*h for _ in range(h)]
    B[0][0] = p
    for i in range(1, h):
        B[i][0] = (-pow(alpha, i, p)) % p
        B[i][i] = 1
    return B

def base_m(N, m, d):
    c, x = [], N
    for _ in range(d+1):
        c.append(x % m); x //= m
    assert x == 0, "m too small for degree d"
    return c

random.seed(7)
print("N = p*q, degree d, m = round(N^(1/(d+1))).  Coefficients of f with f(m) = 0 mod N.\n")
print(f"{'bits(N)':>8}{'d':>3}{'log2 m':>9}{'base-m max |c|':>17}{'LLL max |c|':>14}"
      f"{'LLL/base-m':>12}{'f(m)=0 mod N':>15}")
for bits, d in [(96,3),(96,5),(128,5),(160,5),(192,5),(192,7)]:
    while True:
        p = random.getrandbits(bits//2) | (1 << (bits//2 - 1)) | 1
        q = random.getrandbits(bits//2) | (1 << (bits//2 - 1)) | 1
        if pow(2,p-1,p)==1 and pow(2,q-1,q)==1: break
    N = p*q
    m = int(round(N ** (1.0/(d+1))))
    while m**(d+1) <= N: m += 1          # need d+1 digits base m
    cb = base_m(N, m, d)
    B  = relation_lattice(N, m, d+1)
    R  = lll(B)
    best = min((max(abs(x) for x in r), r) for r in R if any(r))
    ok = all(sum(c*pow(m,i,N) for i,c in enumerate(r)) % N == 0 for r in R)
    print(f"{N.bit_length():>8}{d:>3}{math.log2(m):>9.2f}{math.log2(max(abs(c) for c in cb)):>17.2f}"
          f"{math.log2(best[0]) if best[0] else 0:>14.2f}"
          f"{math.log2(best[0])-math.log2(max(abs(c) for c in cb)):>12.2f}{str(ok):>15}")
print("\n(columns in log2; 'LLL/base-m' is the log2 ratio -- negative = LLL wins)")
