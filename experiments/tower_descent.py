from itertools import combinations
from math import comb
def ring(u):
    half=u//2
    def mul(A,B):
        C=[0]*(len(A)+len(B)-1)
        for i,ai in enumerate(A):
            if ai:
                for j,bj in enumerate(B):
                    if bj: C[i+j]+=ai*bj
        R=[0]*half
        for i,c in enumerate(C): R[i%half if i<half else (i-half)]+= c if i<half else -c
        return R
    def mono(e):
        e%=2*half; R=[0]*half
        if e<half: R[e]=1
        else: R[e-half]=-1
        return R
    Z=[0]*half; ONE=[0]*half; ONE[0]=1
    def polymul(P,Q):   # polynomials with coefficients in the ring
        R=[list(Z) for _ in range(len(P)+len(Q)-1)]
        for i,pi in enumerate(P):
            for j,qj in enumerate(Q):
                t=mul(pi,qj); R[i+j]=[x+y for x,y in zip(R[i+j],t)]
        return R
    def sigpoly(S):     # prod_{i in S} (1 + zeta^i t)  as list of ring coeffs
        P=[list(ONE)]
        for i in S: P=polymul(P,[list(ONE),mono(i)])
        return P
    return mul,mono,polymul,sigpoly,half,Z,ONE

u=16; half=8; a=6
mul,mono,polymul,sigpoly,half,Z,ONE=ring(u)
def get(L,j): return L[j] if 0<=j<len(L) else list(Z)
def sub(x,y): return [p-q for p,q in zip(x,y)]
def iszero(x): return all(c==0 for c in x)

subs=list(combinations(range(u),a))
def split(A):
    A=set(A); P=set(); Q=set()
    for i in A:
        if (i+half)%u in A: P.add(i)
        else: Q.add(i)
    return sorted(P),sorted(Q)

print("(1) factorisation  P(t) = Pi(t^2) * C(t),  E = Pi*C_e,  O = Pi*C_o")
ok=True
for A in subs:
    Pp,Q=split(A)
    B=[i for i in Pp if i<half]                      # one from each antipodal pair
    Pi=[list(ONE)]
    for b in B: Pi=polymul(Pi,[list(ONE),[-c for c in mono(2*b)]])   # (1 - zeta^{2b} s)
    C=sigpoly(Q)
    Ce=[C[j] for j in range(0,len(C),2)]; Co=[C[j] for j in range(1,len(C),2)]
    S=sigpoly(sorted(A))
    E=[S[j] for j in range(0,len(S),2)]; O=[S[j] for j in range(1,len(S),2)]
    PE=polymul(Pi,Ce); PO=polymul(Pi,Co) if Co else []
    ok &= all(iszero(sub(get(E,j),get(PE,j))) for j in range(max(len(E),len(PE))))
    ok &= all(iszero(sub(get(O,j),get(PO,j))) for j in range(max(len(O),len(PO))))
print("    holds for all %d subsets at u=16,a=6 : %s"%(len(subs),ok))

print("\n(2) defect-2 identity:  minor = +/- gamma*c * (Pi_c^2 - Pi_{c-1}Pi_{c+1})   [a HANKEL minor one rung down]")
okEE=okOO=True; n2=0
for A in subs:
    Pp,Q=split(A)
    if len(Q)!=2: continue
    n2+=1
    B=[i for i in Pp if i<half]
    Pi=[list(ONE)]
    for b in B: Pi=polymul(Pi,[list(ONE),[-c for c in mono(2*b)]])
    q1,q2=Q; gam=mono(q1+q2); cc=[x+y for x,y in zip(mono(q1),mono(q2))]
    S=sigpoly(sorted(A))
    for c in range(0,a//2):
        # even-even cell (2c+2, 2c)
        W=sub(mul(get(S,2*c+2),get(S,2*c+1)), mul(get(S,2*c+3),get(S,2*c)))
        H=sub(mul(get(Pi,c),get(Pi,c)), mul(get(Pi,c-1),get(Pi,c+1)))
        okEE &= iszero(sub(W, mul(mul(gam,cc),H)))
        # odd-odd cell (2c+3, 2c+1)
        W2=sub(mul(get(S,2*c+3),get(S,2*c+2)), mul(get(S,2*c+4),get(S,2*c+1)))
        H2=sub(mul(get(Pi,c+1),get(Pi,c+1)), mul(get(Pi,c),get(Pi,c+2)))
        okOO &= iszero(sub(W2, mul(cc,H2)))
print("    %d defect-2 subsets.  even-even: %s    odd-odd: %s"%(n2,okEE,okOO))

print("\n(3) the parity kill of the descended Hankel minor  W_{c,c-1} at rung u/2 with |B^2| = p")
print("    need  [c sub p] + [c+1 sub p][c-1 sub p]  ==  1  for all c.  p = 2^t - 2 shape:")
for t in range(2,10):
    p=2**t-2
    vals=[( (comb(p,c)%2) + (comb(p,c+1)%2)*(comb(p,c-1)%2 if c>=1 else 0) )%2 for c in range(0,p+1)]
    print("      p=%5d (=2^%d-2)  all cells nonvanishing: %s"%(p,t,all(v==1 for v in vals)))
print("    counterexample shape (p not of that form):")
for p in (5,9,11):
    bad=[c for c in range(0,p+1) if ((comb(p,c)%2)+(comb(p,c+1)%2)*(comb(p,c-1)%2 if c>=1 else 0))%2==0]
    print("      p=%2d : cells with NO parity info: %s"%(p,bad))

print("\n(4) consequence: is any defect-2 subset in an i-k=2 cell?  and what defects DO appear?")
for k in range(0,a-1):
    sol=[]
    for A in subs:
        S=sigpoly(sorted(A))
        W=sub(mul(get(S,k+2),get(S,k+1)), mul(get(S,k+3),get(S,k)))
        if iszero(W): sol.append(A)
    ds=sorted(set(len(split(A)[1]) for A in sol))
    print("    cell (%d,%d): |locus|=%3d   antipodal defects present: %s"%(k+2,k,len(sol),ds))

print("\n(5) the d=4 recursion:  kappa_{0,1} = -(e_1e_2 - e_3) = -W_{2,0}(Q), Q the defect set")
ok4=True; n4=0
for A in subs:
    Pp,Q=split(A)
    if len(Q)!=4: continue
    n4+=1
    C=sigpoly(Q); e=lambda j: get(C,j)
    kap=sub(e(3), mul(e(1),e(2)))
    SQ=sigpoly(Q)
    W20Q=sub(mul(get(SQ,2),get(SQ,1)), get(SQ,3))
    ok4 &= iszero(sub(kap,[-x for x in W20Q]))
print("    %d defect-4 subsets, identity holds: %s"%(n4,ok4))
