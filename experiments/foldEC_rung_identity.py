import numpy as np, math, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup, is_prime

def R3_set(A,p):
    A=np.array(sorted(set(int(a)%p for a in A)),dtype=np.int64); s=len(A); sq=(A*A)%p
    ps=((A[:,None]+A[None,:])%p).ravel(); pq=((sq[:,None]+sq[None,:])%p).ravel()
    keys=np.empty(s*s*s,dtype=np.int64)
    for k in range(s): keys[k*s*s:(k+1)*s*s]=((ps+A[k])%p)*p+((pq+sq[k])%p)
    _,c=np.unique(keys,return_counts=True); return int(np.sum(c.astype(np.int64)**2)),s

def D3(s): return 6*s**3-9*s**2+4*s

def rung(p,n):
    # mu_n and its index-2 subgroup mu_{n/2} (squares) both in F_p
    mun=subgroup(p,n)[0]; 
    munh=subgroup(p,n//2)[0]
    R3n,_=R3_set(mun,p); R3h,_=R3_set(munh,p)
    En=R3n-D3(n); Eh=R3h-D3(n//2)
    SIGNED=64*R3h-R3n
    Wick=42*n**3-135*n**2+124*n   # = 64 D3(n/2)-D3(n)
    res=SIGNED-Wick               # = 64 Eh - En
    return En,Eh,res,SIGNED

print("Rung identity check: res should equal 64*E(n/2)-E(n) exactly; ratios E(n/2)/E(n) (target 1/8), res/E(n) (target 7)")
print(f"{'n':>5} {'p':>7} {'E(n)':>8} {'E(n/2)':>8} {'8*E(n/2)/E(n)':>13} {'res':>9} {'res=64Eh-En?':>13} {'res/E(n)':>9}")
for (p,n) in [(257,16),(1217,32),(1249,32),(4481,64),(4673,64),(7681,64),(16001,128),(15233,128),(12289,128)]:
    if (p-1)%n: continue
    En,Eh,res,S=rung(p,n)
    chk = (res==64*Eh-En)
    r1 = 8*Eh/En if En else float('nan')
    r2 = res/En if En else float('nan')
    print(f"{n:>5} {p:>7} {En:>8} {Eh:>8} {r1:>13.3f} {res:>9} {str(chk):>13} {r2:>9.3f}")
