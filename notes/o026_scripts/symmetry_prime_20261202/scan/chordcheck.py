import random, numpy as np, sys
p=int(sys.argv[1]); nl=int(sys.argv[2])
sys.argv=['x']
import scan
S=scan.S
random.seed(1)
D,t,Ts,K,free=S.setup(16,8,3,p); fidx=np.where(free)[0]
same=new=0; lines=0
for _ in range(nl):
    pairs=[(int(random.choice(fidx)),random.randrange(p)) for _ in range(5)]
    L=S.line_through(K,pairs,p,D)
    if L is None: continue
    lines+=1
    res,acc,_,_=scan.classify(K,free,Ts,*L,p,[q for q,_ in pairs])
    pz={z for _,z in pairs}
    for n,z in acc:
        o=max(len(set(Ts[n])&set(Ts[q])) for q,_ in pairs)
        if o==4:
            if z in pz: same+=1
            else: new+=1
print(f"p={p}: lines {lines}; overlap-4 accidents/line: same challenge {same/lines:.4f}, new challenge {new/lines:.4f}",flush=True)
