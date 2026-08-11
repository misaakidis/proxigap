from itertools import combinations
from collections import Counter
u=16; half=8; a=6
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
def sigmas(A):
    S=[[0]*half for _ in range(len(A)+1)]; S[0][0]=1
    for i in A:
        z=mono(i)
        for j in range(len(A),0,-1):
            S[j]=[x+y for x,y in zip(S[j],mul(S[j-1],z))]
    return S
def divlam(c):
    """exact division by lambda=1-x in Z[x]/(x^8+1); returns None if not divisible"""
    t=c[0]-sum(c[1:])
    if t%2: return None
    q=[0]*half; q[0]=t//2
    for i in range(1,half): q[i]=q[i-1]+c[i]
    return q
def vlam(c,cap=40):
    if all(v==0 for v in c): return cap
    n=0
    while n<cap:
        d=divlam(c)
        if d is None: return n
        c=d; n+=1
    return cap

subs=list(combinations(range(u),a))
SIG={A:sigmas(A) for A in subs}
lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
def W(A,i,k):
    S=SIG[A]
    g=lambda j: S[j] if 0<=j<=a else [0]*half
    return [x-y for x,y in zip(mul(g(i),g(k+1)),mul(g(i+1),g(k)))]

print("lambda-adic valuation profile of the minor W_{i,k}, u=16, a=6, 8008 subsets")
print("S_t = {A : v_lambda(W) >= t}.  |S_inf| would be the exact locus.\n")
for (i,k) in [(2,0),(4,2),(6,4),(4,0),(6,2)]:
    V=[vlam(W(A,i,k)) for A in subs]
    cnt=Counter(V); tot=len(subs)
    prof=[]
    for t in range(0,13):
        s=sum(n for v,n in cnt.items() if v>=t); prof.append(s)
    zero=sum(1 for A,v in zip(subs,V) if v>=40)
    print("cell (%d,%d)  [%s]"%(i,k,"clean: locus=lifts" if (i-k)==2 else "dirty"))
    print("   t      :"+"".join("%8d"%t for t in range(0,13)))
    print("   |S_t|  :"+"".join("%8d"%s for s in prof))
    print("   exact locus |{W=0}| = %d   (lifts = %d)\n"%(zero,len(lifts)))

# shell reading of the layer-2 condition: T(A) mod 2 == |odd shell| mod 2
print("shell reading: is 'T(A) even' the same as '|A_0| even' (A_0 = odd-index shell)?  %s"%
      all((sum(A)%2==0)==(len([i for i in A if i%2])%2==0) for A in subs))
# do the non-lift solutions on dirty cells have antipodally-closed shells?
for (i,k) in [(4,0),(6,2)]:
    sol=[A for A in subs if all(c==0 for c in W(A,i,k))]
    nl=[A for A in sol if A not in lifts]
    def shellclosed(A,j):
        Sh=[x for x in A if (x&(2**j-1))==0 and (x>>j)%2==1] if j>0 else [x for x in A if x%2]
        return all(((x+half)%u) in A for x in Sh)
    print("cell (%d,%d): %d non-lift solutions; odd-shell antipodally closed in %d of them"%(
        i,k,len(nl),sum(1 for A in nl if shellclosed(A,0))))
from itertools import combinations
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
    def vlam(c,cap=60):
        if all(v==0 for v in c): return None      # None = infinity (W=0)
        n=0
        while n<cap:
            d=divlam(c)
            if d is None: return n
            c=d; n+=1
        return cap
    def sigmas(A):
        S=[[0]*half for _ in range(len(A)+1)]; S[0][0]=1
        for i in A:
            z=mono(i)
            for j in range(len(A),0,-1):
                S[j]=[x+y for x,y in zip(S[j],mul(S[j-1],z))]
        return S
    return mul,sigmas,vlam,half

print("TERMINATION DEPTH of the lambda-filtration on clean cells (i-k = 2)")
print("D := max over NON-LIFT subsets of v_lambda(W).  Locus = lifts  <=>  v_lambda(W) > D  forces W = 0.\n")
print("   u    a   cell   #subsets   #lifts   locus==lifts?   D = max v_lam on non-lifts   u/2-1")
for (u,a,cells) in [(8,2,[(2,0)]), (8,3,[(2,0),(3,1)]), (16,4,[(2,0),(3,1),(4,2)]),
                    (16,6,[(2,0),(4,2),(6,4)]), (32,4,[(2,0),(4,2)]), (32,6,[(2,0),(6,4)])]:
    mul,sigmas,vlam,half=ring(u)
    subs=list(combinations(range(u),a))
    lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
    for (i,k) in cells:
        D=-1; loc=set()
        for A in subs:
            S=sigmas(A)
            g=lambda j: S[j] if 0<=j<=a else [0]*half
            W=[x-y for x,y in zip(mul(g(i),g(k+1)),mul(g(i+1),g(k)))]
            v=vlam(W)
            if v is None: loc.add(A)
            elif A not in lifts: D=max(D,v)
        print("%5d %4d  (%d,%d) %9d %8d   %-13s %20d %8d"%(
            u,a,i,k,len(subs),len(lifts),str(loc==lifts),D,u//2-1))
