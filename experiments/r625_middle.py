# Middle-scale tower members at h=32: S = Z/h \ (B \ P), B = beta + 2^a Z, P = {p,p'} in one half-ball.
# For each member: scan all classes {r = rho (mod g)}, g = 2^{v2(p-p')}, for kernel and value.
# Test: kernel window = {rho = 3*beta (mod 2^a)}?  value-selected base = ?
from itertools import combinations
from math import comb

def build(h, S):
    S = sorted(S); m = len(S)
    Nr=[0]*h; Kr=[0]*h; deg=[[0]*m for _ in range(h)]
    for T in combinations(range(m),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]; r=cs%h
        Nr[r]+=1; Kr[r]+=(cs//h)&1
        for i in T: deg[r][i]+=1
    return S,m,Nr,Kr,deg

def scan(h, S, g):
    S,m,Nr,Kr,deg = build(h,S)
    out=[]
    for rho in range(g):
        R=[r for r in range(h) if (r-rho)%g==0]
        vec=[0]*m; val=0
        for r in R:
            vec=[x^(d&1) for x,d in zip(vec,deg[r])]
            val^=((Nr[r]//2)+Kr[r])&1
        if all(x==0 for x in vec): out.append((rho,val))
    return out

h=32; k=5
for a in (2,3):
    print(f"== h=32, scale a={a} ==")
    shown=0
    for beta in range(1<<a):
        size=h>>a
        B=[beta+(i<<a) for i in range(size)]
        for hb in (0,1):
            Hb=[x for x in B if ((x>>a)&1)==hb]
            for P in combinations(Hb,2):
                p,pp=P; g=(pp-p)&-(pp-p)
                M=set(B)-set(P)
                S=sorted(set(range(h))-M)
                res=scan(h,S,g)
                pred_window=[(rho,v) for rho,v in res]
                in_win=all((rho-3*beta)%(1<<a)==0 for rho,_ in res)
                cert=[rho for rho,v in res if v==1]
                # compare cert against candidates: 3p, 2p+beta, p+2beta mod g
                cands={'3p':(3*p)%g,'2p+beta':(2*p+beta)%g,'p+2beta':(p+2*beta)%g,'3beta':(3*beta)%g}
                match={k2:v2 for k2,v2 in cands.items() if v2 in cert}
                if shown<6:
                    print(f"  beta={beta} p={p} p'={pp} g={g}: kernel classes {res}; window=3beta mod 2^a: {in_win}; certifiers {cert}; candidate matches {match}")
                    shown+=1
