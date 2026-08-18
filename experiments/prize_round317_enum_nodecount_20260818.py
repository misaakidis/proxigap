"""ROUND 317. The open fence of 312-D: is Algorithm E's certified enumeration tree really
"nearly empty" at radius^2 = 16?  That was a Gaussian-heuristic estimate. Measure it.

Relation lattice p-ideal = (p, zeta - alpha) at the prize's design scaling log2 p = n = 2h,
so the proved floor p^(2/h) = 16 at EVERY level. Two quantities per level:
  (a) lambda_1^2   -- exact, by full Fincke-Pohst enumeration (the certificate itself)
  (b) NODES(R^2=16) -- the size of the UNPRUNED enumeration tree at the floor radius.
      This is the actual cost of a *certified* emptiness proof, and it is what must be
      extrapolated to h = 128.
"""
import numpy as np, math, sys, time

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

def find_p_below(n, bits):
    k = ((1 << bits) - 2)//n
    while True:
        p = k*n + 1
        if is_prime(p): return p
        k -= 1

def find_alpha(p, n):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if pow(a, n//2, p) != 1: return a
        g += 1

def relation_lattice(p, alpha, h):
    B = [[0]*h for _ in range(h)]
    B[0][0] = p
    for i in range(1, h):
        B[i][0] = (-pow(alpha, i, p)) % p
        B[i][i] = 1
    return B

# ---------- LLL: de Weger integral LLL (exact, all-integer) ----------
def lll(B, num=99, den=100):
    """Cohen Alg. 2.6.7 -- integral LLL. Exact; no floating point anywhere."""
    B = [r[:] for r in B]; n = len(B)
    dot = lambda u, v: sum(a*b for a, b in zip(u, v))
    d = [1]*(n+1); lam = [[0]*n for _ in range(n)]
    # incremental exact Gram-Schmidt (integral)
    for i in range(n):
        for j in range(i+1):
            u = dot(B[i], B[j])
            for k in range(j):
                u = (d[k+1]*u - lam[i][k]*lam[j][k])//d[k]
            if j < i: lam[i][j] = u
            else:     d[i+1] = u
    def red(k, l):
        if 2*abs(lam[k][l]) <= d[l+1]: return
        q = (2*lam[k][l] + d[l+1])//(2*d[l+1])
        B[k] = [B[k][t] - q*B[l][t] for t in range(n)]
        lam[k][l] -= q*d[l+1]
        for i in range(l): lam[k][i] -= q*lam[l][i]
    def swap(k):
        B[k], B[k-1] = B[k-1], B[k]
        for j in range(k-1): lam[k][j], lam[k-1][j] = lam[k-1][j], lam[k][j]
        l = lam[k][k-1]; bb = (d[k-1]*d[k+1] + l*l)//d[k]
        for i in range(k+1, n):
            t = lam[i][k]
            lam[i][k] = (d[k+1]*lam[i][k-1] - l*t)//d[k]
            lam[i][k-1] = (bb*t + l*lam[i][k])//d[k+1]
        d[k] = bb
    k = 1
    while k < n:
        red(k, k-1)
        if den*(d[k-1]*d[k+1] + lam[k][k-1]**2) < num*d[k]*d[k]:
            swap(k); k = max(k-1, 1)
        else:
            for l in range(k-2, -1, -1): red(k, l)
            k += 1
    return B

def gso(Bf):
    """float64 Gram-Schmidt -- used ONLY on the LLL-reduced basis, whose entries are tiny."""
    k = Bf.shape[0]
    mu = np.zeros((k, k)); Bs = np.zeros_like(Bf); nrm = np.zeros(k)
    for i in range(k):
        v = Bf[i].copy()
        for j in range(i):
            if nrm[j] > 0:
                mu[i, j] = Bf[i] @ Bs[j] / nrm[j]
                v -= mu[i, j]*Bs[j]
        Bs[i] = v; nrm[i] = v @ v
    return mu, nrm

# ---------- Fincke-Pohst: full (unpruned) enumeration, counting nodes ----------
def enumerate_ball(B, R2, count_only=False):
    """all nonzero v in L(B) with ||v||^2 <= R2. Returns (best_norm2, node_count, found)."""
    k = len(B)
    Bf = np.array(B, dtype=float)
    mu, nrm = gso(Bf)
    nodes = 0; best = None; found = []
    x = [0]*k
    def rec(i, partial):
        nonlocal nodes, best
        if i < 0:
            if any(x):
                v = [sum(x[t]*B[t][c] for t in range(k)) for c in range(k)]
                n2 = sum(c*c for c in v)
                if n2 <= R2:
                    found.append((n2, v))
                    if best is None or n2 < best: best = n2
            return
        c = -sum(mu[t][i]*x[t] for t in range(i+1, k))
        rem = R2 - partial
        if rem < 0 or nrm[i] <= 0: return
        w = math.sqrt(rem/nrm[i])
        lo, hi = math.ceil(c - w - 1e-9), math.floor(c + w + 1e-9)
        for xi in range(lo, hi+1):
            nodes += 1
            x[i] = xi
            rec(i-1, partial + (xi - c)**2 * nrm[i])
        x[i] = 0
    rec(k-1, 0.0)
    return best, nodes, found

if __name__ == "__main__":
    print(f"{'n':>5}{'h':>4}{'log2 p':>9}{'floor':>8}{'LLL min|v|^2':>14}"
          f"{'lambda_1^2 (exact)':>20}{'/floor':>9}{'NODES(R^2=16)':>15}{'sec':>8}")
    for n in (16, 32, 64):
        h = n//2
        p = 65537 if n == 16 else (4294967681 if n == 32 else find_p_below(n, n))
        a = find_alpha(p, n)
        t0 = time.time()
        R = lll(relation_lattice(p, a, h))
        lllmin = min(sum(c*c for c in r) for r in R if any(r))
        # exact lambda_1 by widening the radius until something is found
        R2 = 16; lam = None
        while lam is None and R2 <= 4*lllmin:
            lam, _, _ = enumerate_ball(R, R2)
            if lam is None: R2 = int(R2*1.5)+1
        nodes16 = enumerate_ball(R, 16)[1]
        floor = p**(2.0/h)
        print(f"{n:>5}{h:>4}{math.log2(p):>9.3f}{floor:>8.2f}{lllmin:>14}"
              f"{(lam if lam else -1):>20}{(lam/floor if lam else 0):>9.3f}{nodes16:>15}{time.time()-t0:>8.1f}")
        sys.stdout.flush()
