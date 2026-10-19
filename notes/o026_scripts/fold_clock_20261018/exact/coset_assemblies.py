"""Coset assemblies in the true minor's hypersurface, at the prize size t = 126, by the subtorus criterion of note 83.
A pattern that is a mu_s-coset (s a 2-power; s = 1 is a free single, s = 2 a free pair) has Q_s = (1+y^s) and Q_{2s} = y^s (units dropped), so
for counts n_s of cosets of size s (sum s n_s = t) the criterion reads: for all (j_s <= n_s, k_s <= n_s - j_s) with sum s j_s + 2 sum s k_s = a+b,
   [y^{a-K}] prod_s (1+y^s)^{j_s}  ==  [y^{a-d-K}] prod_s (1+y^s)^{j_s},   K = sum s k_s,   (a,b,d) = (2n, 2n-3, 4).
Enumerates all binary partitions of 126 and reports, for each window n, the assemblies that pass, with their dimension (number of patterns)."""
import itertools, sys
from functools import lru_cache
from math import comb
t=126; sizes=[1,2,4,8,16,32,64]
def binary_partitions(n,maxs):
    if n==0: yield {}; return
    for s in [x for x in sizes if x<=min(n,maxs)][::-1]:
        for rest in binary_partitions(n-s,s):
            d=dict(rest); d[s]=d.get(s,0)+1; yield d
parts=list(binary_partitions(t,64)); print("binary partitions of %d into coset sizes: %d"%(t,len(parts)),flush=True)
@lru_cache(maxsize=None)
def W(js,X):   # [y^X] prod_s (1+y^s)^{j_s}, js a tuple over sizes
    if X<0: return 0
    if all(j==0 for j in js): return 1 if X==0 else 0
    # peel the largest size with j>0
    for idx in range(len(sizes)-1,-1,-1):
        if js[idx]>0:
            s=sizes[idx]; j=js[idx]; rest=js[:idx]+(0,)+js[idx+1:]
            return sum(comb(j,l)*W(rest,X-l*s) for l in range(j+1))
def passes(part,n):
    a,b,d=2*n,2*n-3,4; tot=a+b
    ns=[part.get(s,0) for s in sizes]
    # iterate over j vectors, then k vectors with the degree constraint
    ranges=[range(nn+1) for nn in ns]
    for js in itertools.product(*ranges):
        degj=sum(s*j for s,j in zip(sizes,js))
        if degj>tot or (tot-degj)%2: continue
        need=(tot-degj)//2          # K = sum s k_s must equal need, with k_s <= n_s - j_s
        # enumerate k vectors with sum s k_s = need
        def kvecs(i,rem):
            if i==len(sizes):
                if rem==0: yield ()
                return
            s=sizes[i]
            for k in range(min(ns[i]-js[i],rem//s)+1):
                for tail in kvecs(i+1,rem-k*s): yield (k,)+tail
        for ks in kvecs(0,need):
            K=need
            if W(js,a-K)!=W(js,a-d-K): return False
    return True
ns_to_test=[int(x) for x in sys.argv[1:]] or [31,32]
for n in ns_to_test:
    ok=[p for p in parts if passes(p,n)]
    ok.sort(key=lambda p:-sum(p.values()))
    print("window n = %d (positions %d,%d,%d,%d): %d assemblies pass; by dimension:"%(n,2*n,2*n-3,2*n-4,2*n+1,len(ok)))
    for p in ok[:12]: print("   dim %3d : %s"%(sum(p.values()),dict(sorted(p.items()))))
    if len(ok)>12: print("   ... (%d more, dims %s)"%(len(ok)-12,sorted({sum(p.values()) for p in ok[12:]})))
