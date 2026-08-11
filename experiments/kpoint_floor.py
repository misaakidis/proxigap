import itertools, cmath, random
random.seed(6)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=list(itertools.product((-1,0,1),repeat=8))
Z=[cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)]
def profile(v): return [abs(sum(v[j]*z**j for j in range(m)))**2 for z in Z]
def accidents(p,om,cap=12):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H: A.setdefault(sum(h[i]*pw[i] for i in range(8))%p,[]).append(h)
    out=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        for g in A.get(r,[]):
            v=list(g)+list(h)
            if any(v):
                out.append(v)
                if len(out)>=cap: return out
    return out
print("THE k-POINT POLARIZED FLOOR: (1/m) sum_zeta prod_i x_i >= p^(2k/m), any k accidents of one ideal")
print(f"{'p':>7} {'k':>3} {'floor p^(k/8)':>14} {'min over 60 k-tuples':>22} {'margin':>8}")
for p in (32993,51137):
    if not isp(p): continue
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    accs=accidents(p,om)
    profs=[profile(v) for v in accs]
    for k in (2,3,4):
        floor=p**(k/8.0)
        mn=1e30
        for _ in range(60):
            idx=[random.randrange(len(profs)) for _ in range(k)]
            val=sum(1.0 for _ in range(1))
            s=0.0
            for b in range(m):
                pr=1.0
                for i in idx: pr*=profs[i][b]
                s+=pr
            s/=m
            if s<mn: mn=s
        print(f"{p:>7} {k:>3} {floor:>14.1f} {mn:>22.1f} {mn/floor:>8.2f}x")
