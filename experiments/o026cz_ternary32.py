"""O026 §116(e) — every line with <= 3 terms and coefficients ±1 on the window, n = 32, (k,a) = (21,3), all C(32,8) sets T (~20 min).
Result: the reflection two-term line X^2 ± X^10 (positions M and t+M, M = 2, t = 8) is the maximum with census 113; next
X^5(1 ± X): 77 — the augmentation principle: X^m E_D(X) is the coordinate line X^{m+|D|} on the multiset T ⊎ D, here D = {16};
then X^3(1 ± X^5): 68 and X^4(1 ∓ X^3): 63, non-cyclotomic lines (roots outside mu_32) whose pierced sets are mu_2-periodic
parts with two-point defects; then the first three-term lines at 34.
"""
import numpy as np, itertools, time
n=32;k=21;a=3;t=n-k-a;hi=n-k;w=np.exp(2j*np.pi/n);tol=1e-6
# precompute records for all subsets in chunks, store as float32 complex? 10.5M x 9 complex128 = 1.5GB -> keep chunks on the fly, loop lines inside
lines=[]
for supp in itertools.chain(itertools.combinations(range(1,hi),2), itertools.combinations(range(1,hi),3)):
    for signs in itertools.product((1,-1),repeat=len(supp)):
        if signs[0]==-1: continue          # scale by -1
        c=np.zeros(hi); 
        for m,sg in zip(supp,signs): c[m]=sg
        lines.append(c)
L=np.array(lines); print(len(L),"lines"); 
# row r of the syndrome: sum_i (-1)^i e_i c[a-1-r+i]  -> as matrix over (i) for each line: R[line, r, i] = (-1)^i c[a-1-r+i]
R=np.zeros((len(L),a,t+1),complex)
for li,c in enumerate(L):
    for r in range(a):
        for i in range(t+1):
            j=a-1-r+i
            if 0<=j<hi: R[li,r,i]=((-1)**i)*c[j]
cert=[set() for _ in L]; t0=time.time()
def proc(chunk):
    B=len(chunk); X=w**chunk; E=np.zeros((B,t+1),complex); E[:,0]=1
    for q in range(t):
        x=X[:,q][:,None]; E[:,1:]=E[:,1:]+E[:,:-1]*x
    S=np.einsum('lri,bi->lbr',R,E)              # lines x subsets x rows
    ok=np.all(np.abs(S[:,:,:a-1])<tol,axis=2)   # lines x subsets
    for li in range(len(L)):
        idx=np.nonzero(ok[li])[0]
        if len(idx): cert[li].update(map(lambda z:(round(z.real,5),round(z.imag,5)), -S[li,idx,a-1]))
buf=[]
for T in itertools.combinations(range(n),t):
    buf.append(T)
    if len(buf)==20000: proc(np.array(buf)); buf=[]
if buf: proc(np.array(buf))
res=sorted(((len(s),li) for li,s in enumerate(cert)),reverse=True)
for cnt,li in res[:15]:
    print(cnt, [(int(m),int(L[li][m])) for m in np.nonzero(L[li])[0]])
top=[(cnt,tuple(int(m) for m in np.nonzero(L[li])[0])) for cnt,li in res[:4]]
assert top[0][0]==113 and top[0][1]==(2,10) and top[1][1]==(2,10) and top[2]==(77,(5,6)) and top[3]==(77,(5,6)), top
print("OK")
print("time",time.time()-t0)
