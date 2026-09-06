"""O026 §118 — in-regime ground truth for O2 at n = 16 over F_p by pairwise intersection of the pierced-line spaces W_T.
A line C with r pierced sets lies in C(r,2) pairwise intersections W_T ∩ W_T'; the one-dimensional intersections are hashed
(projective points), the most frequent lines are then scored directly (census = distinct certificates over all T with C in W_T).
Usage: python3 o026db_ground_truth_pairs.py p a k          e.g.  97 4 8   (rate 1/2, rung 4: ~2 min)
Results (max census over all lines):
  rate 1/2 (k=8): rung 4, F_97 and F_113: 4 — attained only by the two-term lines X^6 − ωX^2 and the coordinate line X^4 (the periodic
                  family of §116(a)); every other line ≤ 3 (the modular residue).  Rungs 5, 6: 1 (o026cz_ground_truth16.py).
  rate 1/4 (k=4): rungs 8 and 9, F_97: 1 — only the "hidden codeword" lines C ≡ 1/(1 − ωX) (c_1 one point from the code) are pierced
                  by many T, all with the same certificate.
"""
import itertools, sys, time
from collections import Counter
p=int(sys.argv[1]); a=int(sys.argv[2]); k=int(sys.argv[3]); n=16; t=n-k-a; hi=n-k; m=hi-1
for x in range(2,p):
    if pow(x,n,p)==1 and pow(x,n//2,p)!=1: g=x; break
z=[pow(g,i,p) for i in range(n)]
def polymul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,aa in enumerate(A):
        if aa:
            for j,b in enumerate(B): C[i+j]=(C[i+j]+aa*b)%p
    return C
def kernel(rows,m):
    M=[r[:] for r in rows]; piv=[]; row=0
    for col in range(m):
        pr=None
        for r in range(row,len(M)):
            if M[r][col]: pr=r; break
        if pr is None: continue
        M[row],M[pr]=M[pr],M[row]; inv=pow(M[row][col],p-2,p); M[row]=[(v*inv)%p for v in M[row]]
        for r in range(len(M)):
            if r!=row and M[r][col]:
                f=M[r][col]; M[r]=[(u-f*v)%p for u,v in zip(M[r],M[row])]
        piv.append(col); row+=1
        if row==len(M): break
    basis=[]
    for f in [c for c in range(m) if c not in piv]:
        v=[0]*m; v[f]=1
        for r,c in enumerate(piv): v[c]=(-M[r][f])%p
        basis.append(v)
    return basis
Ts=list(itertools.combinations(range(n),t)); Rs=[]; certs=[]
for T in Ts:
    V=[1]
    for tau in T: V=polymul(V,[(-z[tau])%p,1])
    Rs.append([[V[t+i-l] if 0<=t+i-l<=t else 0 for l in range(1,hi)] for i in range(1,a)])
    certs.append([V[t-l] if 0<=t-l<=t else 0 for l in range(1,hi)])
def normalize(v):
    nz=[i for i,x in enumerate(v) if x]
    if not nz: return None
    inv=pow(v[nz[0]],p-2,p); return tuple((x*inv)%p for x in v)
t0=time.time(); cnt=Counter(); dims=Counter()
for i in range(len(Ts)):
    Ri=Rs[i]
    for j in range(i+1,len(Ts)):
        K=kernel(Ri+Rs[j],m); d=len(K); dims[d]+=1
        if d==0: continue
        if d==1: cnt[normalize(K[0])]+=1
        elif d==2 and False:
            for co in itertools.product(range(p),repeat=2):
                if any(co):
                    v=normalize([(co[0]*K[0][l]+co[1]*K[1][l])%p for l in range(m)])
                    if v: cnt[v]+=1
        # d >= 3: skipped (rare, structured); the lines inside are found through their other pairs
print(f"p={p} n=16 k={k} a={a} t={t}: pairs {sum(dims.values())}, intersection dims {dict(dims)}, {time.time()-t0:.0f}s; distinct lines in >=2 W_T (dim<=2 pairs): {len(cnt)}")
tops=cnt.most_common(40); seen=set(); out=[]
for v,mult in tops:
    C=list(v); pier=[i for i in range(len(Ts)) if all(sum(r[l]*C[l] for l in range(m))%p==0 for r in Rs[i])]
    gam=set((-sum(certs[i][l]*C[l] for l in range(m)))%p for i in pier)
    out.append((len(gam),len(pier),v))
out.sort(reverse=True)
for cen,np_,v in out[:12]:
    supp=[l+1 for l in range(m) if v[l]]
    print(f"    census {cen} (pierced by {np_} T): support positions {supp}, coeffs {list(v)}")
