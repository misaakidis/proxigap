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
u=16; half=u//2   # Phi_16 = z^8+1, degree 8 = u/2 : NO structural half-vectors, V(zeta)=0 <=> V=0
vecs_by_w=defaultdict(list)
for v in product((-1,0,1),repeat=half):
    w=sum(1 for x in v if x); vecs_by_w[w].append(v)
Cw={w:len(vs) for w,vs in vecs_by_w.items()}
print("u=16 half=8. weight pops:",dict(sorted(Cw.items())))
primes=[p for p in range(17,8000) if p%u==1 and isprime(p)]
print("primes p=1 mod 16 in [17,8000):",len(primes))
def omega_w(p):
    g=2
    while pow(g,(p-1)//2,p)==1: g+=1
    w0=pow(g,(p-1)//u,p)
    assert pow(w0,u,p)==1 and pow(w0,u//2,p)!=1
    pw=[pow(w0,j,p) for j in range(half)]
    out=defaultdict(int)
    for w,vs in vecs_by_w.items():
        if w==0: continue
        for v in vs:
            if sum(x*pw[j] for j,x in enumerate(v))%p==0: out[w]+=1
    return out
data={w:[] for w in range(1,half+1)}
for p in primes:
    ob=omega_w(p)
    for w in range(1,half+1): data[w].append(ob.get(w,0))
print("\n w   C_w    mean     MAX  argmax_p   #p>0   #p(>annealed C_w*?/p)   grows_with_p?")
for w in range(1,half+1):
    arr=data[w]; mx=max(arr); amax=primes[arr.index(mx)]
    nz=sum(1 for x in arr if x>0)
    n=len(arr); lo=max(arr[:n//2]); hi=max(arr[n//2:])
    print(" %d %5d %8.3f %6d %8d %6d %20s   lo=%d hi=%d"%(
        w,Cw[w],statistics.mean(arr),mx,amax,nz,"",lo,hi))
print("\n(a) sparsity floor: accidents of weight m need m >= p^{4/u} = p^{1/4}. For p=%d that's %d."%(
    primes[-1],round(primes[-1]**0.25)))
print("(b) the ANNEALED heuristic: omega_w ~ C_w * 2^w-fraction / p ... let's compare directly:")
print("    weight  measured_mean   naive C_w/p (p~2000)   ratio")
for w in range(2,half+1):
    m=statistics.mean(data[w]); ann=Cw[w]/2000.0
    print("      %d       %8.4f       %10.4f        %6.3f"%(w,m,ann,m/ann if ann else 0))
print("\n(c) WORST-CASE over p (the prize needs this): max omega_w / (C_w/p) at the argmax prime")
for w in range(2,half+1):
    arr=data[w]
    best=0;bp=0
    for p,x in zip(primes,arr):
        r=x/(Cw[w]/p) if Cw[w] else 0
        if r>best: best=r;bp=p
    print("      w=%d: worst-case omega/annealed = %.2f at p=%d  (omega=%d)"%(w,best,bp,max(arr)))
