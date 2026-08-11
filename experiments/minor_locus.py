from itertools import combinations
from math import comb
u=16; half=u//2
def mul(A,B):
    C=[0]*(2*half-1)
    for i,ai in enumerate(A):
        if ai:
            for j,bj in enumerate(B):
                if bj: C[i+j]+=ai*bj
    R=[0]*half
    for i,c in enumerate(C):
        if i<half: R[i]+=c
        else: R[i-half]-=c
    return R
def mono(e):
    e%=(2*half); R=[0]*half
    if e<half: R[e]=1
    else: R[e-half]=-1
    return R
def sigmas(A):
    S=[[0]*half for _ in range(len(A)+1)]; S[0][0]=1
    for i in A:
        z=mono(i)
        for j in range(len(A),0,-1):
            t=mul(S[j-1],z); S[j]=[x+y for x,y in zip(S[j],t)]
    return S
def odd(n,k): return (comb(n,k)%2)==1   # == k submask of n

print("LAYER-1 (parity, phi mod lambda) + LAYER-2 (mod lambda^2) vs MEASUREMENT, u=16, all a")
print(" a   cells  L1-kills  L2-flags(clean-predicted)   |  measured-empty  measured-lift-only  measured-dirty  L2 exact?")
for a in range(2,9):
    subs=list(combinations(range(u),a))
    SIG={A:sigmas(A) for A in subs}
    lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
    def W(A,i,k):
        S=SIG[A]
        def g(j): return S[j] if 0<=j<=a else [0]*half
        L=mul(g(i),g(k+1)); R=mul(g(i+1),g(k))
        return [x-y for x,y in zip(L,R)]
    L1=set(); L2=set(); cells=[]
    for i in range(1,a+1):
        for k in range(0,i):
            cells.append((i,k))
            lead = (odd(a,i) and odd(a,k+1)) ^ (odd(a,i+1) and odd(a,k))
            if lead: L1.add((i,k))                     # W != 0 always
            elif odd(a,i) and odd(a,k) and not odd(a,i+1) and not odd(a,k+1):
                # W = lambda*T*(C(a-1,i)+C(a-1,k)) mod lambda^2
                if odd(a-1,i)!=odd(a-1,k): L2.add((i,k))  # forces T even
    emp=set(); liftonly=set(); dirty=set()
    for (i,k) in cells:
        sol=set(A for A in subs if all(c==0 for c in W(A,i,k)))
        if not sol: emp.add((i,k))
        elif sol<=lifts: liftonly.add((i,k))
        else: dirty.add((i,k))
    ok = (L1==emp) and (L2 & dirty == set())
    print(" %d  %5d  %8d  %20d   |  %14d %19d %14d   %s"%(
        a,len(cells),len(L1),len(L2),len(emp),len(liftonly),len(dirty),
        ("L1==empty:%s  L2-disjoint-from-dirty:%s"%(L1==emp, not (L2&dirty)))))

# focused check at a = u/2-2 = 6: does L2 flag exactly the lift-only even-even cells?
a=6
subs=list(combinations(range(u),a)); SIG={A:sigmas(A) for A in subs}
lifts=set(A for A in subs if all(((i+half)%u) in A for i in A))
def W(A,i,k):
    S=SIG[A]
    def g(j): return S[j] if 0<=j<=a else [0]*half
    return [x-y for x,y in zip(mul(g(i),g(k+1)),mul(g(i+1),g(k)))]
print("\nfocused, a=6 (=u/2-2), even-even cells only:")
print("  (i,k)  C(a-1,i)%2 C(a-1,k)%2  L2-flag   |sol|  lift-only?  all-sol-have-T-even?")
for i in range(2,a+1,2):
    for k in range(0,i,2):
        flag = odd(a-1,i)!=odd(a-1,k)
        sol=[A for A in subs if all(c==0 for c in W(A,i,k))]
        Tev=all(sum(A)%2==0 for A in sol)
        print("  (%d,%d)   %d          %d          %s     %5d   %s        %s"%(
            i,k,comb(a-1,i)%2,comb(a-1,k)%2,flag,len(sol),set(sol)<=lifts,Tev))
from itertools import combinations
from math import comb
import random
# Z[zeta_u] = Z[x]/(x^half+1),  half=u/2,  lambda = 1-x
def make(u):
    half=u//2
    def mul(A,B):
        C=[0]*(2*half-1)
        for i,ai in enumerate(A):
            if ai:
                for j,bj in enumerate(B):
                    if bj: C[i+j]+=ai*bj
        R=[0]*half
        for i,c in enumerate(C):
            R[i if i<half else i-half] += c if i<half else -c
        return R
    def mono(e):
        e%=(2*half); R=[0]*half
        if e<half: R[e]=1
        else: R[e-half]=-1
        return R
    def divlam(P):
        """divide by (1-x) in Z[x]/(x^half+1); returns (Q,rem) with P = (1-x)Q + rem, rem in Z."""
        # lift to Z[x] of degree<half, do synthetic division by (1-x): P(x)=(1-x)Q(x)+P(1)
        c=list(P); r=sum(c)          # P(1)
        c[0]-=r
        # now (1-x) | c as a polynomial;  c(x) = (1-x)q(x)
        q=[0]*(half-1); acc=0
        for i in range(half-1,0,-1):
            # c_i = -q_{i-1} + q_i  (with q_half-1... ) do it forward instead
            pass
        # forward: c_0=q_0, c_i=q_i-q_{i-1} => q_i = c_i + q_{i-1}
        q=[0]*half; q[0]=c[0]
        for i in range(1,half): q[i]=c[i]+q[i-1]
        assert q[half-1]==0, "division failed"
        return q[:half-1]+[0], r
    def sigmas(A):
        S=[[0]*half for _ in range(len(A)+1)]; S[0][0]=1
        for i in A:
            z=mono(i)
            for j in range(len(A),0,-1):
                t=mul(S[j-1],z); S[j]=[x+y for x,y in zip(S[j],t)]
        return S
    return sigmas,divlam,half

print("direct check of  sigma_j(A) = eps_j + lambda*delta_j  (mod lambda^2)")
print("  eps_j = C(a,j) mod 2,  delta_j = C(a-1,j-1)*T(A) mod 2,  T(A)=sum of A")
random.seed(7)
bad=0; tot=0
for u in (8,16,32):
    sigmas,divlam,half=make(u)
    for a in range(1,min(u,9)):
        pool=list(combinations(range(u),a))
        sample=pool if len(pool)<=300 else random.sample(pool,300)
        for A in sample:
            S=sigmas(A); T=sum(A)
            for j in range(0,a+1):
                eps=comb(a,j)%2
                delta=(comb(a-1,j-1)*T)%2 if j>=1 else 0
                # sigma_j - eps  should be divisible by lambda, quotient = delta mod lambda
                P=list(S[j]); P[0]-=eps
                Q,r=divlam(P)
                tot+=1
                if r%2!=0: bad+=1; print("  FAIL divisibility u=%d a=%d j=%d A=%s"%(u,a,j,A)); break
                # quotient mod lambda == quotient evaluated at x=1, mod 2
                if (sum(Q))%2 != delta%2:
                    bad+=1; print("  FAIL delta u=%d a=%d j=%d A=%s got %d want %d"%(u,a,j,A,sum(Q)%2,delta%2)); break
print("checked %d (u,a,A,j) instances across u=8,16,32 : %d failures"%(tot,bad))

# --- submask fact: a = 2^(kappa-1)-2 has submasks exactly the even integers <= a ---
print("\nsubmask check, a = 2^(kappa-1)-2  (Corollary 19.1's hypothesis):")
for kap in range(3,21):
    a2=2**(kap-1)-2
    sm=set(j for j in range(a2+1) if (j & a2)==j)
    print("  kappa=%2d u=%7d a=%7d  submasks == evens: %s"%(kap,2**kap,a2,sm==set(range(0,a2+1,2))))
