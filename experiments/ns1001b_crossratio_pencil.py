"""NS1001 §10(b)–(c) — for a quadratic free-row pencil the certificate is a Möbius function of the cross-ratio product
rho_S = prod_{s in S} (z - s)/(z' - s), checked exactly at the horizon (runtime ~10 s).

Instance: n = 32, k = 16, a = 3 (= M+1), M = 2, t = 13 = 6*M + 1, defect D = {d0}, base labels S ⊆ mu_16 with |S| = 6, P = lift(S),
T = P ⊎ D.  Pencil: K_phi = q*F[Y]_{<=4} with q = (Y - z)(Y - z'), phi^{(i)}(f) = alpha_i f(z) + beta_i f(z'); the words C^{(i)} are
built from phi^{(i)} by O026 §123(b)/§140(a): F_i = C^{(i)} V_D vanishes at every window-relevant position off the free residue class
t + i_0 (i_0 = 1) and equals phi^{(i)}_j at t + i_0 - M j.
Claims checked:  (i) every T = lift(S) ⊎ D is pierced with rank exactly 1;  (ii) gamma_T = -(alpha_1 kappa rho + beta_1)/(alpha_2 kappa rho + beta_2)
with kappa = 1 (main family) and rho = rho_S;  (iii) #distinct certificates on the family = #distinct rho_S;  (iv) a collision rho_S = rho_S'
is a ternary multiplicative relation prod theta(s)^{eps_s} = 1 with eps = 1_S - 1_S'.  Two primes with 32 | p-1: p = 97 and p = 193.
"""
import itertools, random
random.seed(7)
n=32; k=16; a=3; M=2; t=n-k-a; hi=n-k; r=6; N=n//M; i0=1
def run(p):
    g=next(x for x in range(2,p) if pow(x,n,p)==1 and pow(x,n//2,p)!=1)
    mu=[pow(g,i,p) for i in range(n)]; mu16=[pow(g,2*i,p) for i in range(N)]
    def pmul(A,B):
        C=[0]*(len(A)+len(B)-1)
        for i,x in enumerate(A):
            if x:
                for j,y in enumerate(B): C[i+j]=(C[i+j]+x*y)%p
        return C
    def V(T):
        c=[1]
        for x in T: c=pmul(c,[(-x)%p,1])
        return c
    def win(C,T):
        P=pmul(C,V(T)); return [P[j] if j<len(P) else 0 for j in range(t,t+a)]
    def solve(rows,rhs):  # least one solution of rows*x = rhs over F_p (Gaussian elimination), rows: list of lists
        m=len(rows[0]); A=[row[:]+[b] for row,b in zip(rows,rhs)]; piv=[]; rr=0
        for col in range(m):
            pr=next((i for i in range(rr,len(A)) if A[i][col]),None)
            if pr is None: continue
            A[rr],A[pr]=A[pr],A[rr]; inv=pow(A[rr][col],p-2,p); A[rr]=[(v*inv)%p for v in A[rr]]
            for i in range(len(A)):
                if i!=rr and A[i][col]: f=A[i][col]; A[i]=[(u-f*v)%p for u,v in zip(A[i],A[rr])]
            piv.append(col); rr+=1
        for i in range(rr,len(A)): assert A[i][m]==0, "inconsistent"
        x=[0]*m
        for i,c in enumerate(piv): x[c]=A[i][m]
        return x
    d0=mu[5]; z,zp=random.sample([x for x in range(2,p) if x not in mu16],2)
    alpha=[random.randrange(1,p) for _ in range(2)]; beta=[random.randrange(1,p) for _ in range(2)]
    phi=[[(alpha[i]*pow(z,j,p)+beta[i]*pow(zp,j,p))%p for j in range(r+1)] for i in range(2)]
    # build C^{(i)}: unknown coefficients c_0..c_{hi-1}; F = C*(X - d0): F_m = c_{m-1} - d0*c_m
    def Fcoef(m):  # linear form in c: returns vector
        v=[0]*hi
        if 0<=m-1<hi: v[m-1]=(v[m-1]+1)%p
        if 0<=m<hi: v[m]=(v[m]-d0)%p
        return v
    words=[]
    for i in range(2):
        rows=[]; rhs=[]
        for ii in range(a):
            for j in range(r+1):
                m=t+ii-M*j
                if ii==i0: rows.append(Fcoef(m)); rhs.append(phi[i][j])
                else: rows.append(Fcoef(m)); rhs.append(0)
        words.append(solve(rows,rhs))
    C1,C2=words
    theta={s:((z-s)*pow((zp-s)%p,p-2,p))%p for s in mu16}
    certs={}; rhos={}; npier=0; ninf=[0]
    for S in itertools.combinations(mu16,r):
        P=[x for x in mu if pow(x,2,p) in S]; T=P+[d0]
        u,v=win(C1,T),win(C2,T)
        rank=0 if not any(u) and not any(v) else (1 if all((u[i]*v[j]-u[j]*v[i])%p==0 for i in range(a) for j in range(a)) else 2)
        assert rank==1, ("not rank 1", S)
        npier+=1
        rho=1
        for s in S: rho=(rho*theta[s])%p
        if not any(v):   # certificate at infinity: the Möbius denominator vanishes exactly there
            assert (alpha[1]*rho+beta[1])%p==0, ("pole mismatch", S); ninf[0]+=1; continue
        jj=next(i for i,x in enumerate(v) if x); gam=(-u[jj]*pow(v[jj],p-2,p))%p
        pred=(-(alpha[0]*rho+beta[0])*pow((alpha[1]*rho+beta[1])%p,p-2,p))%p
        assert gam==pred, ("Möbius formula fails", S)
        certs.setdefault(gam,[]).append(S); rhos.setdefault(rho,[]).append(S)
    assert len(certs)==len(rhos)
    # collisions are ternary multiplicative relations
    ncol=0
    for rho,Ss in rhos.items():
        for S,Sp in itertools.combinations(Ss,2):
            eps={s:(1 if s in S else 0)-(1 if s in Sp else 0) for s in mu16}
            prod=1
            for s in mu16: prod=(prod*pow(theta[s],eps[s]%(p-1),p))%p
            assert prod==1; ncol+=1
    print(f"p={p}: family C(16,6)={npier} sets all pierced with rank 1; gamma = Möbius(rho_S) on every set; distinct finite certificates {len(certs)} = distinct rho_S (plus {ninf[0]} at infinity, all with alpha_2 rho + beta_2 = 0); collisions {ncol} (each a ternary relation)")
for p in (97,193): run(p)
print("NS1001 §10(b)–(c) hold at n = 32")
