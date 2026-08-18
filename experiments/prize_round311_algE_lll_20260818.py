"""ALGORITHM E -- certified enumeration in the relation lattice, at model scales.
p-ideal = { eps in Z^h : sum_{i<h} eps_i alpha^i = 0 mod p },  alpha of order n = 2h in F_p^*.
Design scaling of the prize: log2 p ~ n = 2h, so the certificate floor p^{2/h} ~ 2^4 = 16 at
EVERY level -- the same question at every scale: is lambda_1^2 > 16 (no ternary weight-16 vector)?
"""
from fractions import Fraction
import math, sys

def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, r = x-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a, d, x)
        if y in (1, x-1): continue
        for _ in range(r-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def find_p(n, target_bits):
    k = (1 << target_bits)//n
    while True:
        p = k*n + 1
        if is_prime(p): return p
        k += 1

def find_alpha(p, n):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if pow(a, n, p) == 1 and all(pow(a, n//q, p) != 1 for q in (2,)):
            return a
        g += 1

def lll(B, delta=Fraction(99,100)):
    B = [row[:] for row in B]; k = len(B)
    def gs(B):
        mu = [[Fraction(0)]*k for _ in range(k)]; Bs = []
        for i in range(k):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                nj = sum(x*x for x in Bs[j])
                if nj == 0: mu[i][j] = Fraction(0); continue
                mu[i][j] = sum(Fraction(B[i][t])*Bs[j][t] for t in range(len(v)))/nj
                v = [v[t] - mu[i][j]*Bs[j][t] for t in range(len(v))]
            Bs.append(v)
        return mu, [sum(x*x for x in b) for b in Bs]
    mu, nrm = gs(B); i = 1
    while i < k:
        for j in range(i-1, -1, -1):
            if abs(mu[i][j]) > Fraction(1,2):
                q = int(mu[i][j] + Fraction(1,2)) if mu[i][j] > 0 else -int(-mu[i][j] + Fraction(1,2))
                B[i] = [B[i][t] - q*B[j][t] for t in range(len(B[i]))]
                mu, nrm = gs(B)
        if nrm[i] >= (delta - mu[i][i-1]**2)*nrm[i-1]:
            i += 1
        else:
            B[i], B[i-1] = B[i-1], B[i]; mu, nrm = gs(B); i = max(i-1, 1)
    return B

def relation_lattice(p, alpha, h):
    B = [[0]*h for _ in range(h)]
    B[0][0] = p
    for i in range(1, h):
        B[i][0] = (-pow(alpha, i, p)) % p
        B[i][i] = 1
    return B

print(f"{'n':>5}{'h':>4}{'log2 p':>9}{'p^(2/h)':>10}{'min ||v||^2 (LLL)':>20}{'normalised':>12}{'ternary?':>10}")
for n in (16, 32, 64):
    h = n//2
    p = find_p(n, n)                      # log2 p ~ n  (the prize's design scaling)
    a = find_alpha(p, n)
    B = relation_lattice(p, a, h)
    R = lll(B)
    norms = sorted((sum(x*x for x in r), r) for r in R if any(r))
    m2, v = norms[0]
    floor = p**(2/h) if p**(2/h) < 1e300 else float('inf')
    tern = all(abs(x) <= 1 for x in v)
    print(f"{n:>5}{h:>4}{math.log2(p):>9.2f}{floor:>10.2f}{m2:>20}{m2/floor:>12.3f}{str(tern):>10}")
    sys.stdout.flush()
