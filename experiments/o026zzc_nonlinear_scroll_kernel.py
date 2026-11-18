"""[T] Checks for the [P] nonlinear kernel theorem, round note section 253.
For N even, 3 not dividing N, build two degree-(N-1) equations from four
moments. Their common zero set is the rational normal cubic plus the chords
joining roots of an arbitrary squarefree degree-N domain polynomial.
Exact projective censuses: (N,p,zeros)=(4,5,30),(8,17,466),(16,17,1938).
Also check the Boolean support fold on all 256 masks at N=8 and the
whole-scroll norm/content identity at D=5,t=3, beyond unique decoding.
Stdlib only; runtime approximately three seconds. The prize is not proved.
"""
from itertools import combinations,product
from random import Random
from math import comb
from time import perf_counter

def add(a,b,p):
    return [((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(max(len(a),len(b)))]
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):c[i+j]=(c[i+j]+u*v)%p
    return c
def scale(a,k,p):return [v*k%p for v in a]
def domain_poly(xs,p):
    Z=[1]
    for x in xs:Z=mul(Z,[-x%p,1],p)
    return Z

def kernel(s,Z,p):
    N=len(Z)-1;assert N%6 in (2,4) and p>N
    r=(N+1)//3 if N%6==2 else (N-1)//3
    assert r%2==1 and 3*r<p
    a,b,c,d=s
    h0=(a*c-b*b)%p;h1=(a*d-b*c)%p;h2=(b*d-c*c)%p
    disc=(h1*h1-4*h0*h2)%p
    f=[a,3*b%p,3*c%p,d];h=[h0,h1,h2];h3=mul(mul(h,h,p),h,p)
    older=[2];old=f
    for j in range(2,r+1):
        new=add(scale(mul(f,old,p),disc if j%2==0 else 1,p),scale(mul(h3,older,p),-1,p),p)
        older,old=old,new
    G=old
    P=[G[j]*pow(comb(3*r,j),-1,p)%p for j in range(3*r+1)]
    if N%6==2:
        K0=sum(Z[j]*P[j] for j in range(N+1))%p
        K1=sum(Z[j]*P[j+1] for j in range(N+1))%p
    else:
        K0=(h0*sum(Z[j]*P[j] for j in range(N))+Z[N]*(h1*P[N-1]-h2*P[N-2]))%p
        K1=(Z[0]*(h1*P[0]-h0*P[1])+h2*sum(Z[j]*P[j-1] for j in range(1,N+1)))%p
    return (K0,K1)

def ev(Z,x,p):return sum(c*pow(x,j,p) for j,c in enumerate(Z))%p

def pole_check(N,p,Z,u,v,x,y):
    s=[(u*pow(x,j,p)+v*pow(y,j,p))%p for j in range(4)]
    r=(N+1)//3 if N%6==2 else (N-1)//3;m=(r-1)//2
    disc=u*u*v*v*pow(x-y,6,p)%p
    W=pow(disc,m,p)
    a=pow(u,r,p)*ev(Z,x,p)%p;b=pow(v,r,p)*ev(Z,y,p)%p
    if N%6==2:expected=(W*(a+b)%p,W*(x*a+y*b)%p)
    else:
        W=W*u*v*(x-y)**2%p
        expected=(W*(a+b)%p,W*(y*a+x*b)%p)
    assert kernel(s,Z,p)==expected

def normalize(s,p):
    k=next(i for i,v in enumerate(s) if v%p);iv=pow(s[k],-1,p)
    return tuple(v*iv%p for v in s)

def census(xs,p):
    N=len(xs);Z=domain_poly(xs,p)
    cubic={tuple(pow(x,j,p) for j in range(4)) for x in range(p)}|{(0,0,0,1)}
    expected=set(cubic)
    for x,y in combinations(xs,2):
        hx=[pow(x,j,p) for j in range(4)];hy=[pow(y,j,p) for j in range(4)]
        for t in range(p):expected.add(normalize([(a+t*b)%p for a,b in zip(hx,hy)],p))
        expected.add(tuple(hy))
    actual=set();total=0
    for pivot in range(4):
        for tail in product(range(p),repeat=3-pivot):
            s=(0,)*pivot+(1,)+tail;total+=1
            if kernel(s,Z,p)==(0,0):actual.add(s)
    assert actual==expected,(N,p,len(actual),len(expected),list(actual-expected)[:1])
    assert len(actual)==comb(N,2)*(p-1)+p+1
    print('complete projective census N,p,total,zeros',N,p,total,len(actual),flush=True)

rng=Random(2);start=perf_counter()
for N,p in [(4,5),(8,17),(10,11),(14,29),(16,17),(32,97),(64,193)]:
    xs=rng.sample(range(p),N);Z=domain_poly(xs,p)
    for _ in range(20):pole_check(N,p,Z,*(rng.randrange(p) for _ in range(4)))
    # All finite tangent points tested: no non-curve tangent is in the common zero set.
    for x in range(p):
        for _ in range(2):
            a=rng.randrange(p);b=rng.randrange(1,p)
            s=[(a*pow(x,j,p)+(b*j*pow(x,j-1,p) if j else 0))%p for j in range(4)]
            K0,K1=kernel(s,Z,p)
            r=(N+1)//3 if N%6==2 else (N-1)//3
            dz=sum(j*Z[j]*pow(x,j-1,p) for j in range(1,N+1))%p
            sign=1 if N%6==2 else -1
            assert K0==sign*pow(b,N-2,p)*(r*a*ev(Z,x,p)+b*dz)%p
            assert (K1-x*K0)%p==pow(b,N-1,p)*ev(Z,x,p)%p
            assert (K0,K1)!=(0,0)
    for _ in range(20):
        x=rng.randrange(p);u=rng.randrange(1,p);v=rng.randrange(1,p)
        s=[u*pow(x,j,p)%p for j in range(4)];s[3]=(s[3]+v)%p
        assert kernel(s,Z,p)!=(0,0)
    for b in range(1,p):
        a=rng.randrange(p)
        assert kernel([0,0,b,a],Z,p)[0]==Z[N]*pow(b,N-1,p)%p
    print('pole, tangent and infinity checks N,p',N,p,flush=True)
for xs,p in [([1,2,3,4],5),([pow(2,i,17) for i in range(8)],17),(list(range(1,17)),17)]:census(xs,p)

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def remainder(a,b,p):
    a=trim(a[:]);b=trim(b[:]);assert b!=[0]
    while a!=[0] and len(a)>=len(b):
        j=len(a)-len(b);v=a[-1]*pow(b[-1],-1,p)%p
        for i,x in enumerate(b):a[i+j]=(a[i+j]-v*x)%p
        trim(a)
    return a

def gcd(a,b,p):
    a=trim(a[:]);b=trim(b[:])
    while b!=[0]:a,b=b,remainder(a,b,p)
    return scale(a,pow(a[-1],-1,p),p) if a!=[0] else a

# AIR for the support indicator, not for the received alphabet.
p=17;xs=[pow(2,i,p) for i in range(8)];inv2=pow(2,-1,p)
for mask in product((0,1),repeat=8):
    occupancy=0
    for i in range(4):
        x=xs[i];y=x*x%p;hp,hm=mask[i],mask[i+4]
        A=(hp+hm)*inv2%p;B=(hp-hm)*pow(2*x,-1,p)%p
        assert (A*A+y*B*B-A)%p==0
        assert B*(2*A-1)%p==0
        assert (A+x*B)%p==hp and (A-x*B)%p==hm
        occupancy+=(2*A)%p
    assert occupancy==sum(mask)
print('all 256 support masks satisfy exact AIR/fold equations',flush=True)

# Norm = product_T (ell_T,0(z) + Y ell_T,1(z)); content in Y is
# product of the gcds of the two linear polynomials at each support.
N=8;D=5;t=3
for trial in range(10):
    a=[rng.randrange(p) for _ in range(D)]
    b=[rng.randrange(p) for _ in range(D)]
    if trial>=8:
        # Include the identically zero norm: a support common to the pencil.
        a=[sum(pow(x,j,p) for x in xs[:t])%p for j in range(D)]
        b=[sum((i+2)*pow(x,j,p) for i,x in enumerate(xs[:t]))%p for j in range(D)]
    norm=[[1]];expected=[1];bad=set();vertex=False
    for T in combinations(xs,t):
        loc=domain_poly(T,p)
        ell=[[sum(loc[i]*s[i+j] for i in range(t+1))%p for s in (a,b)] for j in range(2)]
        factor=gcd(*ell,p)
        if factor==[0]:vertex=True
        expected=mul(expected,factor,p)
        for z in range(p):
            if all(ev(L,z,p)==0 for L in ell):bad.add(z)
        new=[[0] for _ in range(len(norm)+1)]
        for i,coef in enumerate(norm):
            new[i]=add(new[i],mul(coef,ell[0],p),p)
            new[i+1]=add(new[i+1],mul(coef,ell[1],p),p)
        norm=new
    content=[0]
    for coef in norm:content=gcd(content,coef,p)
    assert trim(expected)==content
    assert {z for z in range(p) if ev(content,z,p)==0}==bad
    assert (content==[0])==vertex
print('ten whole-scroll norm/content identities, including vertices, passed',flush=True)
print('All nonlinear-kernel checks passed; seconds',perf_counter()-start)
