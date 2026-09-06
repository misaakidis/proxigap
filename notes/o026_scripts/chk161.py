# Identity check for the layer theorem (§161): pierced(S,c) <=> R_S meets Z_j(c),
# with R_S = image of the pencil under psi -> (psi(Y^m W_S))_{m<=j}, Z_j(c) = {u : a.u = b.u = 0},
# (A_c,B_c) even/odd parts of the locator of c. Toy: conductor 16 (mu_16 in F_97), labels mu_8.
import itertools, random
p=97
# primitive 16th root of unity in F_97 (96 = 16*6)
g=[x for x in range(2,p) if pow(x,16,p)==1 and pow(x,8,p)!=1][0]
mu16=[pow(g,i,p) for i in range(16)]
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return c
def locator(pts):
    f=[1]
    for x in pts: f=polymul(f,[(-x)%p,1])
    return f
def evodd(f):
    A=f[0::2]; B=f[1::2]; return A,B
def dot(u,v): return sum(x*y for x,y in zip(u,v))%p
random.seed(1)
# pencil: two random functionals on F[Y]_{<=deg}
def check(j, nS, ntw):
    # pair labels: S subset of mu_8 = squares of mu_16 ; pair part W_S = prod (Y - s)
    mu8=sorted(set(pow(x,2,p) for x in mu16))
    m=3  # pair labels count
    D=m+j  # degree of even part W_S*A_c
    phi1=[random.randrange(p) for _ in range(D+1)]; phi2=[random.randrange(p) for _ in range(D+1)]
    def psi_eval(lam,f):  # lam=(l1,l2) functional l1*phi1+l2*phi2 applied to poly f (deg<=D)
        f=f+[0]*(D+1-len(f)); return (lam[0]*dot(phi1,f)+lam[1]*dot(phi2,f))%p
    bad=0; tot=0
    for S in itertools.combinations(mu8,m):
        W=locator(S)
        # R_S: rows (phi_i(Y^m W))_{m<=j}
        rows=[[psi_eval((1,0),[0]*mm+W) for mm in range(j+1)],[psi_eval((0,1),[0]*mm+W) for mm in range(j+1)]]
        # pair-free twists c of size 2j in mu16 avoiding the classes of S
        cand=[x for x in mu16 if pow(x,2,p) not in S]
        for c in itertools.combinations(cand,2*j):
            if len(set(pow(x,2,p) for x in c))<2*j: continue
            A,B=evodd(locator(c))
            # direct: exists (l1,l2)!=0 with psi(W A)=psi(W B)=0
            WA=polymul(W,A); WB=polymul(W,B)
            M=[[psi_eval((1,0),WA),psi_eval((0,1),WA)],[psi_eval((1,0),WB),psi_eval((0,1),WB)]]
            direct=(M[0][0]*M[1][1]-M[0][1]*M[1][0])%p==0
            # via layer form: exists u in span(rows)\0 with a.u=b.u=0
            a=A+[0]*(j+1-len(A)); b=B+[0]*(j+1-len(B))
            N=[[dot(a,rows[0]),dot(a,rows[1])],[dot(b,rows[0]),dot(b,rows[1])]]
            layer=(N[0][0]*N[1][1]-N[0][1]*N[1][0])%p==0
            tot+=1; bad+=(direct!=layer)
    return tot,bad
for j in (1,2):
    print("j=%d: pairs checked %d, mismatches %d"%((j,)+check(j,0,0)))
