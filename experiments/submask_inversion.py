from itertools import combinations
from math import comb
import random

def ring(u):
    half=u//2
    def mul(A,B):
        C=[0]*(2*half-1)
        for i,ai in enumerate(A):
            if ai:
                for j,bj in enumerate(B):
                    if bj: C[i+j]+=ai*bj
        R=[0]*half
        for i,c in enumerate(C): R[i if i<half else i-half]+= c if i<half else -c
        return R
    def mono(e):
        e%=2*half; R=[0]*half
        if e<half: R[e]=1
        else: R[e-half]=-1
        return R
    def divlam(c):
        t=c[0]-sum(c[1:])
        if t%2: return None
        q=[0]*half; q[0]=t//2
        for i in range(1,half): q[i]=q[i-1]+c[i]
        return q
    def vlam(c,cap=400):
        if all(x==0 for x in c): return None      # infinity
        n=0
        while n<cap:
            d=divlam(c)
            if d is None: return n
            c=d; n+=1
        return cap
    def sig(S):
        out=[[0]*half for _ in range(len(S)+1)]; out[0][0]=1
        for i in S:
            z=mono(i)
            for j in range(len(S),0,-1): out[j]=[x+y for x,y in zip(out[j],mul(out[j-1],z))]
        return out
    return mul,mono,vlam,sig,half

# ---- N_m(S) = #{q in S : m submask of q} mod 2 ;  E_{j,m} = #{j-subsets S' : m submask of sum(S')} mod 2
def N(S,m):  return sum(1 for q in S if (m & q)==m)%2
def E(S,j,m):return sum(1 for Sp in combinations(S,j) if (m & sum(Sp))==m)%2

print("THEOREM 34  (submask inversion):  N_m(S)=0 for all m < u/2  <=>  S antipodally closed")
for u in (8,16,32):
    half=u//2; ok=True; nclosed=0; nflag=0
    pool=[]
    for a in range(0,7):
        pool += list(combinations(range(u),a))
    if u==32: pool=[s for s in pool if len(s)<=5]
    for S in pool:
        flag = all(N(S,m)==0 for m in range(half))
        closed = all(((q+half)%u) in S for q in S)
        ok &= (flag==closed)
        nflag+=flag; nclosed+=closed
    print("  u=%2d : %6d subsets tested, equivalence holds: %-5s  (%d closed, %d flagged)"%(u,len(pool),ok,nclosed,nflag))

print("\nTHEOREM 35  (exact valuation):  v_lambda(sigma_1(S)) = min{ m : N_m(S) odd }  (infinity if none)")
for u in (8,16,32):
    mul,mono,vlam,sig,half=ring(u); ok=True; n=0
    pool=[]
    for a in range(0,6): pool+=list(combinations(range(u),a))
    if u==32: pool=[s for s in pool if len(s)<=4]
    for S in pool:
        v=vlam(sig(S)[1]) if S else None
        m0=next((m for m in range(half) if N(S,m)), None)
        pred = m0
        if not S: pred=None
        ok &= (v==pred); n+=1
    print("  u=%2d : %6d subsets, formula exact: %s"%(u,n,ok))

print("\nGENERAL j:  v_lambda(sigma_j(S)) = min{ m : E_{j,m}(S) odd }")
u=16; mul,mono,vlam,sig,half=ring(u); ok=True; cnt=0
random.seed(3)
for a in range(1,8):
    pool=list(combinations(range(u),a))
    for S in (pool if len(pool)<=400 else random.sample(pool,400)):
        Sg=sig(S)
        for j in range(1,a+1):
            v=vlam(Sg[j]); m0=next((m for m in range(half) if E(S,j,m)), None)
            ok &= (v==m0); cnt+=1
print("  u=16 : %d (S,j) pairs, formula exact: %s"%(cnt,ok))

print("\nARE THE POWER-OF-2 DIGIT FUNCTIONALS ALONE ENOUGH?  (m = 1,2,4,... only)")
for u in (16,32):
    half=u//2; bad=[]
    pool=[]
    for a in range(2,7): pool+=list(combinations(range(u),a))
    if u==32: pool=[s for s in pool if len(s)<=4]
    for S in pool:
        digs = all(N(S,1<<j)==0 for j in range(half.bit_length()))
        closed = all(((q+half)%u) in S for q in S)
        if digs and not closed: bad.append(S)
    print("  u=%2d : subsets with all DIGIT functionals zero but NOT closed: %d   e.g. %s"%(u,len(bad),bad[:2]))

print("\nVALUATION CRITERION for the antipodal-free core (d = a, no pairs):")
print("  W_{3,1} = s3*s2 - s4*s1 ;  if v(s3)+v(s2) != v(s4)+v(s1) then W != 0 outright.")
u=16; mul,mono,vlam,sig,half=ring(u); a=6
subs=[S for S in combinations(range(u),a) if not any(((q+half)%u) in S for q in S)]
sep=0; tie=0; tie_nonzero=0
for S in subs:
    Sg=sig(S); v=[vlam(Sg[j]) for j in range(0,a+1)]
    L=v[3]+v[2]; R=v[4]+v[1]
    if L!=R: sep+=1
    else:
        tie+=1
        W=[x-y for x,y in zip(mul(Sg[3],Sg[2]),mul(Sg[4],Sg[1]))]
        if not all(c==0 for c in W): tie_nonzero+=1
print("  %d antipodal-free (d=6) subsets: %d killed by valuation separation, %d ties (%d of those still W!=0)"%(
    len(subs),sep,tie,tie_nonzero))
