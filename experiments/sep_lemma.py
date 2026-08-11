import itertools, math
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=list(itertools.product((-1,0,1),repeat=8))
def accidents(p,om,cap=40):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H: A.setdefault(sum(h[i]*pw[i] for i in range(8))%p,[]).append(h)
    out=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        for g in A.get(r,[]):
            v=tuple(list(g)+list(h))
            if any(v): out.append(v)
            if len(out)>=cap: return out
    return out
print("SEPARATION LEMMA: accidents v!=v' have ||v-v'||_2^2 >= p^(2/m).  Also product floors (k-point).")
print(f"'p #acc floor min_diff2 holds'")
for p in [x for x in range(20000,60000) if (x-1)%u==0 and isp(x)][::7][:8]:
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    accs=accidents(p,om,cap=30)
    if len(accs)<2: continue
    floor=p**(2.0/m)
    mind=10**9
    for i in range(len(accs)):
        for j in range(i+1,len(accs)):
            d2=sum((accs[i][k]-accs[j][k])**2 for k in range(m))
            if 0<d2<mind: mind=d2
    print(f"{p:>7} {len(accs):>5} {floor:>13.2f} {mind:>15d} {'YES' if mind>=floor-1e-9 else 'NO!':>6}")
