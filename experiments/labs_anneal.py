import random, math
random.seed(23)
m=128; u=256; w=16
# incremental annealer: maintain acc[d]; pair (i,j) contributes s*sg_i*sg_j at d
def pair_cd(pi,pj):
    e=(pi-pj)%u
    return e%m, (1 if e<m else -1)
def full_acc(sup,sg):
    acc=[0]*m
    for i in range(w):
        for j in range(w):
            if i==j: continue
            d,s=pair_cd(sup[i],sup[j]); acc[d]+=s*sg[i]*sg[j]
    return acc
def dsum(acc): return sum(a*a for a in acc[1:])
def remove_i(acc,sup,sg,i):
    for j in range(w):
        if j==i: continue
        d,s=pair_cd(sup[i],sup[j]); acc[d]-=s*sg[i]*sg[j]
        d,s=pair_cd(sup[j],sup[i]); acc[d]-=s*sg[j]*sg[i]
def add_i(acc,sup,sg,i):
    for j in range(w):
        if j==i: continue
        d,s=pair_cd(sup[i],sup[j]); acc[d]+=s*sg[i]*sg[j]
        d,s=pair_cd(sup[j],sup[i]); acc[d]+=s*sg[j]*sg[i]
def anneal(steps=250000,T0=40.0,T1=0.05):
    sup=random.sample(range(m),w); sg=[random.choice((1,-1)) for _ in range(w)]
    inset=set(sup)
    acc=full_acc(sup,sg); cur=dsum(acc)
    best=cur; bstate=(sup[:],sg[:])
    for s in range(steps):
        T=T0*(T1/T0)**(s/steps)
        i=random.randrange(w)
        remove_i(acc,sup,sg,i)
        oldp,olds=sup[i],sg[i]
        if random.random()<0.5:
            sg[i]=-sg[i]
        else:
            cand=random.randrange(m)
            if cand in inset:
                add_i(acc,sup,sg,i); continue
            inset.discard(oldp); inset.add(cand); sup[i]=cand
        add_i(acc,sup,sg,i)
        new=dsum(acc)
        if new<=cur or random.random()<math.exp((cur-new)/T):
            cur=new
            if cur<best: best=cur; bstate=(sup[:],sg[:])
        else:
            remove_i(acc,sup,sg,i)
            if sup[i]!=oldp: inset.discard(sup[i]); inset.add(oldp)
            sup[i]=oldp; sg[i]=olds
            add_i(acc,sup,sg,i)
    return best,bstate
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=v[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        prod=negmulmod(cur,neg,mm)
        cur=[prod[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def v2(n):
    t=0
    while n%2==0: n//=2; t+=1
    return t,n
print("annealing min Delta over weight-16 ternary negacyclic vectors, m=128:")
res=[]; best_overall=None
for r in range(10):
    b,st=anneal()
    res.append(b)
    if best_overall is None or b<best_overall[0]: best_overall=(b,st)
print("  best per restart:",sorted(res))
b,(sup,sg)=best_overall
print(f"  BEST Delta found = {b}   (t=1 gate 151, t=2 gate 71, t=3 gate 19)")
for lbl,(bb,(ss,gg)) in [("best",best_overall)]:
    v=[0]*m
    for i,p_ in enumerate(ss): v[p_]=gg[i]
    N=tower_norm(v); t,odd=v2(abs(N))
    q=odd; facs=[]
    d=3
    while d*d<=q and d<200000:
        while q%d==0: facs.append(d); q//=d
        d+=2
    print(f"  {lbl}: |N| = 2^{t} * odd, log2|N| = {math.log2(abs(N)):.1f}, odd-part small factors {facs}, cofactor {'prime-ish '+str(q) if q>1 else '1'} ({q.bit_length() if q>1 else 0} bits)")
