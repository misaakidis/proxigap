"""Fold calculus and the q-Pascal triangle on the window minor.
(1) pair extension (fold step): D(T u {x,-x}) = D(T) - x^2 e3(T) + x^4 e1(T): a quadratic in y = x^2, a point of the folded polygon mu_{N/2};
    degenerate (all pair extensions zero) iff e1 = e3 = D = 0, i.e. T antipodal: the exact half is the degenerate locus of the pair descent.
(2) arcs: for T = {w^a, ..., w^{a+h-1}}, D(T) = w^{5a+4} [h]^2 [h-1] [h-2] [h+1] / ([2][3][4]) with [n] = (1-w^n)/(1-w) (q-Pascal closed form);
    its norm over Z[zeta] is a power of 2, so an arc is never accidental at an odd prime.
Checks at the model p = 100129 (conductor 32) and at p = 257 (conductor 256)."""
import numpy as np, random
def prim_root_mod(p):
    def f(n):
        out=[]; d=2
        while d*d<=n:
            while n%d==0: out.append(d); n//=d
            d+=1
        if n>1: out.append(n)
        return out
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in set(f(p-1))): return g
def esym(vals,p,k=4):
    e=[1]+[0]*k
    for v in vals:
        for j in range(k,0,-1): e[j]=(e[j]+e[j-1]*v)%p
    return e
def D(vals,p): e=esym(vals,p); return (e[2]*e[3]-e[1]*e[4])%p
random.seed(5)
for N,p in ((32,100129),(256,257)):
    g=prim_root_mod(p); w=pow(g,(p-1)//N,p); pw=[pow(w,i,p) for i in range(N)]; m=N//2
    # (1) pair extension
    for _ in range(300):
        h=random.choice(range(1,N//2-2)); T=random.sample(range(N),h); S=set(T)
        free=[i for i in range(m) if i not in S and (i+m) not in S]
        if not free: continue
        i=random.choice(free); y=pw[2*i%N] if False else (pw[i]*pw[i])%p
        e=esym([pw[t] for t in T],p)
        lhs=D([pw[t] for t in T]+[pw[i],pw[(i+m)%N]],p); rhs=(D([pw[t] for t in T],p)-y*e[3]+y*y%p*e[1])%p
        assert lhs==rhs
    # (2) arcs
    inv=lambda n: pow(n,p-2,p); q=lambda n: ((1-pow(w,n,p))*inv((1-w)%p))%p
    for _ in range(200):
        h=random.randrange(3,N-1); a=random.randrange(N)
        lhs=D([pw[(a+j)%N] for j in range(h)],p)
        rhs=(pow(w,5*a+4,p)*q(h)*q(h)*q(h-1)*q(h-2)*q(h+1)*inv((q(2)*q(3)*q(4))%p))%p
        assert lhs==rhs,(N,p,h,a)
    print("conductor %d, p = %d: pair-extension identity (300 cases) and the arc closed form (200 arcs) verified" % (N,p))
# norm of the arc minor over Z[zeta_256] is a power of two: N([n]) = N(1 - zeta^n)/N(1 - zeta), a power of 2 (unit for odd n)
import cmath
Nn=256
def norm_q(n):
    v=1.0
    for k in range(1,Nn,2):
        z=cmath.exp(2j*cmath.pi*k/Nn); v*=abs((1-z**n)/(1-z))
    return v
h=126; val=norm_q(h)**2*norm_q(h-1)*norm_q(h-2)*norm_q(h+1)/(norm_q(2)*norm_q(3)*norm_q(4))
import math; print("norm of the minor of a 126-arc at conductor 256: 2^%.3f (an integer power of two: %s)" % (math.log2(val), abs(math.log2(val)-round(math.log2(val)))<1e-6))
