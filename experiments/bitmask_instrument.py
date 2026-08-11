from itertools import combinations
from fractions import Fraction
import random, time
from math import lgamma, log2
def lC(n,k): return (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1))/0.6931471805599453

# ---------- ring (for cross-checks) ----------
def ring(u):
    half=u//2
    def shift(v,e):
        e%=2*half; R=[0]*half
        if e<half:
            for i in range(half-e): R[i+e]+=v[i]
            for i in range(half-e,half): R[i+e-half]-=v[i]
        else:
            e2=e-half
            for i in range(half-e2): R[i+e2]-=v[i]
            for i in range(half-e2,half): R[i+e2-half]+=v[i]
        return R
    def vlam(c,cap=4000):
        if not any(c): return None
        n=0
        while n<cap:
            t=c[0]-sum(c[1:])
            if t%2: return n
            q=[0]*half; q[0]=t//2
            for i in range(1,half): q[i]=q[i-1]+c[i]
            c=q; n+=1
        return cap
    def sigma1(S):
        R=[0]*half
        for i in S:
            e=i%(2*half)
            if e<half: R[e]+=1
            else: R[e-half]-=1
        return R
    return shift,vlam,sigma1,half

# ---------- BITMASK ALGORITHM: superset-zeta transform mod 2 ----------
def vlam_sigma1_bitmask(S,u):
    """v_lambda(sigma_1(S)) via Theorem 35 + Boolean-lattice zeta transform. O(u log u) bit ops."""
    K=u.bit_length()-1
    f=bytearray(u)
    for q in S: f[q]^=1
    for j in range(K):                      # superset-sum zeta transform over F_2
        b=1<<j
        for m in range(u):
            if not (m & b): f[m]^=f[m|b]
    for m in range(u//2):
        if f[m]: return m
    return None                             # sigma_1 = 0  <=>  antipodally closed

print("(1) BITMASK ALGORITHM vs RING ARITHMETIC")
random.seed(4)
for u in (8,16,32,64):
    shift,vlam,sigma1,half=ring(u)
    ok=True; n=0
    for a in range(1,8):
        pool=list(combinations(range(u),a))
        for S in (pool if len(pool)<=300 else random.sample(pool,300)):
            ok &= (vlam(sigma1(S))==vlam_sigma1_bitmask(S,u)); n+=1
    print("   u=%3d : %5d subsets, bitmask == ring: %s"%(u,n,ok))

print("\n(2) THE INSTRUMENT CEILING MOVES: v_lambda at the FLAGSHIP rung n = 2^20")
import numpy as np
def vlam_np(S,u):
    K=u.bit_length()-1
    f=np.zeros(u,dtype=np.uint8)
    f[list(S)]^=1
    f=f.reshape([2]*K)
    for j in range(K): f[(slice(None),)*j+(0,)] ^= f[(slice(None),)*j+(1,)]
    f=f.reshape(u)
    nz=np.nonzero(f[:u//2])[0]
    return int(nz[0]) if len(nz) else None
for u in (2**16,2**20):
    random.seed(9)
    S=sorted(random.sample(range(u),126))
    t0=time.time(); v=vlam_np(S,u); dt=time.time()-t0
    Sl=sorted(set(S[:63])|set((x+u//2)%u for x in S[:63]))   # a genuine antipodal lift
    t1=time.time(); vl=vlam_np(Sl,u); dt1=time.time()-t1
    print("   u=2^%2d : random 126-subset -> v_lambda = %-6s [%.2fs] ;  antipodal lift -> %s (None = sigma_1 = 0) [%.2fs]"%(
        u.bit_length()-1,v,dt,vl,dt1))
print("   (ring arithmetic at u=2^20 would need length-2^19 integer vectors per subset: infeasible)")

print("\n(3) ARCHIMEDEAN/NON-ARCHIMEDEAN BRIDGE:  v_lambda(x) = v_2(Norm(x))")
u=16; half=8
def normint(c):
    M=[]; cur=list(c)
    def red(v):
        v=list(v)
        for i in range(len(v)-1,half-1,-1):
            if v[i]: q=v[i]; v[i]=0; v[i-half]-=q
        return v[:half]
    for _ in range(half):
        M.append(cur[:]); cur=red([0]+cur)
    A=[[Fraction(M[i][j]) for j in range(half)] for i in range(half)]
    d=Fraction(1)
    for i in range(half):
        p=next((r for r in range(i,half) if A[r][i]!=0),None)
        if p is None: return 0
        if p!=i: A[i],A[p]=A[p],A[i]; d=-d
        d*=A[i][i]
        for r in range(i+1,half):
            fct=A[r][i]/A[i][i]
            for c2 in range(i,half): A[r][c2]-=fct*A[i][c2]
    return int(d)
shift,vlam,sigma1,_=ring(16)
ok=True; n=0
random.seed(2)
for a in range(1,7):
    for S in random.sample(list(combinations(range(16),a)),min(120,len(list(combinations(range(16),a))))):
        x=sigma1(S); N=normint(x)
        if N==0: continue
        v2=0; NN=abs(N)
        while NN%2==0: NN//=2; v2+=1
        ok &= (v2==vlam(x)); n+=1
print("   u=16 : %d subsets, v_lambda(sigma_1) == v_2(Norm(sigma_1)): %s"%(n,ok))
print("   => with |Norm| <= m^{u/4} (sparsity floor, Parseval+AM-GM):  v_lambda <= (u/4) log2(m)")
print("      m = antipodal defect weight.  At u=256, m=2: bound 64 ; m=4: 128 ; Cor 35.1 gives 127.")
print("      SAME inequality, two readings: which primes host accidents, and how deep the filtration goes.")

print("\n(4) SHANNON ENTROPY OF THE STRATA at the prize rung u=256, a=126, b=127")
pin=lC(256,127)-8; lifts=lC(128,63); full=lC(256,126)
print("   log2 C(256,126)  [all supports]      = %8.2f"%full)
print("   log2 C(256,127)/256  [pin family]    = %8.2f   (checksum costs exactly log2 u = 8 bits)"%pin)
print("   log2 C(128,63)  [antipodal lifts]    = %8.2f"%lifts)
print("   entropy gap pin - lifts              = %8.2f bits"%(pin-lifts))
print("   => the pin is the HIGH-entropy stratum, the lifts the LOW one; boundary dominance is an")
print("      entropy statement, and the Z/u checksum is a perfect hash (loses exactly log2 u, no more).")
