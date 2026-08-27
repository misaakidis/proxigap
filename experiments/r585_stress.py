import itertools, random
N,H=32,16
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
def ev(U,j):
    c=[0]*H
    for A in itertools.combinations(U,j):
        s=sum(A)%N
        if s<H: c[s]+=1
        else:   c[s-H]-=1
    return c
rng=random.Random(11); best={}
for trial in range(40000):
    m=rng.randint(3,H); j=rng.choice([3,4,5])
    if j>m: continue
    cells=rng.sample(range(H),m)
    U=[c+H*rng.randint(0,1) for c in cells]
    v=vq(ev(U,j))
    if v is None: print("ZERO FOUND", j, sorted(U)); break
    if v>best.get(j,(-1,None))[0]: best[j]=(v,(m,tuple(sorted(U))))
print("n=32, h=16, 2h=32 -- deepest v_q(e_j) found in 40k random pair-free configs:")
for j in sorted(best):
    v,(m,U)=best[j]
    print("  j=%d : v = %2d  (m=%2d)  %s | v < 2h : %s"%(j,v,m,"reaches 2h!" if v>=2*H else "", v<2*H))
