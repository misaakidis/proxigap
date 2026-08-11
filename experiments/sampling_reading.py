import numpy as np
from math import gcd, log2

print("(1) MUTUAL COHERENCE of the cyclotomic sensing matrix M[t,j] = zeta^{t*j}")
print("    rows t = primitive u-th roots (t odd, u=2^k), cols j=0..u/2-1. Accident = sparse v in ker.")
print("    column inner product = Ramanujan-type sum S(d) = sum_{t odd} zeta^{t d}, d=j-j'.")
print("    coherence mu = max_{d!=0} |S(d)| / (u/2).  spark >= 1 + 1/mu (Donoho-Elad).")
for k in range(3,8):
    u=1<<k; half=u//2
    tvals=[t for t in range(u) if t%2==1]           # primitive u-th roots (u=2^k)
    z=np.exp(2j*np.pi/u)
    M=np.array([[z**(t*j) for j in range(half)] for t in tvals])   # (u/2) x (u/2)
    G=M.conj().T@M                                    # Gram of columns
    off=np.abs(G-np.diag(np.diag(G)))
    mu=off.max()/(half)
    spark_lb=1+1/mu if mu>0 else float('inf')
    # sparsity floor threshold exponent for weight m: accidents need m >= p^{4/u}
    print("  u=%3d: coherence mu = %.4f   spark_lb = 1+1/mu = %.2f   (u/2 = %d)"%(u,mu,spark_lb,half))
print()
print("  READING: coherence gives a WORST-CASE spark (min dependent columns over C).")
print("  Compare to what we need: the sparsity floor gives |Norm| <= m^{u/4}, a much finer,")
print("  norm-based (not coherence-based) bound. Is spark_lb competitive with the sparsity floor?")
print()
print("(2) The RAMANUJAN SUM S(d) exactly (u=2^k): S(d)=sum_{t odd, t<u} zeta_u^{t d}")
for k in (4,5):
    u=1<<k; z=np.exp(2j*np.pi/u)
    print("  u=%d:"%u, [round((sum(z**((2*i+1)*d) for i in range(u//2))).real,3) for d in range(u//2+1)])
print("  => S(d)=0 for d odd (destructive), S(d) large only for d with high 2-adic valuation.")
print("     the coherence is carried by the DEEP dyadic shells -- same radial structure as everything.")
