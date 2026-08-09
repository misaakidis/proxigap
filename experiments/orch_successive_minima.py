"""Successive-minima profile of the band congruence lattice against the cube.

L = { d in Z^n : sum_j d_j zeta^{kj} = 0 mod p, k = 1..q },  index p^q in Z^n.
B = [-1,1]^n.  L is integral and B is the l^infty ball, so the successive minima
are INTEGERS and the whole profile is carried by

    R(r) := dim_Q span( L ∩ [-r,r]^n ),      lambda_i = min{ r : R(r) >= i }.

A FLAT profile means R jumps 0 -> n at a single r.

rho := q*log2(p)/n.  rho = 1 is covol(L) = vol(B): the GAUSSIAN HEURISTIC predicts
Theta(1) nonzero lattice points in the cube.  This is the prize's knife edge
q*log2|F| = n.  It is NOT a Minkowski threshold -- Minkowski's second theorem gives
prod lambda_i in [p^q/n!, p^q] whose lower end is vacuous (log2 n! >> n), and the
first theorem would need p^q < 1.  The Gaussian reading is the honest one.

Enumeration is meet-in-the-middle over coordinate halves, exhaustive at r = 1.
Solutions are STREAMED into an incremental exact rank, so nothing large is stored.
"""
from itertools import product
from fractions import Fraction
from math import log2, gcd
from collections import defaultdict

def isprime(k):
    if k < 2: return False
    if k % 2 == 0: return k == 2
    d = 3
    while d*d <= k:
        if k % d == 0: return False
        d += 2
    return True

def prim_root(N, p):
    for x in range(2, p):
        if pow(x, N, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, N)):
            return x

def order(a, p):
    o, x = 1, a % p
    while x != 1: x = x*a % p; o += 1
    return o

class Rank:
    def __init__(self, n): self.n, self.rows = n, {}
    def add(self, v):
        r = [Fraction(x) for x in v]
        for c in range(self.n):
            if r[c] == 0: continue
            if c in self.rows:
                pr, f = self.rows[c], r[c]
                for j in range(c, self.n): r[j] -= f*pr[j]
            else:
                f = r[c]
                for j in range(c, self.n): r[j] /= f
                self.rows[c] = r
                return
        return
    def rank(self): return len(self.rows)

def sweep_cell(n, p, q, r):
    """Stream L ∩ [-r,r]^n; return (exact count of nonzero solutions, rank of span)."""
    w = prim_root(n, p)
    pw = [[pow(w, (k*j) % n, p) for j in range(n)] for k in range(1, q+1)]
    h = n // 2
    A = list(range(-r, r+1))
    tail = defaultdict(list)
    for v in product(A, repeat=n-h):
        key = tuple(sum(v[i]*pw[k][h+i] for i in range(n-h)) % p for k in range(q))
        tail[key].append(v)
    R, cnt = Rank(n), 0
    for u in product(A, repeat=h):
        key = tuple((-sum(u[i]*pw[k][i] for i in range(h))) % p for k in range(q))
        bucket = tail.get(key)
        if not bucket: continue
        cnt += len(bucket)
        if R.rank() < n:
            for v in bucket:
                d = u + v
                if any(d):
                    R.add(d)
                    if R.rank() == n: break
    return cnt - 1, R.rank()          # subtract the zero vector

n = 16
print(f"n = {n}   lambda_i are integers   rho = q*log2(p)/n   (rho = 1: Gaussian count 1)")
print(f"{'p':>5} {'q':>2} {'rho':>5} {'#tern!=0':>9} {'Gauss':>10} {'excess':>7} "
      f"{'R(1)':>5} {'ord_p(2)':>8} {'min|zeta|':>9}  verdict")
rows = []
for q in (1, 2, 3, 4):
    for p in range(17, 1400):
        if not isprime(p) or (p-1) % n: continue
        rho = q*log2(p)/n
        if not (0.45 <= rho <= 1.75): continue
        cnt, rk = sweep_cell(n, p, q, 1)
        g = 3**n / p**q
        w = prim_root(n, p)
        prims = [pow(w, k, p) for k in range(1, n) if gcd(k, n) == 1]
        mz = min(min(z, p-z) for z in prims)
        v = "FLAT at 1" if rk == n else f"NOT FLAT (R(1)={rk})"
        print(f"{p:>5} {q:>2} {rho:>5.2f} {cnt:>9} {g:>10.1f} {cnt/g:>7.2f} "
              f"{rk:>5} {order(2,p):>8} {mz:>9}  {v}", flush=True)
        rows.append((p, q, rho, cnt, g, rk, order(2,p), mz))
print()
bad = [r for r in rows if r[5] < n]
print(f"cells with a NON-flat profile: {len(bad)}/{len(rows)}")
for r in bad:
    print(f"   p={r[0]} q={r[1]} rho={r[2]:.2f} R(1)={r[5]} ord_p(2)={r[6]} min|zeta|={r[7]}")
print(f"cells with ord_p(2) = {n} (i.e. zeta may be taken = 2): "
      f"{sorted({r[0] for r in rows if r[6] == n})}")
