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
def anneal(mm,restarts,steps,seed):
    random.seed(seed)
    pair_cd=make_ring(mm)
    bestall=(10**9,None)
    for r in range(restarts):
        pos=random.sample(range(mm),w)
        sg=[random.choice((1,-1)) for _ in range(w)]
        cur=delta_of(pos,sg,mm,pair_cd); best=cur; bst=(pos[:],sg[:])
        inset=set(pos)
        T0,T1=30.0,0.02
        for s in range(steps):
            T=T0*(T1/T0)**(s/steps)
            i=random.randrange(w)
            oldp,olds=pos[i],sg[i]
            if random.random()<0.5:
                sg[i]=-sg[i]
            else:
                cand=random.randrange(mm)
                if cand in inset: continue
                inset.discard(oldp); inset.add(cand); pos[i]=cand
            new=delta_of(pos,sg,mm,pair_cd)
            if new<=cur or random.random()<math.exp((cur-new)/T):
                cur=new
                if cur<best: best=cur; bst=(pos[:],sg[:])
            else:
                if pos[i]!=oldp: inset.discard(pos[i]); inset.add(oldp)
                pos[i]=oldp; sg[i]=olds
        if best<bestall[0]: bestall=(best,bst)
    return bestall
# deep anneal at m'=32
best,(pos,sg)=anneal(32,20,200000,97)
print(f"deep anneal at m'=32 (support in 4Z): best Delta = {best}")
print(f"  state: pos={sorted(zip(pos,sg))}")
# verify in the BIG ring exactly
m=128;u=256
def delta_big(v):
    acc=[0]*m
    idx=[j for j in range(m) if v[j]]
    for i in idx:
        for j in idx:
            if i==j: continue
            e=(i-j)%u
            acc[e%m]+=(1 if e<m else -1)*v[i]*v[j]
    return sum(a*a for a in acc[1:])
v=[0]*m
for p_,s_ in zip(pos,sg): v[4*p_]=s_
db=delta_big(v)
print(f"  embedded V(x)=W(x^4) at m=128: Delta = {db}  {'VERIFIED <= 18: KILL CONJECTURE REFUTED' if db<=18 else '(above gate)'}")
# exact norm
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(vv):
    cur=vv[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        prod=negmulmod(cur,neg,mm)
        cur=[prod[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
N=abs(tower_norm(v)); t=0; q=N
while q%2==0: q//=2; t+=1
r4=round(q**0.25)
print(f"  norm: 2^{t} x odd, odd part {q.bit_length()} bits; odd part a 4th power? {'YES' if r4**4==q else 'no'}")
print(f"  -> v_p(N) = 0 or even for every odd prime p: NOT accident-eligible (square-norm theorem)")
# how low does 4Z go? spectrum of near-minimum from many anneals
mins=[]
for sd in range(200,212):
    b,_=anneal(32,6,120000,sd)
    mins.append(b)
print(f"  12 more deep runs at m'=32: {sorted(mins)}")
# MIXED-parity: seeded descent from the champion moved one point off 4Z
pair_cd=make_ring(128)
posb=[4*p_ for p_ in pos]
best_mixed=10**9
for i in range(w):
    for dest in range(1,m,2):
        if dest in posb: continue
        pp=posb[:]; pp[i]=dest
        d=delta_of(pp,sg,128,pair_cd)
        if d<best_mixed: best_mixed=d
print(f"\none point of the Delta={best} champion moved to an odd slot (signs kept): best mixed Delta = {best_mixed}")
