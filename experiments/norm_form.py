import itertools, cmath
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
u=16;m=8
# primitive 16th roots: e^{2pi i k/16}, k odd
Z=[cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)]
print("u=16, m=8.  norm form N(v)=prod_{zeta prim} V(zeta),  V(x)=sum v_j x^j")
print("AM-GM ceiling  w^{m/2} <= 8^4 = 4096\n")
# enumerate all ternary v, compute exact integer norm by rounding
norms={}
maxn=0
for v in itertools.product((-1,0,1),repeat=m):
    if not any(v): continue
    pr=1.0+0j
    for z in Z:
        s=0j
        zz=1.0+0j
        for j in range(m):
            s+=v[j]*zz; zz*=z
        pr*=s
    n=round(pr.real)
    norms[v]=n
    if n>maxn: maxn=n; argmax=v
print("max norm over all 6560 nonzero ternary v :",maxn," (ceiling 4096)")
print("all norms positive?", all(n>0 for n in norms.values()))
# weight floor check
import collections
print()
for p in range(17,4200,16):
    if not isp(p): continue
    S=[v for v,n in norms.items() if n%p==0]
    if not S: continue
    # N(p,omega) for each primitive omega
    Ns=[]
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    for a in range(1,u,2):
        w=pow(om,a,p)
        pw=[pow(w,j,p) for j in range(m)]
        N=sum(1 for v in norms if sum(v[j]*pw[j] for j in range(m))%p==0)
        Ns.append(N)
    minw=min(sum(1 for x in v if x) for v in S)
    print(f"p={p:5d}  |{{v:p|N(v)}}|={len(S):4d}   N(p,om) over 8 primitive om = {set(Ns)}   m*N={m*Ns[0]:4d}   min weight={minw}  floor p^(2/m)={p**(2/m):.2f}")
