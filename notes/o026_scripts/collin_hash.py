# Collinearity maxima of J(c) for pair-free 4-subsets c of mu_N in F_p (p = 1 mod N), by hashing the line (u,v):
#   line through J(c1),J(c2):  u*e1 - v*e3 = e1*e4 - e2*e3  (for c1 and c2) -> solve (u,v).
# Also reports the max fibre of the beta=0 invariant I(c) = e2 e3/e1 - e4 (lines containing the mu_4 orbit).
import itertools, sys, random
from collections import defaultdict, Counter
N=int(sys.argv[1]); p=int(sys.argv[2]) if len(sys.argv)>2 else None
if p is None:
    # find a ~61-bit prime p = 1 mod N
    import sympy
    p=sympy.nextprime(random.randrange(2**60,2**61)); 
    while (p-1)%N: p=sympy.nextprime(p)
H=N//2
g=None
for x in range(2,10**6):
    if pow(x,N,p)==1 and pow(x,H,p)!=1: g=x; break
g=pow(random.randrange(2,p-1),(p-1)//N,p)
while pow(g,H,p)==1: g=pow(random.randrange(2,p-1),(p-1)//N,p)
mu=[pow(g,a,p) for a in range(N)]
inv=lambda x: pow(x,p-2,p)
cs=[c for c in itertools.combinations(range(N),4) if all((a+H)%N not in c for a in c)]
E={}
for c in cs:
    e1=e2=e3=0; e4=1
    xs=[mu[a] for a in c]
    e1=sum(xs)%p; e2=sum(xs[i]*xs[j] for i in range(4) for j in range(i+1,4))%p
    e3=sum(xs[i]*xs[j]*xs[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4))%p
    e4=xs[0]*xs[1]*xs[2]*xs[3]%p
    E[c]=(e1,e2,e3,e4)
print("N=%d p=%d #pair-free 4-sets=%d"%(N,p,len(cs)))
# beta=0 invariant fibres
I=Counter()
for c in cs:
    e1,e2,e3,e4=E[c]; I[(e2*e3*inv(e1)-e4)%p]+=1
top=I.most_common(3); print("beta=0 lines: max fibre of I(c)=e2e3/e1-e4:",[t[1] for t in top],"(mu_4 orbit gives 4 sets = 2 projective points)")
# general lines: for reps c1 with 0 in c1, hash (u,v) over all c2
reps=[c for c in cs if c[0]==0]
best=0; bestex=None; hist=Counter()
def rhs(c):
    e1,e2,e3,e4=E[c]; return (e1*e4-e2*e3)%p
for c1 in reps:
    a1,b1,r1=E[c1][0],(-E[c1][2])%p,rhs(c1)
    D=defaultdict(list)
    for c2 in cs:
        if c2==c1: continue
        a2,b2,r2=E[c2][0],(-E[c2][2])%p,rhs(c2)
        det=(a1*b2-a2*b1)%p
        if det==0:
            # J(c1),J(c2) have proportional (e1,e3): line not determined by this system -> handle by full cross product
            key=('deg', (b1*r2-b2*r1)%p==0 and (a1*r2-a2*r1)%p==0)
            # if both zero: J(c2) proportional to J(c1) (same projective point)
            if key[1]: key=('same',)
            else:
                # line is x*(...)... use cross product normalized
                J1=(a1,b1,r1); J2=(a2,b2,r2)
                n=((J1[1]*J2[2]-J1[2]*J2[1])%p,(J1[2]*J2[0]-J1[0]*J2[2])%p,(J1[0]*J2[1]-J1[1]*J2[0])%p)
                for k in range(3):
                    if n[k]: s=inv(n[k]); n=tuple(x*s%p for x in n); break
                key=n
        else:
            di=inv(det); u=(r1*b2-r2*b1)*di%p; v=(a1*r2-a2*r1)*di%p; key=(u,v)
        D[key].append(c2)
    for k,L in D.items():
        if k==('same',): continue
        m=1+len(L); hist[m]+=1
        if m>best: best=m; bestex=(c1,L[:8])
print("general lines: max number of 4-sets on a line = %d (sets, counting c and -c separately)"%best)
print("example:",bestex)
print("histogram of (sets per line) over lines through reps:",sorted(hist.items())[-6:])
