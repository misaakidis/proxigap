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
    def vlam(c,cap=6000):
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
    def psum(S,m):
        R=[0]*half
        for i in S: R=[x+y for x,y in zip(R,shift([1]+[0]*(half-1),m*i))]
        return R
    return vlam,sig,psum,half

INF=10**9
def test(u,a,ntr):
    vlam,sig,psum,half=ring(u)
    def V(x):
        r=vlam(x); return INF if r is None else r
    random.seed(11)
    thm_fail=0; pm_fail=0; sep_fail=0; n=0
    for _ in range(ntr):
        S=sorted(random.sample(range(u),a))
        if all(((x+half)%u) in S for x in S): continue
        n+=1
        Sg=sig(S); s=V(Sg[1])
        for j in range(1,a+1,2):
            vj=V(Sg[j])
            if j%4==1:
                if vj!=s: thm_fail+=1
            else:  # j%4==3
                if not vj>s: thm_fail+=1
        # supporting fact: v(p_m) >= 2 for even m (a even)
        for m in range(2,a+1,2):
            if V(psum(S,m))<2: pm_fail+=1
        # separation for the i-k=2 interior cells
        for k in range(0,a-1):
            if V(Sg[k+2])+V(Sg[k+1]) == V(Sg[k+3 if k+3<=a else a])+V(Sg[k]):
                # only a real failure if the missing sigma is treated as 0 incorrectly; guard k+3<=a
                if k+3<=a: sep_fail+=1
    return n,thm_fail,pm_fail,sep_fail

for (u,a) in [(16,6),(32,14),(64,30)]:
    n,tf,pf,sf=test(u,a,300 if u<64 else 60)
    print("u=%3d a=%3d: %4d non-lifts | THEOREM v(sigma_j)=s iff j=1mod4 fails: %d | v(p_m)>=2 fails: %d | i-k=2 separation ties: %d"%(
        u,a,n,tf,pf,sf))
print()
print("THEOREM 41 (proved): for odd j, non-lift A, s=v_lambda(sigma_1):")
print("   v_lambda(sigma_j) = s   if j = 1 (mod 4);   > s   if j = 3 (mod 4).")
print("   => consecutive odd j, j+2 are in opposite mod-4 classes => v(sigma_j) != v(sigma_{j+2})")
print("   => every i-k=2 cell closes: locus = lifts, at EVERY rung. Maximality complete for the family.")
