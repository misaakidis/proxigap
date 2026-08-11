from itertools import combinations
from math import comb
import random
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
    def mul(A,B):
        C=[0]*(2*half-1)
        for i,ai in enumerate(A):
            if ai:
                for j,bj in enumerate(B):
                    if bj: C[i+j]+=ai*bj
        R=[0]*half
        for i,c in enumerate(C): R[i if i<half else i-half]+= c if i<half else -c
        return R
    def vlam(c,cap=2000):
        if not any(c): return None
        n=0
        while n<cap:
            t=c[0]-sum(c[1:])
            if t%2: return n
            q=[0]*half; q[0]=t//2
            for i in range(1,half): q[i]=q[i-1]+c[i]
            c=q; n+=1
        return cap
    def sig(S):
        a=len(S); out=[[0]*half for _ in range(a+1)]; out[0][0]=1
        for i in S:
            for j in range(a,0,-1): out[j]=[x+y for x,y in zip(out[j],shift(out[j-1],i))]
        return out
    return shift,mul,vlam,sig,half

print("REDUCTION (analytic). Cell (k+2,k): W = sigma_{k+2}sigma_{k+1} - sigma_{k+3}sigma_k.")
print("  At a = u/2-2 = 1...10 (binary), submasks = evens, so v_lambda(sigma_j)=0 iff j even.")
print("  Indices k,k+1,k+2,k+3 are 4 consecutive ints: two even (v=0), two odd (v>=1).")
print("  Ultrametric separation v(s_{k+2})+v(s_{k+1}) != v(s_{k+3})+v(s_k) reduces to:")
print("     k even: v(sigma_{k+1}) != v(sigma_{k+3})   [two odd-index sigmas at distance 2]")
print("     k odd : v(sigma_{k})   != v(sigma_{k+2})   [same]")
print("  => the WHOLE interior family closes if  v(sigma_j) != v(sigma_{j+2})  for odd j, on non-lifts.\n")

for (u,a) in [(32,14)]:
    shift,mul,vlam,sig,half=ring(u)
    lifts_seen=0
    random.seed(0)
    # sample non-lift subsets of size a
    N=1500
    oddj=[j for j in range(1,a+1,2)]
    sepfail=0; monofail=0; tested=0
    valdist={j:set() for j in oddj}
    for _ in range(N):
        S=sorted(random.sample(range(u),a))
        if all(((x+half)%u) in S for x in S):  # lift
            lifts_seen+=1; continue
        Sg=sig(S)
        INF=10**9
        v={j:(vlam(Sg[j]) if vlam(Sg[j]) is not None else INF) for j in range(0,a+1)}
        tested+=1
        for j in oddj: valdist[j].add(v[j])
        # check separation for every interior cell k=2..a-5
        for k in range(2,a-4):
            L=v[k+2]+v[k+1]; R=v[k+3]+v[k]
            if L==R:
                # genuine tie: check if W actually vanishes
                W=[x-y for x,y in zip(mul(Sg[k+2],Sg[k+1]),mul(Sg[k+3],Sg[k]))]
                if not any(W): sepfail+=1
        # check the reduced odd-monotonicity v(sigma_{j+2}) > v(sigma_j)
        for idx in range(len(oddj)-1):
            j=oddj[idx]
            if not (v[j+2] > v[j]): monofail+=1
    print("u=%d a=%d: %d non-lift subsets tested (%d lifts skipped)"%(u,a,tested,lifts_seen))
    print("  interior cells k=2..%d : W==0 on a non-lift (separation fails): %d"%(a-5,sepfail))
    print("  odd-index monotonicity v(sigma_{j+2}) > v(sigma_j) FAILURES: %d"%monofail)
    print("  odd-index valuation ranges seen:")
    for j in oddj: print("     v(sigma_%d) in %s"%(j,sorted(valdist[j])))
from itertools import combinations
import random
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
    def mul(A,B):
        C=[0]*(2*half-1)
        for i,ai in enumerate(A):
            if ai:
                for j,bj in enumerate(B):
                    if bj: C[i+j]+=ai*bj
        R=[0]*half
        for i,c in enumerate(C): R[i if i<half else i-half]+= c if i<half else -c
        return R
    def vlam(c,cap=3000):
        if not any(c): return None
        n=0
        while n<cap:
            t=c[0]-sum(c[1:])
            if t%2: return n
            q=[0]*half; q[0]=t//2
            for i in range(1,half): q[i]=q[i-1]+c[i]
            c=q; n+=1
        return cap
    def sig(S):
        a=len(S); out=[[0]*half for _ in range(a+1)]; out[0][0]=1
        for i in S:
            for j in range(a,0,-1): out[j]=[x+y for x,y in zip(out[j],shift(out[j-1],i))]
        return out
    return shift,mul,vlam,sig,half

def v2(x): return (x & -x).bit_length()-1

print("(A) DYADIC LAW:  min over non-lifts of v_lambda(sigma_j) = 2^{v2(j+1)} - 1  for odd j?")
for (u,a) in [(16,6),(32,14)]:
    shift,mul,vlam,sig,half=ring(u); random.seed(1)
    mins={}
    for _ in range(1500 if u==32 else 500):
        S=sorted(random.sample(range(u),a))
        if all(((x+half)%u) in S for x in S): continue
        Sg=sig(S)
        for j in range(1,a+1,2):
            vv=vlam(Sg[j])
            if vv is not None:
                mins[j]=min(mins.get(j,10**9),vv)
    print("  u=%d a=%d:"%(u,a))
    for j in sorted(mins):
        pred=2**v2(j+1)-1
        print("     j=%2d: min v = %3d   pred 2^{v2(j+1)}-1 = %3d   %s"%(j,mins[j],pred,mins[j]==pred))

print("\n(B) WHAT CLOSES THE INTERIOR: are separation-TIES common, and does W still avoid 0?")
u=32; a=14; shift,mul,vlam,sig,half=ring(u); random.seed(7)
INF=10**9
ties=0; tie_Wnonzero=0; strict=0; checks=0
for _ in range(1200):
    S=sorted(random.sample(range(u),a))
    if all(((x+half)%u) in S for x in S): continue
    Sg=sig(S)
    v={j:(vlam(Sg[j]) if vlam(Sg[j]) is not None else INF) for j in range(a+1)}
    for k in range(2,a-4):
        checks+=1
        L=v[k+2]+v[k+1]; R=v[k+3]+v[k]
        if L==R:
            ties+=1
            W=[x-y for x,y in zip(mul(Sg[k+2],Sg[k+1]),mul(Sg[k+3],Sg[k]))]
            if any(W): tie_Wnonzero+=1
        else: strict+=1
print("  interior cell-checks: %d.  strict separation (v differ): %d.  ties: %d (of which W!=0: %d, W==0: %d)"%(
    checks,strict,ties,tie_Wnonzero,ties-tie_Wnonzero))
print("  => %.0f%% close by valuation separation; the rest tie but W is still nonzero (deeper layer)."%(
    100*strict/checks))
print("     So the interior is measured-closed, but a VALUATION argument alone is incomplete:")
print("     the tie cases need the deeper lambda-adic / defect structure, not just leading valuations.")
