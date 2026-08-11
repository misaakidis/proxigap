from itertools import product
from collections import defaultdict
import statistics, math
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def count_N(p,w,u):
    h=u//2; pw=[pow(w,j,p) for j in range(u)]
    D=defaultdict(int)
    for x in product((-1,0,1),repeat=h):
        D[sum(xi*pw[j] for j,xi in enumerate(x))%p]+=1
    return sum(D[(-sum(xi*pw[h+j] for j,xi in enumerate(x)))%p] for x in product((-1,0,1),repeat=u-h))

# structural floor: ternary x with sum x_j zeta^j = 0 in Z[zeta_u] (char 0) -- p-independent
def floor_count(u):
    # zeta_u root of Phi_u; reduce in Z[z]/(z^u-1) then test divisibility by Phi_u via char-0 eval:
    # x is structural iff Phi_u(z) | sum x_j z^j  in Q[z].  Work with Z[z]/(Phi_u).
    # build Phi_u for u=12: z^4 - z^2 + 1
    PHI={12:[1,0,-1,0,1], 8:[1,0,0,0,1], 16:[1]+[0]*7+[1]}
    P=PHI[u]; d=len(P)-1
    def red(c):
        c=c[:]
        for i in range(len(c)-1,d-1,-1):
            if c[i]:
                for j in range(d+1):
                    c[i-d+j]-= c[i]*P[j]
        return c[:d]
    n=0
    for x in product((-1,0,1),repeat=u):
        if all(v==0 for v in red(list(x))): n+=1
    return n

u=12
FL=floor_count(u)
print("u=%d  3^u=%d   structural floor (char-0 vanishing ternary vectors) = %d"%(u,3**u,FL))
prims=[p for p in range(200,6000) if p%u==1 and isprime(p)]
rows=[]
for p in prims:
    g=2
    while pow(g,(p-1)//2,p)==1 or pow(g,(p-1)//3,p)==1: g+=1
    w=pow(g,(p-1)//u,p)
    N=count_N(p,w,u); rows.append((p,N,N-FL,3**u/p))
print("\n  p       N   accidents=N-floor   annealed 3^u/p   acc/annealed")
for p,N,A,An in rows[:6]+rows[-4:]:
    print("%6d %7d %12d %17.1f %14.4f"%(p,N,A,An,A/An))
r=[A/An for _,_,A,An in rows]
zeros=sum(1 for _,_,A,_ in rows if A==0)
print("\naccident/annealed ratio: mean=%.4f median=%.4f min=%.4f MAX=%.4f"%(
    statistics.mean(r),statistics.median(r),min(r),max(r)))
print("primes with ZERO accidents: %d / %d"%(zeros,len(rows)))
print("primes with accidents >= annealed: %d / %d  (%.3f)"%(sum(1 for x in r if x>=1),len(r),sum(1 for x in r if x>=1)/len(r)))
print("\nBEST-p gain over annealed: %+.2f bits    WORST-p loss: %s"%(
    math.log2(max(r)), ("-inf (some p have zero accidents)" if zeros else "%+.2f bits"%math.log2(min(r)))))
from itertools import product
from fractions import Fraction
import math, random
PHI={8:[1,0,0,0,1], 12:[1,0,-1,0,1], 16:[1,0,0,0,0,0,0,0,1]}
def make(u):
    P=PHI[u]; d=len(P)-1
    def redPhi(c):
        c=list(c)
        for i in range(len(c)-1,d-1,-1):
            if c[i]:
                q=c[i]
                for j in range(d+1): c[i-d+j]-=q*P[j]
        return c[:d]
    def res(c):
        r=redPhi(c); M=[]; cur=r[:]
        for k in range(d):
            M.append(cur[:]); cur=redPhi([0]+cur)
        A=[[Fraction(M[i][j]) for j in range(d)] for i in range(d)]
        det=Fraction(1)
        for i in range(d):
            piv=next((r2 for r2 in range(i,d) if A[r2][i]!=0),None)
            if piv is None: return 0
            if piv!=i: A[i],A[piv]=A[piv],A[i]; det=-det
            det*=A[i][i]; inv=A[i][i]
            for r2 in range(i+1,d):
                f=A[r2][i]/inv
                for c2 in range(i,d): A[r2][c2]-=f*A[i][c2]
        return int(det)
    return res,d
def lpf(n):
    n=abs(n); best=1; i=2
    while i*i<=n:
        while n%i==0: best=i; n//=i
        i+=1
    return max(best,n) if n>1 else best

print(" u  phi(u)  trivial a^(u/2)=u^(u/2)   max|Res| seen   max accident prime p=1 mod u   slack(bits)  reach")
for u in (8,12,16):
    res,d=make(u)
    triv=u**(u//2)
    if u<16: vecs=product((-1,0,1),repeat=u); tag="exhaustive"
    else:
        random.seed(1); vecs=[tuple(random.choice((-1,0,1)) for _ in range(u)) for _ in range(400000)]; tag="sampled 4e5"
    mr=0; mp=0
    for x in vecs:
        R=res(x)
        if R==0: continue
        if abs(R)>mr: mr=abs(R)
        q=lpf(R)
        if q%u==1 and q>mp: mp=q
    print("%3d %6d  %22d %15d %28d  %10.2f  %.2f   [%s]"%(
        u,d,triv,mr,mp,math.log2(triv)-math.log2(mr),
        math.log2(mp)/math.log2(triv) if mp>1 else 0.0, tag))
