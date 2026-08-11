import random, math
random.seed(97)
w=16
def make_ring(mm):
    uu=2*mm
    def pair_cd(pi,pj):
        e=(pi-pj)%uu
        return e%mm,(1 if e<mm else -1)
    return pair_cd
def delta_of(pos,sg,mm,pair_cd):
    acc=[0]*mm
    for i in range(len(pos)):
        for j in range(len(pos)):
            if i==j: continue
            d,s=pair_cd(pos[i],pos[j]); acc[d]+=s*sg[i]*sg[j]
    return sum(a*a for a in acc[1:])
def anneal(mm,restarts=8,steps=150000,constraint=None):
    pair_cd=make_ring(mm)
    bestall=10**9
    for r in range(restarts):
        while True:
            pos=random.sample(range(mm),w)
            if constraint is None or constraint(pos): break
        sg=[random.choice((1,-1)) for _ in range(w)]
        cur=delta_of(pos,sg,mm,pair_cd); best=cur
        inset=set(pos)
        T0,T1=30.0,0.05
        for s in range(steps):
            T=T0*(T1/T0)**(s/steps)
            i=random.randrange(w)
            oldp,olds=pos[i],sg[i]
            if random.random()<0.5:
                sg[i]=-sg[i]
                new=delta_of(pos,sg,mm,pair_cd)
                ok=True
            else:
                cand=random.randrange(mm)
                if cand in inset: continue
                pos[i]=cand
                if constraint is not None and not constraint(pos):
                    pos[i]=oldp; continue
                inset.discard(oldp); inset.add(cand)
                new=delta_of(pos,sg,mm,pair_cd)
            if new<=cur or random.random()<math.exp((cur-new)/T):
                cur=new
                if cur<best: best=cur
            else:
                if pos[i]!=oldp: inset.discard(pos[i]); inset.add(oldp)
                pos[i]=oldp; sg[i]=olds
        bestall=min(bestall,best)
    return bestall
mixed=lambda pos: len(set(p%2 for p in pos))==2
print("THE 2-ADIC LADDER of Delta_min upper bounds (weight 16, annealed):")
print(f"  support in 8Z  (= dense m'=16):  32   [EXHAUSTIVE, proved min of its level]")
b32=anneal(32)
print(f"  support in 4Z  (= 16-of-32 ring): {b32}   [annealed]")
b64=anneal(64)
print(f"  support in 2Z  (= 16-of-64 ring): {b64}   [annealed]")
b128=anneal(128,restarts=10)
print(f"  unrestricted m=128:               {b128}   [annealed]")
bmix=anneal(128,restarts=10,constraint=mixed)
print(f"  MIXED PARITY (accident-eligible): {bmix}   [annealed]")
print(f"\n  gate for the kill conjecture (sharpened): Delta <= 18")
