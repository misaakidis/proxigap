import itertools, random
from collections import Counter
# "one halving suffices" == v_q(e_j) < 2h  ==  e_j is NOT divisible by 4.
# Equivalently, with P_c = #{j-subsets with address-sum = c mod n}:  not all P_c = P_{c+h} mod 4.
def maxv(N,j,masses,trials):
    H=N//2
    binom=[[ (1 if r<=i and ((i-r)&r)==0 else 0) for r in range(H)] for i in range(H)]
    def vq(a):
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
    rng=random.Random(3); best=-1; arg=None
    for _ in range(trials):
        m=rng.choice(masses)
        cells=rng.sample(range(H),m)
        U=[c+H*rng.randint(0,1) for c in cells]
        c=[0]*H
        for A in itertools.combinations(U,j):
            s=sum(A)%N
            if s<H: c[s]+=1
            else:   c[s-H]-=1
        v=vq(c)
        if v is not None and v>best: best,arg=v,(m,tuple(sorted(U)))
    return best,arg
for N in [16,32,64]:
    H=N//2
    for j in [3,4]:
        masses=[m for m in range(j,H+1)]
        b,arg=maxv(N,j,masses,4000 if N<64 else 1500)
        print("n=%2d j=%d : max v_q(e_j) found = %2d | h = %2d | 2h = %2d | under 2h: %s"
              %(N,j,b,H,2*H,b<2*H))
