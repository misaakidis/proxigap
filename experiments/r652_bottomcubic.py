# THE BOTTOM CUBIC: on mu_4, p1 = p+qi, p2 = r, p3 = p-qi and
#   6 e3 = (p+qi)^3 - 3r(p+qi) + 2(p-qi).
# Branch classification of e3 = 0:
#   (a) p = q = 0 (any r); (b) p = 0, q^2 = -3r-2; (c) q = 0, p^2 = 3r-2;
#   (d) p^2 = q^2 = 1, r = 0.
from itertools import combinations, product
import random
# (1) verify the closed form + branches on random mu_4 multisets
random.seed(3)
for _ in range(3000):
    ns=[random.randint(0,6) for _ in range(4)]  # n1, ni, n-1, n-i
    pts=[1]*ns[0]+[1j]*ns[1]+[-1]*ns[2]+[-1j]*ns[3]
    n=len(pts)
    if n<3: continue
    e3=0
    for T in combinations(range(n),3):
        e3+=pts[T[0]]*pts[T[1]]*pts[T[2]]
    p=ns[0]-ns[2]; q=ns[1]-ns[3]; r=(ns[0]+ns[2])-(ns[1]+ns[3])
    form=((p+1j*q)**3-3*r*(p+1j*q)+2*(p-1j*q))/6
    assert abs(e3-form)<1e-9
    onv=(p==0 and q==0) or (p==0 and q*q==-3*r-2) or (q==0 and p*p==3*r-2) or (p*p==1 and q*q==1 and r==0)
    assert (abs(e3)<1e-9)==onv,(ns,p,q,r,e3)
print("(1) bottom cubic closed form + branch classification: 3000/3000")

# (2) flat corner (mu_2 coefficients): 6e3 = p(p^2-3n+2): zeros <=> p(chi) in {0, +-sqrt(3n-2)}.
#     Verify on the kappa=4 flat exact zero S={1,2,4,6,8,9}, minus on point 1:
S=[1,2,4,6,8,9]; eps={1:-1,2:1,4:1,6:1,8:1,9:1}
n=len(S)
amp2=3*n-2
specs=[]
for chi in range(16):
    pchi=sum(eps[s]*(-1)**bin(chi&s).count('1') for s in S)
    specs.append(pchi)
print(f"(2) flat example Walsh spectrum: {sorted(specs)}; amplitude law {{0, +-{int(amp2**.5)}}}:",
      set(abs(v) for v in specs)<= {0,int(amp2**.5)},
      "; Parseval check:", sum(v*v for v in specs)==16*n)

# (3) Gaussian corner survivors: confirm NOT all characters on the variety (rigidity's witness)
#     model: coefficients c(g) in {0,+-1,+-i} at sites g in (Z/2)^3, two slots per site.
#     take a random mu_4-signed pattern and show the on-variety character count < 8 typically;
#     and exhaustively: for ALL patterns with n<=6 points on (Z/2)^2 (order-16 toy: m=2, 4 chars),
#     check whether any nonempty pattern puts ALL 4 characters on the variety (mini-rigidity test).
def onvariety(p,q,r):
    return (p==0 and q==0) or (p==0 and q*q==-3*r-2) or (q==0 and p*p==3*r-2) or (p*p==1 and q*q==1 and r==0)
m=2; sites=1<<m
allzero=0; total=0
vals=[0,1,-1,2,-2]  # slot pair (P,Q) each in {0,+-1}: encode combined
found=None
for P in product([0,1,-1],repeat=sites):
    for Q in product([0,1,-1],repeat=sites):
        npts=sum(1 for v in P if v)+sum(1 for v in Q if v)
        if npts<3: continue
        total+=1
        ok=True
        for chi in range(1<<m):
            sgn=[(-1)**bin(chi&g).count('1') for g in range(sites)]
            p=sum(P[g]*sgn[g] for g in range(sites))
            q=sum(Q[g]*sgn[g] for g in range(sites))
            r=sum((abs(P[g])-abs(Q[g]))*sgn[g] for g in range(sites))
            if not onvariety(p,q,r): ok=False; break
        if ok:
            allzero+=1
            if found is None: found=(P,Q)
print(f"(3) Gaussian mini-model m=2 (order 16): patterns with ALL characters on the variety: {allzero}/{total}"
      +(f"  e.g. P={found[0]} Q={found[1]}" if found else "  -- MINI-RIGID"))
