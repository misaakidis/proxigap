import numpy as np, itertools, math, sys
from exact import *
N=16; m=4; h=8
def bal_count(N,t):
    k=int(math.log2(N)); s=0
    for j in range(k):
        q,r=divmod(t,2**j); s+= (2**j-r) if q%2 else r
    return 2**s
def balanced(S,N):
    t=len(S); k=int(math.log2(N))
    for j in range(1,k):
        P=2**j; lo,hi=t//P,-(-t//P); c=[0]*P
        for x in S: c[x%P]+=1
        if min(c)<lo or max(c)>hi: return False
    return True
print("t | B(16,t) formula = brute | windows (delta,alpha): |X|, zeros, certified at depth 0,1,2,3,4(full), nonzero uncertified at full | valuation checks")
tot={'nz':0,'cert':[0]*5}
for t in range(2,15):
    subs=list(itertools.combinations(range(N),t)); P=np.array(subs,dtype=np.int64); masks=[sum(1<<x for x in S) for S in subs]
    bb=sum(balanced(S,N) for S in subs); assert bb==bal_count(N,t),(t,bb,bal_count(N,t))
    E=esyms(N,P); nT=nuT(P); line=[]
    for delta in (2,4):
        for alpha in range(0,t+2-delta):
            beta=alpha+delta
            if beta>t+1: continue
            R=sum(1<<r for r in range(t+2) if r not in (alpha,beta))
            D=minor(E,t,alpha,delta,h); v=vpi(D); zero=(v<0)
            C=certify(m,R,masks); assert (C[:,0]==np.array(masks)).all()
            certd=[]; 
            for d in range(m+1):
                lb=C[:,1+2*d]; ex=C[:,2+2*d]==1
                # soundness: never certify a zero as nonzero; exact valuations agree
                okz = ~(ex & (lb>=0) & zero); assert okz.all(), ("certified a zero", t,delta,alpha,d)
                c=ex&(lb>=0)&~zero
                assert (v[c]==lb[c]-nT[c]).all(), ("valuation mismatch",t,delta,alpha,d)
                nc=~ex&~zero; assert (v[nc]>=lb[nc]-nT[nc]).all(), ("lower bound violated",t,delta,alpha,d)
                # exact zero detected as zero?
                certd.append(int(c.sum()))
            exz=int(((C[:,2+2*m]==1)&(C[:,1+2*m]<0)).sum())
            nz=int((~zero).sum()); tot['nz']+=nz
            for d in range(m+1): tot['cert'][d]+=certd[d]
            line.append(f"({delta},{alpha}): z={int(zero.sum())} c={certd} unc={nz-certd[-1]} zid={exz}")
    print(f"t={t:2d} B={bal_count(N,t):5d}/{len(subs):5d} | "+"; ".join(line),flush=True)
print("TOTAL nonzero",tot['nz'],"certified by depth",tot['cert'],"fractions",[round(c/tot['nz'],4) for c in tot['cert']])
