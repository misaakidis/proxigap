"""Subtorus criterion.  For a configuration assembled from scaled patterns E = u (c_j P_j) (c_j free), e_k(E) = sum over compositions of
prod_j c_j^{alpha_j} e_{alpha_j}(P_j), and the minor D = e_a e_b - e_{a-d} e_{b+d} vanishes identically in the c_j iff for every exponent vector m
the palindromic polynomial F_m(y) = prod_j Q_{j,m_j}(y), Q_{j,mu}(y) = sum_alpha e_alpha(P_j) e_{mu-alpha}(P_j) y^alpha, has [y^a] F_m = [y^{a-d}] F_m.
Checks over F_p with the free scalars c_j NOT roots of unity (so the identity is tested on the subtorus, not on polygon points):
(1) the pairing assembly (patterns {1,-1}), (2) the mu_4-coset + two singles assembly, (3) a reflection assembly {+-e, x, e^2/x, x', e^2/x'} with
mu_4-cosets, for the true minor (a,b,d) = (2n, 2n-3, 4), and (4) the F_m criterion itself on a random assembly against direct evaluation."""
import random, itertools
def is_prime(n):
    if n%2==0: return False
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
p=2**60+1
while not (p%4==1 and is_prime(p)): p+=4
random.seed(7)
def esym(vals,k):
    e=[1]+[0]*k
    for v in vals:
        for j in range(k,0,-1): e[j]=(e[j]+e[j-1]*v)%p
    return e
def minor(vals,a,b,d):
    e=esym(vals,b+d+1); return (e[a]*e[b]-e[a-d]*e[b+d])%p
g=2
while pow(g,(p-1)//2,p)!=p-1: g+=1
i4=pow(g,(p-1)//4,p); assert pow(i4,2,p)==p-1
def coset(c): return [c, c*i4%p, (-c)%p, (-c*i4)%p]
# (1) pairing assembly, any n
for trial in range(50):
    k=random.randrange(3,20); cs=[random.randrange(2,p) for _ in range(k)]
    E=[x for c in cs for x in (c,(-c)%p)]; n=random.randrange(2,k)
    assert minor(E,2*n,2*n-3,4)==0
# (2) mu_4-cosets + two free singles
for trial in range(50):
    r=random.randrange(2,10); E=[x for _ in range(r) for x in coset(random.randrange(2,p))]+[random.randrange(2,p),random.randrange(2,p)]
    for n in range(2,2*r+1): assert minor(E,2*n,2*n-3,4)==0
# (3) reflection assembly, odd n
for trial in range(50):
    r=random.randrange(2,8); e=random.randrange(2,p); x=random.randrange(2,p); x2=random.randrange(2,p)
    E=[v for _ in range(r) for v in coset(random.randrange(2,p))]+[e,(-e)%p,x,e*e*pow(x,p-2,p)%p,x2,e*e*pow(x2,p-2,p)%p]
    for n in range(3,2*r+3,2): assert minor(E,2*n,2*n-3,4)==0
print("subtorus identities hold with free (non-torsion) scalars: pairing (50), mu_4-cosets + two singles (50, all n), reflection (50, odd n)")
# (4) the F_m criterion on a random assembly of patterns: compare coefficient extraction with direct evaluation
def Q(P,mu):
    e=esym(P,len(P)); return [ (e[al]*e[mu-al])%p if 0<=mu-al<=len(P) and al<=len(P) else 0 for al in range(mu+1)]
def polymul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B): C[i+j]=(C[i+j]+x*y)%p
    return C
for trial in range(20):
    pats=[[random.randrange(2,p) for _ in range(random.randrange(1,4))] for _ in range(3)]
    a,b,d=4,3,2; cs=[random.randrange(2,p) for _ in pats]
    E=[c*x%p for c,P in zip(cs,pats) for x in P]
    direct=minor(E,a,b,d)
    # sum over m of c^m ([y^a]F_m - [y^{a-d}]F_m)
    tot=0
    for m in itertools.product(*[range(2*len(P)+1) for P in pats]):
        if sum(m)!=a+b: continue
        F=[1]
        for P,mu in zip(pats,m): F=polymul(F,Q(P,mu))
        cm=1
        for c,mu in zip(cs,m): cm=cm*pow(c,mu,p)%p
        tot=(tot+cm*((F[a] if a<len(F) else 0)-(F[a-d] if a-d<len(F) else 0)))%p
    assert tot==direct
print("F_m criterion = direct minor on 20 random assemblies")
