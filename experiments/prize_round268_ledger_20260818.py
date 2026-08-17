#!/usr/bin/env python3
"""R268: (A) EXACT prize ledger (integer arithmetic, no Stirling);
         (B) pinned-model measurement at level 16 (binding size, planted counts, landing)."""
import math, random, itertools
from math import comb, log2

# ---------- (A) exact ledger ----------
print("=== (A) EXACT LEDGER (prize scale) ===")
A = 2**127 - comb(128,64)          # exotic allowance
print(f"allowance A: 2^{log2(A):.4f}   (crystal C(128,64) = 2^{log2(comb(128,64)):.4f})")
total = 0; rows = []
for s in range(33, 64, 2):
    M = comb(128-s, (127-s)//2)                       # two-pool Vandermonde mass (exact)
    B17 = comb(64, s-16)*2**(s-16)//comb(s, 16)       # determinacy-packing, shadow s-16
    L = 1 + 128//s                                     # line-lemma cap per 16-shadow pencil
    B16 = comb(64, s-17)*2**(s-17)*L//comb(s, 17)     # pencil-refined bound
    B = min(B17, B16)
    demand = A // M
    gap = log2(B) - log2(max(demand,1))
    total += B*M
    rows.append((s, log2(B), log2(M), log2(max(demand,1)), gap))
peak = max(rows, key=lambda r: r[4])
print(" s   bound    mass    demand   gap")
for r in rows:
    print(f"{r[0]:3d}  {r[1]:6.2f}  {r[2]:6.2f}  {r[3]:6.2f}  {r[4]:+6.2f}")
print(f"TOTAL exotic bound: 2^{log2(total):.3f}  vs allowance 2^{log2(A):.3f}  ->  margin {log2(A)-log2(total):+.3f} bits")
print(f"peak gap: {peak[4]:+.2f} bits at s = {peak[0]}")

# ---------- (B) pinned-model measurement, level 16 ----------
print("\n=== (B) PINNED MODEL (level 16: mu_16, pairs 8, pi = 2, binding size 5) ===")
def primitive_root(p):
    m=p-1; fac=[]; d=2
    while d*d<=m:
        if m%d==0:
            fac.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: fac.append(m)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

for p in (977, 1153, 2081):
    g0 = primitive_root(p); z = pow(g0,(p-1)//16,p)
    mu = [pow(z,k,p) for k in range(16)]; reps = mu[:8]
    rng = random.Random(7)
    # all +-free 5-subsets: choose 5 classes, sign each
    subsets = []
    for cls in itertools.combinations(range(8),5):
        for sgn in itertools.product((1,-1),repeat=5):
            K = [ (reps[c]*s) % p for c,s in zip(cls,sgn) ]
            subsets.append(K)
    def Gpoly(K, y0):
        # P_K = prod (x - y); fold parts: k0(even), k1(odd); G = k0 + y0*k1 as poly in sigma
        P=[1]
        for y in K:
            Q=[0]*(len(P)+1)
            for i,a in enumerate(P):
                Q[i]=(Q[i]-y*a)%p; Q[i+1]=(Q[i+1]+a)%p
            P=Q
        k0 = P[0::2]; k1 = P[1::2]
        L=max(len(k0),len(k1))
        return [ ((k0[i] if i<len(k0) else 0) + y0*(k1[i] if i<len(k1) else 0))%p for i in range(L) ]
    def ev(poly,x):
        v=0
        for c in reversed(poly): v=(v*x+c)%p
        return v
    # (B1) random fibers: planted count at size 5
    trials=1500; mx=0; tot=0; nz=0
    for _ in range(trials):
        y0 = mu[rng.randrange(16)]
        s1, s2 = rng.randrange(1,p), rng.randrange(1,p)
        if s1==s2: continue
        n=0
        for K in subsets:
            G=Gpoly(K,y0)
            if ev(G,s1)==0 and ev(G,s2)==0: n+=1
        tot+=1; mx=max(mx,n); nz += (n>0)
    print(f"p={p}: random fibers: {tot} tried | planted-count max {mx} | nonzero fibers {nz} ({nz/tot:.3f})")
    # (B2) adversarial: nodes = root pairs of some G_K (the menu)
    mx2=0
    for K in subsets[:400]:
        y0 = mu[3]
        G=Gpoly(K,y0)
        roots=[x for x in range(1,p) if ev(G,x)==0]
        for s1,s2 in itertools.combinations(roots,2):
            n=0
            for K2 in subsets:
                G2=Gpoly(K2,y0)
                if ev(G2,s1)==0 and ev(G2,s2)==0: n+=1
            if n>mx2: mx2=n
    bound = min(comb(8,3)*8//comb(5,3), comb(8,2)*4*(1+16//5)//comb(5,2))
    print(f"       adversarial (menu) planted-count max: {mx2} | determinacy-packing bound: {bound}")
    # (B3) landing rate for the determined family: random (c,k1), fixed general nodes
    y0 = mu[5]; s1, s2 = rng.randrange(1,p), rng.randrange(1,p)
    land=0; T=40000
    muset=set(mu)
    for _ in range(T):
        c = rng.randrange(1,p); a0 = rng.randrange(p); a1 = rng.randrange(p)
        # P = c*(x^2-s1)(x^2-s2)  + (x - y0)*(x^4 + a1 x^2 + a0)   [k1 monic deg 2 in sigma]
        # count roots of P in mu_16; full split (5 distinct in mu) = landing
        # P coefficients in x (deg 5):
        # c*(x^4 - (s1+s2)x^2 + s1 s2) + (x - y0)(x^4 + a1 x^2 + a0)
        co=[0]*6
        co[4]+= c; co[2]-= c*(s1+s2); co[0]+= c*(s1*s2)
        co[5]+=1; co[3]+=a1; co[1]+=a0
        co[4]-=y0; co[2]-=y0*a1; co[0]-=y0*a0
        co=[x%p for x in co]
        r=[y for y in mu if ev(co,y)==0]
        if len(r)==5: land+=1
    print(f"       landing (full split of determined quintic over mu_16): {land}/{T} = {land/T:.1e}"
          f" | heuristic ~ (16/p)^2 = {(16/p)**2:.1e}")
