import itertools, random
from math import comb
# e_j = sum_{r<h} delta_r zeta^r.  Expand in q = (1-zeta):  zeta^r = (1-q)^r
#   e_j = sum_s b_s q^s ,   b_s = (-1)^s sum_r C(r,s) delta_r
# v_q(integer) = h*v2 ,  v_q(q^s) = s , and h*v2(b_s)+s are PAIRWISE DISTINCT for s<h
# (a tie would need h | s'-s with |s'-s|<h).  So the strong antichain gives EXACTLY:
#        v_q(e_j) = min_{s<h} ( h*v2(b_s) + s )
def v2(x):
    if x==0: return None
    k=0
    while x%2==0: x//=2; k+=1
    return k
def test(N,trials):
    H=N//2
    binom=[[ (1 if r<=i and ((i-r)&r)==0 else 0) for r in range(H)] for i in range(H)]
    def vq_direct(a):
        d=0; a=a[:]
        while True:
            v=[0]*H
            for i,c in enumerate(a):
                if c%2:
                    row=binom[i]
                    for r in range(H):
                        if row[r]: v[r]^=1
            for i,b in enumerate(v):
                if b: return d*H+i
            if not any(a): return None
            a=[c//2 for c in a]; d+=1
    rng=random.Random(7); bad=0; n=0
    for _ in range(trials):
        m=rng.randint(3,H); j=rng.randint(2,min(6,m))
        cells=rng.sample(range(H),m); U=[c+H*rng.randint(0,1) for c in cells]
        d=[0]*H
        for A in itertools.combinations(U,j):
            s=sum(A)%N
            if s<H: d[s]+=1
            else:   d[s-H]-=1
        b=[((-1)**s)*sum(comb(r,s)*d[r] for r in range(H)) for s in range(H)]
        vals=[H*v2(b[s])+s for s in range(H) if b[s]!=0]
        pred=min(vals) if vals else None
        got=vq_direct(d); n+=1
        if pred!=got: bad+=1
    return n,bad
for N in [16,32,64]:
    n,bad=test(N,700)
    print("n=%2d : %d random pair-free configs | formula v_q(e_j) = min_s (h*v2(b_s)+s) failures: %d"%(N,n,bad))
print("\n  b_0 = sum_r delta_r = C(m,j) - 2*(count above the half) ; so C(m,j) odd => b_0 odd => v_q = 0  (LUCAS)")
