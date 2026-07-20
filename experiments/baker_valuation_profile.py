import numpy as np, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup
from itertools import combinations_with_replacement as cwr
from collections import defaultdict

def teich(g, p, K):
    """Teichmuller lift omega(g) mod p^K: n-th root of unity in Z_p lifting g."""
    M=p**K; x=g%M
    for _ in range(K+2): x=pow(x,p,M)
    return x  # x^p = x mod p^K (fixed pt), and x^n=1

def vp(val, p, K):
    """p-adic valuation of integer val (mod p^K); returns K if ==0 mod p^K."""
    val%= p**K
    if val==0: return K  # >= K (deep)
    v=0
    while val% p==0: val//=p; v+=1
    return v

def find_accidents(p,n):
    mu=subgroup(p,n)[0]; sq=[(x*x)%p for x in mu]
    buckets=defaultdict(list)
    for t in cwr(range(n),3):
        u=(mu[t[0]]+mu[t[1]]+mu[t[2]])%p; w=(sq[t[0]]+sq[t[1]]+sq[t[2]])%p
        buckets[(u,w)].append(t)
    acc=[]
    for k,v in buckets.items():
        if len(v)>=2:
            for i in range(len(v)):
                for j in range(len(v)):
                    if i!=j: acc.append((v[i],v[j]))  # (A exps, B exps) non-permutation collision
    return acc

for (p,n) in [(257,16),(1217,32)]:
    # generator g of mu_n mod p
    mu=subgroup(p,n)[0]; 
    # find element of exact order n
    g=None
    for x in mu:
        if all(pow(x,n//q,p)!=1 for q in [2]): g=x; break
    K=10
    gh=teich(g,p,K)  # p-adic n-th root of unity
    assert pow(gh,n,p**K)==1, "not n-th root"
    acc=find_accidents(p,n)
    v1s=[]; v2s=[]; nontrivF2=0
    for (A,B) in acc[:400]:
        # map bucket-index to exponent: mu[idx]=g_mod^? ; need exponent of mu[idx] base g. Simpler: use residues directly.
        pass
    # recompute using residues -> need exponents in base g. Build discrete log table.
    dlog={}
    x=1
    for e in range(n): dlog[x]=e; x=x*g%p
    v1s=[]; v2s=[]
    for (A,B) in acc:
        eA=[dlog[mu[i]] for i in A]; eB=[dlog[mu[i]] for i in B]
        F1=sum(pow(gh,e,p**K) for e in eA)-sum(pow(gh,e,p**K) for e in eB)
        F2=sum(pow(gh,(2*e)%n,p**K) for e in eA)-sum(pow(gh,(2*e)%n,p**K) for e in eB)
        v1=vp(F1,p,K); v2=vp(F2,p,K)
        v1s.append(v1); v2s.append(v2)
    import collections
    print(f"p={p} n={n}: {len(acc)} accident (A,B) pairs; g={g}")
    print(f"  v_p(F1) distribution: {dict(sorted(collections.Counter(v1s).items()))}")
    print(f"  v_p(F2) distribution: {dict(sorted(collections.Counter(v2s).items()))}")
    print(f"  (v=1 shallow; v={K} means F=0 exactly / deep >= {K})")
    trivial_ceiling = (n//2)  # phi(n)=n/2 upper via height/degree ~ O(n/log n)
    print(f"  trivial height/degree ceiling on v_p ~ phi(n)/log_p(...) = O({n//2}/log) ; Baker at p~n^2 ~ p/log p = {p} (worse)")
