exec(open("codim1.py").read().split("rng=random.Random(2)")[0])
exec(open("codim1b.py").read().split("for m in (6,):")[0].split("rng=random.Random(4)")[1].split('print("antipodal')[0]) if False else None
def census2(s0,s1):
    gs=set(); ga=set(); ca=0; aset={E for E,_ in anti}; nb=0
    for E,f in pats:
        a0,a1=row(f,s0,0),row(f,s0,1); b0,b1=row(f,s1,0),row(f,s1,1)
        if b0==0 and b1==0:
            ca+= (a0==0 and a1==0); continue
        if (a0*b1-a1*b0)%p==0:
            gm=(-(a0 if b0 else a1)*pow(b0 if b0 else b1,-1,p))%p
            gs.add(gm); nb+=1
            if E in aset: ga.add(gm)
    return nb,len(gs),len(ga),ca
rng=random.Random(4)
def force_free(chosen,s1):
    rows=[]
    for E,f in chosen:
        r=[0]*L; b0,b1=row(f,s1,0),row(f,s1,1)
        for i in range(d+1):
            r[i]=(r[i]+f[i]*b1)%p; r[1+i]=(r[1+i]-f[i]*b0)%p
        rows.append(r)
    ns=nullspace(rows,L); c=[rng.randrange(p) for _ in ns]
    return [sum(ci*x[k] for ci,x in zip(c,ns))%p for k in range(L)]
print("(bad patterns, distinct gamma, distinct gamma on antipodal, CA)")
for m in (6,7):
    print("antipodal forced",m,[census2(*forced_line(rng.sample(anti,m),rng)[:2]) for _ in range(8)])
print("random forced 7",[census2(*forced_line(rng.sample(pats,7),rng)[:2]) for _ in range(8)])
out=[]
for _ in range(12):
    s1=[rng.randrange(p) for _ in range(L)]; out.append(census2(force_free(rng.sample(pats,6),s1),s1))
print("random s1 + 6 random, gamma free",out)
