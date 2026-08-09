"""Check the fold devissage inequality  Lambda_max(n,q) <= Lambda'_max(n/2,q/2) * Phi_max."""
from itertools import combinations
from collections import defaultdict
n, m, p, q = 32, 6, 97, 2
def prim_root(N,p):
    for x in range(2,p):
        if pow(x,N,p)==1 and all(pow(x,d,p)!=1 for d in range(1,N)): return x
z32 = prim_root(32,p)
z16 = z32*z32 % p                      # zeta^2, primitive 16th root
r1 = [pow(z32,j,p) for j in range(32)]
r2 = [x*x % p for x in r1]
w16 = [pow(z16,j,p) for j in range(16)]

# Lambda_max at (n=32, q=2)
cnt = defaultdict(int)
for S in combinations(range(32), m):
    a = sum(r1[j] for j in S) % p
    b = sum(r2[j] for j in S) % p
    cnt[(a,b)] += 1
Lmax = max(cnt.values())

# folded object: u in {0,1,2}^16 with sum u = m, reached as fold of a weight-m subset
# Lambda'_max over the single syndrome sigma'(u) = sum u_j * w16^j
foldcnt = defaultdict(int)          # sigma'(u) -> number of DISTINCT u
seen_u = set()
fibre = defaultdict(int)            # (u, odd syndrome) -> count of c
for S in combinations(range(32), m):
    u = [0]*16
    for j in S: u[j % 16] += 1
    tu = tuple(u)
    seen_u.add(tu)
    fibre[(tu, sum(r1[j] for j in S) % p)] += 1
for tu in seen_u:
    s = sum(tu[j]*w16[j] for j in range(16)) % p
    foldcnt[s] += 1
Lp = max(foldcnt.values())
Phi = max(fibre.values())
print(f"Lambda_max(32,q=2)      = {Lmax}")
print(f"Lambda'_max(16,q'=1)    = {Lp}   (over folded vectors u)")
print(f"Phi_max (fold fibre cut by the ODD syndrome) = {Phi}")
print(f"product = {Lp*Phi};  inequality {Lmax} <= {Lp*Phi}: {Lmax <= Lp*Phi}")
print(f"slack factor = {Lp*Phi/Lmax:.2f}")
# and the same WITHOUT the odd syndrome, to price what the odd cut buys
raw = defaultdict(int)
for S in combinations(range(32), m):
    u = [0]*16
    for j in S: u[j % 16] += 1
    raw[tuple(u)] += 1
print(f"max fold fibre with NO odd syndrome = {max(raw.values())}  "
      f"-> odd syndrome cuts it {max(raw.values())/Phi:.1f}x")
