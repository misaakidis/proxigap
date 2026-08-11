from itertools import product
from collections import defaultdict
import statistics, math
def isprime(m):
    if m<2: return False
    i=2
    while i*i<=m:
        if m%i==0: return False
        i+=1
    return True
u=16; half=8
vbw=defaultdict(list)
for v in product((-1,0,1),repeat=half):
    w=sum(1 for x in v if x)
    if w: vbw[w].append(v)
primes=[p for p in range(17,6000) if p%u==1 and isprime(p)]

print("BOCHNER FRAME: the accident count is a character integral")
print("  omega(p) = (1/p) sum_s prod_j (1 + 2cos(2pi s omega^j / p)).")
print("  Each factor 1+2cos is SIGN-INDEFINITE (< 0 when cos < -1/2), so the integrand is NOT a")
print("  positive measure -- Bochner does NOT directly bound omega. BUT omega^2 IS nonneg, and its")
print("  average over p is the ADDITIVE ENERGY of the accident indicators: this is the object that")
print("  concentrates, and Bochner guarantees its spectral density is nonnegative. Test concentration:")
print()
def omega_w(p,w):
    g=2
    while pow(g,(p-1)//2,p)==1: g+=1
    w0=pow(g,(p-1)//u,p)
    pw=[pow(w0,j,p) for j in range(half)]
    return sum(1 for v in vbw[w] if sum(x*pw[j] for j,x in enumerate(v))%p==0)

print(" w   mean   variance   Var/mean(Poisson=1)   max   tail: #{p: w>=10*mean}   annealed C_w/p(p~1000)")
for w in (3,4,5,6,7):
    arr=[omega_w(p,w) for p in primes]
    m=statistics.mean(arr); var=statistics.pvariance(arr); mx=max(arr)
    tail=sum(1 for x in arr if m>0 and x>=10*m)
    print(" %d  %6.3f  %8.3f  %10.3f          %5d  %10d          %.4f"%(
        w,m,var,var/m if m else 0,mx,tail,len(vbw[w])/1000.0))
print()
print("VERDICT read from Var/mean:")
print("  Var/mean ~ 1  => Poisson-like, light tail, second moment CONTROLS the count (reading B feasible).")
print("  Var/mean >> 1 => heavy tail, spikes survive averaging (reading B hard, worst-case (A) needed).")
print()
print("  Also: all spikes are at the SMALLEST primes (window [p^{4/u},w] widest there).")
for w in (5,6):
    arr=[(p,omega_w(p,w)) for p in primes]
    big=[p for p,x in arr if x>0]
    print("    w=%d: primes with any accident: max = %d  (sparsity floor threshold w^{u/4}=%d)"%(
        w,max(big) if big else 0, w**(u//4)))
