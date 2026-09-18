"""Two places of one field: the tree metric is the Galois average of the circle metric (product formula).

Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 6.  [T] Omega(T) = sum_g log2|Vandermonde(T^g)| on every set tested;
[X] the archimedean strengthening of (TD), sum_j sum_g log2|e_j(T^g)| <= Omega(T), is false (the excess is the odd part of the norms);
(TD) itself: 0 violations (all pair-free T in Z/16, 1500 sampled in Z/32).  ~1 min.
"""
import numpy as np, itertools, random, math
def v2(k): return (k&-k).bit_length()-1
def test(n,Ts):
    G=[g for g in range(1,n,2)]
    z=np.exp(2j*np.pi*np.arange(n)/n)
    worst=None; bad=0; badTD=0; cnt=0
    for T in Ts:
        T=list(T); t=len(T)
        Om=sum(2**v2(a-b) for a,b in itertools.combinations(T,2))
        # check: Omega = sum_g log2 |Vandermonde(T^g)|
        lv=sum(math.log2(abs(z[(g*a)%n]-z[(g*b)%n])) for g in G for a,b in itertools.combinations(T,2))
        assert abs(lv-Om)<1e-6
        arch=0; two=0; ok=True
        for j in range(1,t):   # 0<j<t
            ln=0
            for g in G:
                c=np.poly(z[[(g*a)%n for a in T]])[j]
                if abs(c)<1e-9: ok=False;break
                ln+=math.log2(abs(c))
            if not ok:break
            N=round(2**ln); assert abs(2**ln-N)<1e-3*max(1,N) or ln>40
            arch+=ln; two+= v2(N) if ln<=40 else 0
        if not ok: continue
        cnt+=1
        if arch>Om+1e-6: bad+=1; worst=max(worst or (0,),(arch-Om,T))
        if two>Om: badTD+=1
    print(n,"sets",cnt,"archimedean form violated:",bad,"worst",worst,"| 2-adic (TD) violated:",badTD)
n=16
pf=[T for r in range(2,9) for T in itertools.combinations(range(n),r) if all((a+8)%n not in T for a in T)]
test(16,pf)
random.seed(1)
S=[]
for _ in range(1500):
    r=random.randint(3,10); T=[]
    while len(T)<r:
        a=random.randrange(32)
        if a not in T and (a+16)%32 not in T: T.append(a)
    S.append(sorted(T))
test(32,S)
