import cmath, math, random
random.seed(1)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
# SCREEN RH: |tau(chi)|^2 = p exactly, for crystal characters (order 32) at several primes
print("SCREEN RH (Weil level): |tau(chi)|^2 / p for characters of order 32:")
for p in (32993,51137,56417,20129):
    if not isp(p): continue
    # find generator g of F_p^*
    fac=[]; t=p-1; d=2
    while d*d<=t:
        if t%d==0:
            fac.append(d)
            while t%d==0: t//=d
        d+=1
    if t>1: fac.append(t)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): break
    # chi of order 32: chi(g^j) = e^{2 pi i j /32}; dlog table
    dl={}; x=1
    for j in range(p-1): dl[x]=j; x=x*g%p
    tau=0j
    for a in range(1,p):
        tau+=cmath.exp(2j*cmath.pi*(dl[a]%32)/32)*cmath.exp(2j*cmath.pi*a/p)
    print(f"  p={p}:  |tau|^2/p = {abs(tau)**2/p:.12f}")
# CODE RH vacuity: Hamming weight enumerator of the kernel code is p-independent (MDS-forced)
print("\nCODE RH (Duursma level): kernel code [m, m-1, 2] is MDS; A_w = C(m,w)((p-1)^w + (-1)^w (p-1))/p")
m=4
from itertools import product
from math import comb
for p,om_ord in ((17,8),(97,8)):
    # any nonzero functional: use powers of an element of order 8
    for g in range(2,p):
        c=pow(g,(p-1)//om_ord,p)
        if c!=1 and pow(c,om_ord//2,p)!=1: om=c; break
    pw=[pow(om,j,p) for j in range(m)]
    A=[0]*(m+1)
    for v in product(range(p),repeat=m):
        if sum(v[j]*pw[j] for j in range(m))%p==0:
            A[sum(1 for x in v if x)]+=1
    pred=[comb(m,w)*((p-1)**w+(-1)**w*(p-1))//p for w in range(m+1)]
    print(f"  p={p}: measured A = {A}   MDS formula = {pred}   {'MATCH' if A==pred else 'MISMATCH'}")
print("  -> identical for all p: Hamming-resolution invariants are blind to the wall (P(T) = 1, RH vacuous)")
