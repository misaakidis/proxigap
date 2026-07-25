import random
from collections import Counter
for n in (64,128,256):
    rng=random.Random(3); c=Counter()
    for _ in range(200000):
        A=[rng.randrange(n) for _ in range(3)]; B=[rng.randrange(n) for _ in range(3)]
        f={}
        for e in A: f[e]=f.get(e,0)+1
        for e in B: f[e]=f.get(e,0)-1
        f={e:v for e,v in f.items() if v%2}
        k0=None
        for k in range(n):
            if sum(1 for e in f if (k&e)==k)%2: k0=k; break
        c[k0]+=1
    tot=sum(c.values())
    print(f"n={n:4d} " + "  ".join(f"{j}:{c.get(j,0)/tot:.3f}" for j in range(1,7)))
