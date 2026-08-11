from itertools import combinations
import random, time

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
    def divlam(c):
        t=c[0]-sum(c[1:])
        if t%2: return None
        q=[0]*half; q[0]=t//2
        for i in range(1,half): q[i]=q[i-1]+c[i]
        return q
    def vlam(c,cap=300):
        if not any(c): return None
        n=0
        while n<cap:
            d=divlam(c)
            if d is None: return n
            c=d; n+=1
        return cap
    def sig(S):
        a=len(S); out=[[0]*half for _ in range(a+1)]; out[0][0]=1
        for i in S:
            for j in range(a,0,-1):
                t=shift(out[j-1],i); out[j]=[x+y for x,y in zip(out[j],t)]
        return out
    return shift,mul,vlam,sig,half

print("(0) translation equivariance is a THEOREM, not a measurement:")
print("    sigma_j(A+c) = zeta^{jc} sigma_j(A)  =>  W_{3,1}(A+c) = zeta^{5c} W_{3,1}(A)  => v_lambda preserved")
shift,mul,vlam,sig,half=ring(32)
ok=True
random.seed(1)
for _ in range(200):
    A=sorted(random.sample(range(32),6)); c=random.randrange(32)
    B=sorted((x+c)%32 for x in A)
    SA=sig(A); SB=sig(B)
    WA=[x-y for x,y in zip(mul(SA[3],SA[2]),mul(SA[4],SA[1]))]
    WB=[x-y for x,y in zip(mul(SB[3],SB[2]),mul(SB[4],SB[1]))]
    ok &= (WB==shift(WA,5*c))
print("    verified on 200 random (A,c) at u=32:",ok)
print("    Galois: tau_t(lambda)=1-zeta^t is an associate of lambda, so v_lambda is Galois-invariant. [P]")
print("    => safe to quotient by translation: fix 0 in A.\n")

def run(u,a,label,pool,limit=None):
    shift,mul,vlam,sig,half=ring(u)
    sep=0; tie=0; tie_nz=0; zero=0; n=0; t0=time.time()
    for A in pool:
        S=sig(A)
        v=[vlam(S[j]) for j in (1,2,3,4)]
        if None in v:   # some sigma vanished (cannot happen for antipodal-free sigma_1, but guard)
            L=R=None
        else:
            L=v[2]+v[1]; R=v[3]+v[0]
        if L is not None and L!=R: sep+=1
        else:
            tie+=1
            W=[x-y for x,y in zip(mul(S[3],S[2]),mul(S[4],S[1]))]
            if any(W): tie_nz+=1
            else: zero+=1
        n+=1
        if limit and n>=limit: break
    print("  %-38s n=%7d  separated=%7d  ties=%5d (of which W!=0: %5d, W==0: %d)  [%.0fs]"%(
        label,n,sep,tie,tie_nz,zero,time.time()-t0))
    return sep,tie,zero

print("(1) SEPARATION CRITERION  v(s3)+v(s2) != v(s4)+v(s1)  =>  W_{3,1} != 0")
# u=16 control, a=6, antipodal-free, exhaustive
pool=[A for A in combinations(range(16),6) if not any(((q+8)%16) in A for q in A)]
run(16,6,"u=16 a=6 antipodal-free (exhaustive)",pool)
# u=32, a=4, antipodal-free, exhaustive
pool=[A for A in combinations(range(32),4) if not any(((q+16)%32) in A for q in A)]
run(32,4,"u=32 a=4 antipodal-free (exhaustive)",pool)
# u=32, a=6, antipodal-free, containing 0 (translation-reduced, exhaustive on the quotient)
pool=[A for A in combinations(range(32),6) if A[0]==0 and not any(((q+16)%32) in A for q in A)]
print("  (u=32 a=6 translation-reduced class count: %d)"%len(pool))
run(32,6,"u=32 a=6 antipodal-free, 0 in A (exhaust.)",pool)
