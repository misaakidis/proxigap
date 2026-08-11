import itertools, math, random
from fractions import Fraction
random.seed(3)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=list(itertools.product((-1,0,1),repeat=8))
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=[Fraction(c) for c in v]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        r=[0]*(2*mm)
        for i,ai in enumerate(cur):
            if ai:
                for j,bj in enumerate(neg):
                    if bj: r[i+j]+=ai*bj
        pr=[r[i]-r[i+mm] for i in range(mm)]
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def solve_dressing(v,x):
    # solve a (*) v = x in Q[t]/(t^16+1): 16x16 negacyclic system, exact fractions
    # column j of C = coefficients of t^j * v
    C=[[Fraction(0)]*m for _ in range(m)]
    col=v[:]
    for j in range(m):
        for i in range(m): C[i][j]=Fraction(col[i])
        col=[-col[-1]]+col[:-1]      # multiply by t (negacyclic)
    b=[Fraction(c) for c in x]
    # gaussian elimination
    A=[row[:]+[b[i]] for i,row in enumerate(C)]
    for c0 in range(m):
        piv=next(r for r in range(c0,m) if A[r][c0]!=0)
        A[c0],A[piv]=A[piv],A[c0]
        pv=A[c0][c0]
        A[c0]=[e/pv for e in A[c0]]
        for r in range(m):
            if r!=c0 and A[r][c0]!=0:
                f=A[r][c0]
                A[r]=[e-f*A[c0][k] for k,e in enumerate(A[r])]
    a=[A[r][m] for r in range(m)]
    from math import lcm
    den=1
    for q in a: den=lcm(den,q.denominator)
    return a,den
def find_accidents(p,om,cap=10):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H:
        r=sum(h[i]*pw[i] for i in range(8))%p
        A.setdefault(r,[]).append(h)
    out=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        if r in A:
            for g in A[r]:
                v=list(g)+list(h)
                if any(v):
                    out.append(v)
                    if len(out)>=cap: return out
    return out
print("THE RIGIDITY TEST at u=32: x = a (*) v -- is the dressing a p-free?")
print(f"{'p':>7} {'w(v)':>5} {'N(v)/p cofactor':>16} {'pairs':>6} {'p-free denom (accidents)':>25} {'p in denom (random)':>20}")
tot_acc=0;acc_pfree=0;tot_rnd=0;rnd_p=0
for p in [x for x in range(20000,60000) if (x-1)%u==0 and isp(x)][::9][:8]:
    for g in range(2,p):
        c0=pow(g,(p-1)//u,p)
        if c0!=1 and pow(c0,u//2,p)!=1: om=c0; break
    accs=find_accidents(p,om,cap=8)
    if len(accs)<2: continue
    accs.sort(key=lambda v:sum(map(abs,v)))
    v=accs[0]; wv=sum(map(abs,v))
    Nv=abs(tower_norm(v)); cof=Nv//p if Nv%p==0 else -1
    napc=0;nap=0
    for x in accs[1:6]:
        a,den=solve_dressing(v,x)
        tot_acc+=1; pf=(den%p!=0); acc_pfree+=pf; napc+=pf; nap+=1
    nr=0;nrp=0
    for _ in range(4):
        x=[0]*m
        for j in random.sample(range(m),random.randint(3,8)): x[j]=random.choice((1,-1))
        a,den=solve_dressing(v,x)
        tot_rnd+=1; hp=(den%p==0); rnd_p+=hp; nrp+=hp; nr+=1
    print(f"{p:>7} {wv:>5} {cof:>16} {nap:>6} {napc}/{nap:>24} {nrp}/{nr:>19}")
print(f"\nTOTALS: accident dressings with p-FREE denominator: {acc_pfree}/{tot_acc}")
print(f"        random ternary with p IN denominator:        {rnd_p}/{tot_rnd}")
print("prediction: 100% / 100% -- one accident crystallizes the lattice; all others are p-free dressings")
