"""rho = q*log2(p) / log2 C(n,m): the Minkowski criticality parameter.

L = {d in Z^n : sigma(d) = 0 mod p} is a lattice of index p^q in Z^n; B = [-1,1]^n
is the difference box.  rho = 1 says covol(L) = vol(B) on the layer, i.e. Minkowski's
theorems are exactly at threshold -- the second theorem gives only prod lambda_i in
[1, n!], deciding nothing.  The prize's knife edge q*log2|F| = n is exactly this.
"""
from math import comb, log2
print("rho = q*log2(p) / log2 C(n,m)   (1 = Minkowski-critical)")
print(f"{'cell (n,m,q,p)':>22} {'log2 C':>8} {'q log2 p':>9} {'rho':>6} {'E[N]':>11}  phase")
for n,m,q,p in [(32,6,2,97),(32,6,2,257),(32,8,3,97),(64,32,8,97),
                (32,8,3,193),(32,6,2,929),(16,4,2,97),(64,8,8,7937)]:
    L, Q = log2(comb(n,m)), q*log2(p)
    rho = Q/L
    ph = "subcritical (excess)" if rho < 0.9 else ("CRITICAL" if rho <= 1.1 else "supercritical (empty)")
    print(f"{str((n,m,q,p)):>22} {L:>8.1f} {Q:>9.1f} {rho:>6.2f} {comb(n,m)/p**q:>11.4g}  {ph}")
n, q, lp = 2**20, 4096, 256
mid = n - 0.5*log2(3.141592653589793*n/2)
print(f"\nprize: q*log2|F| = {q*lp} = n = {n} exactly")
print(f"       middle layer log2 C(n,n/2) = {mid:.1f}   rho = {q*lp/mid:.6f}")
print(f"       (rho-1 = {q*lp/mid-1:.2e} is the Stirling term, NOT the paper's 1/256 gap)")
