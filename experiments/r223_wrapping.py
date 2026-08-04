#!/usr/bin/env python3
"""R223 -- make "wraps" an integer: the collision graph's cycle rank."""
from itertools import combinations
print("="*74); print("R223 -- WRAPPING AS AN INTEGER"); print("="*74)
n,t,q,p = 16,6,2,97
def prim_root(p):
    fac,m,d=[],p-1,2
    while d*d<=m:
        if m%d==0:
            fac.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: fac.append(m)
    for g in range(2,p):
        if all(pow(g,(p-1)//f,p)!=1 for f in fac): return g
z=pow(prim_root(p),(p-1)//n,p)
def period(d,n):
    for pr in range(1,n):
        if n%pr: continue
        if all(d[i]==d[(i+pr)%n] for i in range(n)): return pr
    return n

subs=list(combinations(range(n),t))
idx={M:i for i,M in enumerate(subs)}
fib={}
for M in subs:
    k=tuple(sum(pow(z,(j*x)%n,p) for x in M)%p for j in range(1,q+1))
    fib.setdefault(k,[]).append(M)

def edges_of(kind):
    """kind='block' | 'sporadic' | 'all'  -- edges between colliding pairs."""
    E=[]
    for mem in fib.values():
        for i in range(len(mem)):
            A=set(mem[i])
            for j in range(i+1,len(mem)):
                B=set(mem[j])
                d=[(1 if x in A else 0)-(1 if x in B else 0) for x in range(n)]
                blk = period(d,n)<n
                if kind=='all' or (kind=='block')==blk: E.append((idx[mem[i]],idx[mem[j]]))
    return E

def cyclerank(E,V):
    par=list(range(V))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    touched=set()
    for a,b in E:
        touched.add(a); touched.add(b)
        ra,rb=f(a),f(b)
        if ra!=rb: par[ra]=rb
    # components among TOUCHED vertices only (isolated vertices contribute 0)
    comps=len({f(v) for v in touched})
    return len(E)-len(touched)+comps, len(E), len(touched), comps

V=len(subs)
print(f"\n  cell (n,t,q,p) = ({n},{t},{q},{p});  |configurations| = {V}")
print(f"  syndrome fibres: {len(fib)};  nontrivial fibres: {sum(1 for m in fib.values() if len(m)>1)}")
print()
print("     edge set        |E|      |V touched|  comps   CYCLE RANK")
print("     "+"-"*62)
res={}
for kind in ('block','all'):
    E=edges_of(kind)
    r,ne,nv,nc=cyclerank(E,V)
    res[kind]=r
    print(f"     {kind:<15} {ne:<8} {nv:<12} {nc:<8} {r}")
print(f"""
  THE SPORADIC WRAPPING CONTRIBUTION AS A NUMBER:
     cycle rank WITH sporadics : {res['all']}
     cycle rank BLOCKS ONLY    : {res['block']}
     SPORADIC CONTRIBUTION     : {res['all']-res['block']}

  AND THE BASE, FOR CONTRAST: the fold tower has CYCLE RANK 0 (banked,
  computed at v = 2..6 and at the prize).  THE BASE NEVER WRAPS.  THE
  WRAPPING IS ENTIRELY A PROPERTY OF THE OBSERVER'S QUOTIENT -- the
  identification of configurations that share a syndrome -- and it is an
  INTEGER, not a metaphor.
""")
