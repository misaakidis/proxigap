"""O026 §116(c) — GROUND TRUTH for O2 at a toy instance: n = 16, k = 8 (rate 1/2), field F_p with mu_16 <= F_p^x, rungs a = 4, 5, 6.
Every line C in F_p^{hi} (hi = n-k; c_0 = x^k dropped, it never enters an upper row and only shifts the certificate) is scored by
its census = #distinct certificates -[X^t](C V_T) over the T of size t = n-k-a with [X^{t+1..t+a-1}](C V_T) = 0.
All pairs (T, C in W_T) are enumerated: C(16,t) * p^t of them.
Result (p = 17): rung 6: max census 1; rung 5: max census 1; rung 4: MAX CENSUS 4 over all 17^7 lines, attained by exactly the
periodic family of §116(a): the coordinate line X^4 (mu_4-cosets) and the two-term lines X^6 - w X^2, w in mu_8 (the eight sign
classes), and their scalings — nothing else.  O2 holds at (16, 8, 4) over F_17 with the periodic family extremal.
Usage: python3 o026cz_ground_truth16.py [p] [rungs...]   (default 17 6 5 4; ~7 minutes)
"""
import numpy as np, itertools, sys, time
p=int(sys.argv[1]) if len(sys.argv)>1 else 17; rungs=[int(x) for x in sys.argv[2:]] or [6,5,4]; n=16; k=8
EXPECT={17:{6:1,5:1,4:4}}
for x in range(2,p):
    if pow(x,n,p)==1 and pow(x,n//2,p)!=1: g=x; break
z=[pow(g,i,p) for i in range(n)]
def polymul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B): C[i+j]=(C[i+j]+a*b)%p
    return C
def kernel(R,m):
    M=R.copy(); piv=[]; row=0
    for col in range(m):
        pr=None
        for r in range(row,M.shape[0]):
            if M[r,col]%p: pr=r; break
        if pr is None: continue
        M[[row,pr]]=M[[pr,row]]; inv=pow(int(M[row,col]),p-2,p); M[row]=(M[row]*inv)%p
        for r in range(M.shape[0]):
            if r!=row and M[r,col]%p: M[r]=(M[r]-M[r,col]*M[row])%p
        piv.append(col); row+=1
        if row==M.shape[0]: break
    basis=[]
    for f in [c for c in range(m) if c not in piv]:
        v=np.zeros(m,dtype=np.int64); v[f]=1
        for r,c in enumerate(piv): v[c]=(-M[r,f])%p
        basis.append(v)
    return np.array(basis)
for a in rungs:
    t=n-k-a; hi=n-k; m=hi-1; t0=time.time()
    pw=np.array([p**l for l in range(m)],dtype=np.int64)
    keys=[]
    for T in itertools.combinations(range(n),t):
        V=[1]
        for tau in T: V=polymul(V,[(-z[tau])%p,1])
        R=np.array([[V[t+i-l] if 0<=t+i-l<=t else 0 for l in range(1,hi)] for i in range(1,a)],dtype=np.int64)%p
        cert=np.array([V[t-l] if 0<=t-l<=t else 0 for l in range(1,hi)],dtype=np.int64)%p
        B=kernel(R,m); dim=len(B); assert dim==t, (dim,t)
        coefs=np.array(list(itertools.product(range(p),repeat=dim)),dtype=np.int64)
        Cs=(coefs@B)%p; gam=(-(Cs@cert))%p
        keys.append((Cs@pw)*p+gam)
    K=np.unique(np.concatenate(keys)); idx=K//p
    u,cnt=np.unique(idx,return_counts=True)
    order=np.argsort(-cnt); top=order[:8]
    def decode(i):
        out=[]; 
        for l in range(m): out.append(int(i%p)); i//=p
        return out
    print(f"p={p} n=16 k=8 a={a} t={t}: pierced lines {len(u)}, MAX census {cnt[top[0]]}, top lines (coeffs at positions 1..{m}; p-1 = -1):")
    for o in top: print("    ",cnt[o],decode(int(u[o])))
    mx=cnt[top[0]]; att=u[cnt==mx]; tern=sum(1 for i in att if all(v in (0,1,p-1) for v in decode(int(i))))
    print(f"    lines attaining max: {len(att)}, ternary among them: {tern}   ({time.time()-t0:.0f}s)"); sys.stdout.flush()
    if p in EXPECT and a in EXPECT[p]: assert mx == EXPECT[p][a], (p, a, mx)
    if p == 17 and a == 4:      # the maximal lines are exactly the periodic family: support {4} or {2, 6}
        for i in att:
            v = decode(int(i)); supp = [l+1 for l in range(m) if v[l]]
            assert supp == [4] or supp == [2, 6], v
        print("    every maximal line is the coordinate line X^4 or a two-term line X^6 - w X^2 [T]")
print("OK")
