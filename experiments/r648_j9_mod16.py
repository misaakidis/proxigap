# R648 -- j = 9 (= 3^2, the first composite record): the THIRD kill block, and the exact
#         death of the deep family.
#
#  Pipeline: r648_j9.rs sweeps all 2^32 supports (census 80,516 at h = 32; 8,896 mod-4
#  survivors, ALL |S| = 18 = 2j) -> this script runs the mod-8 layer (quadratic word-form
#  on the affine mod-4 space, W affine-linear) leaving 78 alive -> and evaluates e9(U)
#  EXACTLY over Z on every mod-8-passing word of all 78: no exact zero; every one dies at
#  mod 16 (max 2-adic depth 3 digits).  SAFETY(9) EXHAUSTIVE AT h = 32, THREE kill blocks.
#
#  Depth-law data: (d+, d-, blocks): 3:(1,2,1)  5:(2,1,1)  7:(1,3,2)  9:(3,1,3) --
#  v2(j^2-1)-1 predicted 2 for j = 9; truth is 3: the law is refined by compositeness
#  (sig9 = sig3^2) and/or d+ (the trivial-zone depth).  Open: j = 11, 17 discriminate.
#
#  Run: rustc -O r648_j9.rs -o r648_j9 && ./r648_j9 > j9_fails.txt
#       python3 r648_j9_mod16.py            (reads j9_fails.txt; ~10 min)
from itertools import combinations
H=32; J=9
def rot(a,k):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def digests(S,MOD):
    lev=[[0]*H for _ in range(J+1)]; lev[0][0]=1
    for s in S:
        for j in range(J,0,-1):
            src=lev[j-1]; dst=lev[j]
            for i in range(H):
                v=src[i]
                if v:
                    k=i+s
                    if k<H: dst[k]=(dst[k]+v)%MOD
                    else: dst[k-H]=(dst[k-H]-v)%MOD
    return lev
def zsh(c,k,MOD):
    k%=2*H
    o=[0]*H
    for i,v in enumerate(c):
        if v:
            e=(i+k)%(2*H)
            if e<H: o[e]=(o[e]+v)%MOD
            else: o[e-H]=(o[e-H]-v)%MOD
    return o
def tomask(c):
    x=0
    for i,v in enumerate(c):
        if v%2: x|=1<<i
    return x
# recompute the 78 alive members (mod-8 scan over all 8896 survivors) -- reuse the fast path
fails=[int(l,16) for l in open('j9_fails.txt')]
alive=[]
allwords={}
for idx,fm in enumerate(fails):
    S=[s for s in range(H) if (fm>>s)&1]
    n=len(S)
    lev8=digests(S,8)
    E=lev8[J]
    lev4=[[v%4 for v in c] for c in lev8]
    D=[]
    for s in S:
        acc=[0]*H
        for k in range(9):
            term=zsh(lev4[8-k],k*s,4)
            if k%2: term=[(-v)%4 for v in term]
            acc=[(a+b)%4 for a,b in zip(acc,term)]
        D.append(zsh(acc,s,4))
    m2=[tomask(c) for c in lev4]
    def rem(masks,s):
        out=[0]*(J+1); out[0]=1
        for j in range(1,J+1):
            v=0
            for k in range(j+1):
                v^=rot(masks[j-k],(k*s)%H)
            out[j]=v
        return out
    base=[1]+[m2[j] for j in range(1,J+1)]
    Dpp={}
    for a in range(n):
        ma=rem(base,S[a])
        for b in range(a+1,n):
            Dpp[(a,b)]=rot(rem(ma,S[b])[7],(S[a]+S[b])%H)
    rows=[]
    for i,s in enumerate(S):
        row=0
        for k in range(1,J+1):
            row^=rot(m2[J-k],(k*s)%H)
        rows.append(row)
    tgt=0
    for i,v in enumerate(E):
        if (v//2)%2: tgt^=1<<i
    piv=[]
    for i in range(n):
        v,g=rows[i],1<<i
        for pv,pg in piv:
            if v^pv<v: v^=pv; g^=pg
        if v: piv.append((v,g)); piv.sort(key=lambda t:-t[0])
    t,part=tgt,0
    for pv,pg in piv:
        if t^pv<t: t^=pv; part^=pg
    kb=[]
    for i in range(n):
        v,g=rows[i],1<<i
        for pv,pg in piv:
            if v^pv<v: v^=pv; g^=pg
        if v==0 and g:
            for b in kb: g=min(g,g^b)
            if g: kb.append(g); kb.sort(reverse=True)
    dim=len(kb)
    def Wof(eps):
        acc=[v%8 for v in E]
        for i in range(n):
            if (eps>>i)&1:
                acc=[(a-2*d)%8 for a,d in zip(acc,D[i])]
        return tomask([v//4 for v in acc])
    W0=Wof(part)
    L=[Wof(part^kb[i])^W0 for i in range(dim)]
    words=[]
    for msk in range(1<<dim):
        eps=part; w=W0
        mm=msk; i=0
        while mm:
            if mm&1: eps^=kb[i]; w^=L[i]
            mm>>=1; i+=1
        bits=[i for i in range(n) if (eps>>i)&1]
        x=0
        for u in range(len(bits)):
            for v_ in range(u+1,len(bits)):
                x^=Dpp[(bits[u],bits[v_])]
        if w^x==0: words.append(eps)
    if words:
        alive.append(fm); allwords[fm]=words
print("alive members recomputed:",len(alive))
maxdepth=0; zero=False
for fm in alive:
    S=[s for s in range(H) if (fm>>s)&1]
    n=len(S)
    for eps in allwords[fm]:
        c=[0]*H
        for T in combinations(range(n),J):
            sgn=1; e=0
            for t in T:
                e+=S[t]
                if (eps>>t)&1: sgn=-sgn
            e%=2*H
            if e<H: c[e]+=sgn
            else: c[e-H]-=sgn
        if all(v==0 for v in c): zero=True; print("EXACT ZERO!!",S,bin(eps))
        else:
            d=min((abs(v)&-abs(v)).bit_length()-1 for v in c if v)
            maxdepth=max(maxdepth,d)
print(f"EXACT evaluation over all mod-8 words of all {len(alive)} members: exact zero found: {zero}; max 2-adic depth: {maxdepth} (all die at mod 2^{maxdepth+1})")
