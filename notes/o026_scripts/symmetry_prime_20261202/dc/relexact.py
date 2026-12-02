exec(open("rel.py").read().split("r1=analyse")[0])
from fractions import Fraction
p=998244353; mu=setup(p); n=16
def relation(fam, u):
    rows=[poly([mu[(u*i)%n] for i in U],p) for U in fam]
    ns=left_null(rows,p); c=ns[0]; c0=c[0]
    return [x*pow(c0,-1,p)%p for x in c] if c0 else None
def ratrec(a,p):   # rational reconstruction
    r0,r1=p,a%p; s0,s1=0,1
    import math
    while r1*r1*2>p:
        q=r0//r1; r0,r1=r1,r0-q*r1; s0,s1=s1,s0-q*s1
    if s1==0: return None
    return Fraction(r1, s1) if s1>0 else Fraction(-r1,-s1)
odd=[1,3,5,7,9,11,13,15]
# solve x_u = sum_k a_k mu[u k mod 16], k=0..7
V=[[mu[(u*k)%n] for k in range(8)] for u in odd]
def solve(M,b):
    A=[row[:]+[bb] for row,bb in zip(M,b)]; N_=len(A)
    for c in range(N_):
        q=next(i for i in range(c,N_) if A[i][c]%p); A[c],A[q]=A[q],A[c]
        inv=pow(A[c][c],-1,p); A[c]=[v*inv%p for v in A[c]]
        for i in range(N_):
            if i!=c and A[i][c]%p:
                f=A[i][c]; A[i]=[(A[i][j]-f*A[c][j])%p for j in range(N_+1)]
    return [A[i][N_] for i in range(N_)]
def fmt(coeffs):
    terms=[f"{c}·ζ^{k}" if k else f"{c}" for k,c in enumerate(coeffs) if c!=0]
    return " + ".join(terms) if terms else "0"
for fam,s in fams[:8]:
    rels=[relation(fam,u) for u in odd]
    if any(r is None for r in rels): print(fam,"c1=0 in some conjugate"); continue
    out=[]
    for i in range(4):
        a=solve(V,[rels[j][i] for j in range(8)])
        out.append(fmt([ratrec(x,p) for x in a]))
    print(fam, "sym" if s else "", "\n   c =", out)
