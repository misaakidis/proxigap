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
    def sig(A):
        S=[[0]*half for _ in range(len(A)+1)]; S[0][0]=1
        for i in A:
            z=mono(i)
            for j in range(len(A),0,-1):
                S[j]=[x+y for x,y in zip(S[j],mul(S[j-1],z))]
        return S
    def psum(A,j):
        R=[0]*half
        for i in A:
            m=mono(j*i); R=[x+y for x,y in zip(R,m)]
        return R
    return mul,mono,sig,psum,half

print("(1) identity  W_{2,0} = (p_1^3 - p_3)/3   and   p_3 = tau_3(p_1)")
for u in (8,16,32):
    mul,mono,sig,psum,half=ring(u)
    ok1=ok2=True
    for a in range(1,7):
        for A in list(combinations(range(u),a))[:400]:
            S=sig(A); g=lambda j: S[j] if 0<=j<=a else [0]*half
            W=[x-y for x,y in zip(mul(g(2),g(1)),mul(g(3),g(0)))]
            p1=psum(A,1); p3=psum(A,3)
            cube=mul(mul(p1,p1),p1)
            lhs=[3*w for w in W]; rhs=[x-y for x,y in zip(cube,p3)]
            ok1 &= (lhs==rhs)
            # tau_3 acts by zeta -> zeta^3 ; apply to p1 coefficientwise
            t=[0]*half
            for idx,c in enumerate(p1):
                if c:
                    m=mono(3*idx); t=[x+c*y for x,y in zip(t,m)]
            ok2 &= (t==p3)
    print("   u=%3d :  3W = p_1^3 - p_3  %s     tau_3(p_1) = p_3  %s"%(u,ok1,ok2))

print("\n(2) order of 3 mod u  (needed: tau_3^{u/4} = id)")
for k in range(3,12):
    u=2**k; o=1; x=3%u
    while x!=1: x=x*3%u; o+=1
    print("   u=%5d  ord_u(3)=%5d   u/4=%5d   %s"%(u,o,u//4,o==u//4))

print("\n(3) Theorem 25 at u=16: is  {W_{2,0}=0} == {sigma_1=0} == {lifts}  for a EVEN, and what happens for a odd?")
u=16; mul,mono,sig,psum,half=ring(u)
for a in range(2,9):
    subs=list(combinations(range(u),a))
    lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
    Wz=set(); s1z=set(); s1unit=set()
    for A in subs:
        S=sig(A); g=lambda j: S[j] if 0<=j<=a else [0]*half
        W=[x-y for x,y in zip(mul(g(2),g(1)),mul(g(3),g(0)))]
        if all(c==0 for c in W): Wz.add(A)
        if all(c==0 for c in S[1]): s1z.add(A)
        if any(S[1]==mono(m) for m in range(2*half)): s1unit.add(A)
    print("   a=%d  |{W=0}|=%4d  |{sigma_1=0}|=%4d  |{sigma_1 in mu_u}|=%4d  |lifts|=%3d   {W=0}=={s1=0} U {s1 in mu_u}? %s"
          %(a,len(Wz),len(s1z),len(s1unit),len(lifts), Wz==(s1z|s1unit)))

print("\n(4) duality k -> a-k-3 on the i-k=2 family, and the (a,a-2) cell")
u=16; a=6; mul,mono,sig,psum,half=ring(u)
subs=list(combinations(range(u),a))
lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
for k in range(0,a-1):
    sol=set()
    for A in subs:
        S=sig(A); g=lambda j: S[j] if 0<=j<=a else [0]*half
        W=[x-y for x,y in zip(mul(g(k+2),g(k+1)),mul(g(k+3),g(k)))]
        if all(c==0 for c in W): sol.add(A)
    tag=[]
    if k==0: tag.append("PROVED: Galois (Thm 25)")
    if k==a-2: tag.append("PROVED: W=sigma_a*sigma_{a-1}, one line")
    if k==a-3: tag.append("PROVED: dual of k=0")
    print("   cell (%d,%d)  k=%d  dual k'=%d  |locus|=%3d  =lifts? %s   %s"%(
        k+2,k,k,a-k-3,len(sol),sol==lifts,"; ".join(tag) or "OPEN"))
