r"""NS1001 §14 — (b) the transport identity and the null-superset lemma; (d) the syzygy criterion for realizability. Runtime ~30 s.
(b)  For (k+1)-sets U and U' = (U \ C) ∪ C' (|C| = |C'| = m):  Q_{U'} = (V_C · Q_U) div V_{C'},  Q_U := f div V_U.
     For a null set N ⊇ U (both words codewords on N) and any (k+1)-subset U ⊆ N:  Q^i_U = V_{N\U} · Q^i_N, hence R_U = R_N.
     Checked at n = 16, p = 97, k = 8 on random words and on a pencil made jointly close on a chosen (k+3)-set N.
(d)  For a family F of t-sets with prescribed certificates (gamma_T): a pencil (C1, C2) with C1 + gamma_T C2 ⊥ V_T F[X]_{<a} for all T
     exists iff rank [R | Gamma R] < 2 hi, iff the syzygy space K = {(Lambda_T) : sum_T V_T Lambda_T = 0, deg Lambda_T < a} satisfies
     dim {lambda in K : lambda Gamma in K} > a|F| - 2 hi  (Gamma-stable syzygies in excess).  Checked at n = 8, (k,a) = (4,2): the periodic
     family (4 antipodal pairs) with ratio-of-linear-forms certificates is realizable and the criterion agrees; with generic distinct
     certificates it is not, and the criterion agrees; random families of 3 and 5 sets likewise.
"""
import itertools, random
random.seed(11)
def make(p,n):
    g=next(x for x in range(2,p) if pow(x,n,p)==1 and pow(x,n//2,p)!=1); L=[pow(g,i,p) for i in range(n)]
    def pmul(A,B):
        C=[0]*(len(A)+len(B)-1)
        for i,a in enumerate(A):
            if a:
                for j,b in enumerate(B): C[i+j]=(C[i+j]+a*b)%p
        return C
    def pdivmod(A,B):
        A=A[:]; q=[0]*max(1,len(A)-len(B)+1)
        for i in range(len(A)-len(B),-1,-1):
            c=A[i+len(B)-1]%p
            if c:
                q[i]=c
                for j,b in enumerate(B): A[i+j]=(A[i+j]-c*b)%p
        return q,A[:len(B)-1]
    def V(T):
        c=[1]
        for x in T: c=pmul(c,[(-x)%p,1])
        return c
    def trim(A):
        A=[x%p for x in A]
        while len(A)>1 and A[-1]==0: A.pop()
        return A
    return L,pmul,pdivmod,V,trim
def rank_mod(rows,p):
    M=[r[:] for r in rows]; rk=0; ncol=len(M[0]) if M else 0
    for col in range(ncol):
        pr=next((i for i in range(rk,len(M)) if M[i][col]%p),None)
        if pr is None: continue
        M[rk],M[pr]=M[pr],M[rk]; inv=pow(M[rk][col],p-2,p); M[rk]=[(v*inv)%p for v in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][col]%p: f=M[i][col]; M[i]=[(u-f*v)%p for u,v in zip(M[i],M[rk])]
        rk+=1
        if rk==len(M): break
    return rk
# ---------- (b) transport and null supersets at n = 16 ----------
p=97; n=16; k=8
L,pmul,pdivmod,V,trim=make(p,n)
for trial in range(20):
    f=[random.randrange(p) for _ in range(n)]
    U=random.sample(L,k+1); m=random.randint(1,3); C=random.sample(U,m); Cp=random.sample([x for x in L if x not in U],m)
    Up=[x for x in U if x not in C]+Cp
    QU,_=pdivmod(f,V(U)); QUp,_=pdivmod(f,V(Up))
    lhs=trim(QUp); rhs,_=pdivmod(pmul(V(C),QU),V(Cp)); rhs=trim(rhs)
    assert lhs==rhs, "transport identity fails"
print("(b) transport identity Q_{U'} = (V_C Q_U) div V_{C'} holds (20 random instances, m = 1..3)")
# null superset: build f1, f2 that are codewords (deg < k) on a chosen (k+3)-set N: f_i = g_i + V_N * h_i
for trial in range(5):
    N=random.sample(L,k+3); VN=V(N)
    fs=[]
    for i in range(2):
        g=[random.randrange(p) for _ in range(k)]; h=[random.randrange(p) for _ in range(n-len(VN)+1)]
        f=trim([(a+b)%p for a,b in itertools.zip_longest(g,pmul(VN,h),fillvalue=0)]); fs.append(f)
    QN=[pdivmod(f,VN)[0] for f in fs]
    for U in itertools.combinations(N,k+1):
        rest=[x for x in N if x not in U]
        for i in range(2):
            QU,_=pdivmod(fs[i],V(list(U))); assert trim(QU)==trim(pmul(V(rest),QN[i])), "null-superset lemma fails"
print("(b) null-superset lemma Q_U = V_{N\\U} Q_N (hence R_U = R_N) holds on all (k+1)-subsets of 5 random null (k+3)-sets")
# ---------- (d) syzygy criterion at n = 8 ----------
p=17; n=8; k=4; a=2; t=2; hi=4
L,pmul,pdivmod,V,trim=make(p,n)
def realizable_direct(F,gam):
    # unknowns C1,C2 in F^hi; equations <C1 + gam_T C2, V_T X^j> = 0 i.e. window rows; return True iff a NONZERO solution exists
    rows=[]
    for T,gT in zip(F,gam):
        v=V(T)
        for i in range(a):
            r=[v[t+i-mm] if 0<=t+i-mm<=t else 0 for mm in range(hi)]
            rows.append(r+[(gT*x)%p for x in r])
    return rank_mod(rows,p)<2*hi
def realizable_syzygy(F,gam):
    # R: rows = vectors V_T X^j in F[X]_{<hi}; K = left kernel; count Gamma-stable syzygies
    vecs=[]
    for T in F:
        v=V(T)
        for j in range(a):
            w=[0]*hi
            for u,c in enumerate(v):
                if u+j<hi: w[u+j]=c
            vecs.append(w)
    m=len(vecs)
    # left kernel: lambda with sum lambda_r vecs_r = 0 -> solve transpose system; get basis via nullspace of transpose
    # nullspace of the (hi x m) matrix M = vecs^T
    Mt=[[vecs[r][c] for r in range(m)] for c in range(hi)]
    # gaussian elimination to nullspace
    A=[row[:] for row in Mt]; piv=[]; rk=0
    for col in range(m):
        pr=next((i for i in range(rk,len(A)) if A[i][col]%p),None)
        if pr is None: continue
        A[rk],A[pr]=A[pr],A[rk]; inv=pow(A[rk][col],p-2,p); A[rk]=[(v*inv)%p for v in A[rk]]
        for i in range(len(A)):
            if i!=rk and A[i][col]%p: f=A[i][col]; A[i]=[(u-f*v)%p for u,v in zip(A[i],A[rk])]
        piv.append(col); rk+=1
    free=[c for c in range(m) if c not in piv]; K=[]
    for fcol in free:
        lam=[0]*m; lam[fcol]=1
        for r,c in enumerate(piv): lam[c]=(-A[r][fcol])%p
        K.append(lam)
    dimK=len(K); assert dimK==m-rk
    # Gamma-stable: lambda in K with lambda*Gamma in K, i.e. (lambda*Gamma)*vecs = 0
    Gam=[]
    for T,gT in zip(F,gam): Gam+= [gT]*a
    # solve for coefficients mu (over K basis) with sum_r (sum_s mu_s K_s[r]) Gam[r] vecs[r] = 0 : hi equations in dimK unknowns
    rows=[[sum(K[s][r]*Gam[r]*vecs[r][c] for r in range(m))%p for s in range(dimK)] for c in range(hi)]
    rk2=rank_mod(rows,p) if dimK else 0
    stable=dimK-rk2
    return stable>a*len(F)-2*hi, stable, a*len(F)-2*hi
# periodic family: the 4 antipodal pairs {x, -x}; base locator W = Y - y with y = x^2; ratio-of-linear-forms certificates
pairs=[]; ys=[]
for x in L:
    if (-x)%p in L and x<(-x)%p: pairs.append([x,(-x)%p]); ys.append((x*x)%p)
while True:
    l1=[random.randrange(p) for _ in range(2)]; l2=[random.randrange(p) for _ in range(2)]
    if all((l2[0]+l2[1]*y)%p for y in ys) and all((l1[0]+l1[1]*y)%p for y in ys): break   # no certificate at 0 or infinity
gam_ratio=[(-(l1[0]+l1[1]*y)*pow((l2[0]+l2[1]*y)%p,p-2,p))%p for y in ys]
assert len(set(gam_ratio))==4
gam_generic=random.sample(range(1,p),4)
for label,gam in (("periodic, ratio-of-linear-forms certificates",gam_ratio),("periodic, generic distinct certificates",gam_generic)):
    d=realizable_direct(pairs,gam); s,st,thr=realizable_syzygy(pairs,gam)
    assert d==s, (label,d,s); print(f"(d) {label}: realizable={d}; Gamma-stable syzygies {st} vs threshold a|F|-2hi = {thr}")
    if "ratio" in label: assert d, "the free-row (odd-word) pencil must realize the periodic family with Möbius certificates"
    else: assert not d, "generic distinct certificates on the periodic family must not be realizable"

for size in (3,5):
    F=[list(T) for T in random.sample(list(itertools.combinations(L,t)),size)]; gam=random.sample(range(1,p),size)
    d=realizable_direct(F,gam); s,st,thr=realizable_syzygy(F,gam); assert d==s
    print(f"(d) random family of {size} sets, distinct certificates: realizable={d}; stable syzygies {st} vs threshold {thr}")
print("NS1001 §14(b),(d) hold")
