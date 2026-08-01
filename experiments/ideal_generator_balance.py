#!/usr/bin/env python3
"""Is N_sp controlled by the BALANCE of the ideal's generator?  The decisive test.

THE PICTURE.  Lambda_2 = {b in Z^8 : sum b_s eta^s = 0 mod p} is not a generic lattice: under
Z^8 = Z[eta] = Z[zeta_16] it IS THE IDEAL p_frak = (p, eta - u), a degree-1 prime above p
(degree 1 because p = 1 mod 32 splits completely).  Two consequences.

  * The power basis of Z[zeta_{2^k}] is ORTHOGONAL under the Minkowski embedding, so the
    coefficient l2-norm IS the geometric norm up to the factor phi = 8.  Hence plain LLL in
    the coefficient basis is Minkowski reduction, and Q_2 = n * ||c||^2 says the surface
    energy IS n times the squared lattice norm.
  * Z[zeta_16] has class number 1, so p_frak = (pi) is PRINCIPAL, and b in p_frak means
    beta = pi*gamma with |beta|_sigma = |pi|_sigma |gamma|_sigma.  The box condition on beta
    is therefore a box on gamma WEIGHTED BY 1/|pi|_sigma, whose SHAPE is the archimedean
    profile of pi.  Balanced pi (all |pi|_sigma ~ p^{1/8}) gives a round box and the Gaussian
    count; skewed pi gives an elongated box and a different count.

THE PREDICTION BEING TESTED: the eight N_sp = 1 primes at n = 32 should have measurably more
SKEWED generators than the fifteen N_sp = 0 primes.

MEASURES.  lambda_1 = the shortest nonzero vector of p_frak (LLL plus a small enumeration).
The AM-GM floor is ||beta||^2 = 8*sum b_s^2 >= 8*p^{1/4}, since p <= |N(beta)| <= (sum b^2)^4;
so SLACK := (sum b_s^2 at lambda_1) / p^{1/4} is a scale-free "gap to Minkowski", equal to 1
for a perfectly balanced generator and larger when the lattice is skewed.  The log-profile
skew is std(log|beta|_sigma) over the eight embeddings, which is what the log-unit lattice
acts on; note multiplication by a root of unity leaves it EXACTLY invariant, so it is a
property of the ideal and not of the chosen representative up to torsion.
"""
import itertools, sys
import numpy as np

NSP = {1153:1,1217:1,1249:1,1409:1,2113:1,2689:1,3457:1,4001:1}
# exact short-vector counts in {-2..2}^8, from the earlier exhaustive run
K2 = {1153:305,1217:337,1249:289,1409:337,1601:273,1697:257,1889:209,2017:177,2081:193,
      2113:177,2273:209,2593:145,2657:161,2689:193,2753:145,3041:113,3137:113,3169:145,
      3329:145,3361:129,3457:129,3617:113,4001:81}

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**0.5)+1))
def window(n): return [p for p in range(n*n,4*n*n+1) if p%n==1 and isprime(p)]
def zeta_of(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            if len({pow(z,j,p) for j in range(n)})==n: return z
    raise RuntimeError

def norm8(b):
    """N(sum b_s eta^s) in Z[zeta_16], exactly: eta^{8+r} = -eta^r, 8x8 Bareiss determinant."""
    M=[[0]*8 for _ in range(8)]
    for k in range(8):
        for s in range(8):
            if b[s]==0: continue
            e=s+k
            M[e-8][k]+=-b[s] if e>=8 else 0
            if e<8: M[e][k]+=b[s]
    A=[r[:] for r in M]; prev=1; sign=1
    for i in range(7):
        if A[i][i]==0:
            piv=next((r for r in range(i+1,8) if A[r][i]!=0),None)
            if piv is None: return 0
            A[i],A[piv]=A[piv],A[i]; sign=-sign
        for r in range(i+1,8):
            for c in range(i+1,8):
                A[r][c]=(A[r][c]*A[i][i]-A[r][i]*A[i][c])//prev
        prev=A[i][i]
    return sign*A[7][7]

def lll(B, delta=0.99):
    B=[list(map(float,v)) for v in B]; Bi=[list(v) for v in B]
    n=len(B)
    def gs():
        Bs=[]; mu=[[0.0]*n for _ in range(n)]
        for i in range(n):
            v=list(map(float,Bi[i]))
            for j in range(i):
                d=sum(x*x for x in Bs[j])
                mu[i][j]=sum(a*b for a,b in zip(Bi[i],Bs[j]))/d if d>1e-12 else 0.0
                v=[a-mu[i][j]*b for a,b in zip(v,Bs[j])]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gs(); k=1
    it=0
    while k<n and it<20000:
        it+=1
        for j in range(k-1,-1,-1):
            if abs(mu[k][j])>0.5:
                q=int(round(mu[k][j]))
                Bi[k]=[a-q*b for a,b in zip(Bi[k],Bi[j])]
                Bs,mu=gs()
        if sum(x*x for x in Bs[k]) >= (delta-mu[k][k-1]**2)*sum(x*x for x in Bs[k-1]):
            k+=1
        else:
            Bi[k],Bi[k-1]=Bi[k-1],Bi[k]; Bs,mu=gs(); k=max(k-1,1)
    return Bi

if __name__=="__main__":
    n=32
    print(f"{'p':>6} {'N_sp':>5} {'lam1^2/8':>9} {'p^(1/4)':>8} {'slack':>7} {'|N(lam1)|':>10}"
          f" {'=p?':>5} {'logprof skew':>13} {'K2':>5} {'K2/(5^8/p)':>11}")
    rows=[]
    for p in window(n):
        z=zeta_of(n,p); u=z*z%p                     # eta of order 16
        U=[pow(u,s,p) for s in range(8)]
        # HNF basis of p_frak = {b : sum b_s u^s = 0 mod p}
        B=[[p]+[0]*7]
        for s in range(1,8):
            v=[(-U[s])%p]+[0]*7; v[s]=1; B.append(v)
        R=lll(B)
        # short enumeration over small combinations of the reduced basis
        best=None
        for coef in itertools.product(range(-1,2),repeat=8):
            if all(c==0 for c in coef): continue
            v=[sum(coef[i]*R[i][j] for i in range(8)) for j in range(8)]
            q=sum(x*x for x in v)
            if best is None or q<best[0]: best=(q,v)
        q,v=best
        Nv=norm8(v)
        # archimedean profile
        prof=[]
        for k in range(8):
            w=np.exp(2j*np.pi*(2*k+1)/16)
            prof.append(abs(sum(v[s]*w**s for s in range(8))))
        lg=np.log(np.array(prof)+1e-300)
        slack=q/p**0.25
        rows.append((p,NSP.get(p,0),slack,float(np.std(lg)),K2[p]/(5**8/p)))
        print(f"{p:>6} {NSP.get(p,0):>5} {q:>9} {p**0.25:>8.2f} {slack:>7.3f} {abs(Nv):>10}"
              f" {str(abs(Nv)==p):>5} {np.std(lg):>13.4f} {K2[p]:>5} {K2[p]/(5**8/p):>11.3f}")
        sys.stdout.flush()
    b1=[r[2] for r in rows if r[1]==1]; b0=[r[2] for r in rows if r[1]==0]
    s1=[r[3] for r in rows if r[1]==1]; s0=[r[3] for r in rows if r[1]==0]
    k1=[r[4] for r in rows if r[1]==1]; k0=[r[4] for r in rows if r[1]==0]
    print(f"\n{'':>18}{'N_sp=1 (8 primes)':>22}{'N_sp=0 (15 primes)':>22}{'separates?':>12}")
    for nm,a,b in (("slack",b1,b0),("logprof skew",s1,s0),("K2/Gaussian",k1,k0)):
        print(f"{nm:>18}{np.mean(a):>10.4f} +- {np.std(a):<8.4f}"
              f"{np.mean(b):>10.4f} +- {np.std(b):<8.4f}"
              f"{str(min(a)>max(b) or max(a)<min(b)):>12}")
    print("\n  'separates' means the two value RANGES are disjoint -- the only clean signal.")
