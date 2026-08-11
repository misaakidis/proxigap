import itertools, math, statistics
gam=0.5772156649015329; EG=math.exp(gam)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=[(h,sum(1 for x in h if x)) for h in itertools.product((-1,0,1),repeat=8)]
R=[]
for p in range(97,60000):
    if (p-1)%u or not isp(p): continue
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h,wt in H:
        r=sum(h[i]*pw[i] for i in range(8))%p
        if r not in A or A[r]>wt: A[r]=wt
    wmin=99
    for h,wt in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        if r in A:
            t=A[r]+wt
            if t and t<wmin: wmin=t
    if wmin==99: continue
    R.append((p,wmin,wmin/p**(2.0/m)))
rs=[r for _,_,r in R]
print(f"n={len(R)}   ratio  w_min / p^(2/m):")
print(f"  min={min(rs):.3f}  q10={statistics.quantiles(rs,n=10)[0]:.3f}  median={statistics.median(rs):.3f}  mean={statistics.mean(rs):.3f}  q90={statistics.quantiles(rs,n=10)[8]:.3f}  max={max(rs):.3f}")
print(f"  e^gamma = {EG:.4f}")
lo=min(R,key=lambda t:t[2]); print(f"  tightest: p={lo[0]} w_min={lo[1]} floor={lo[0]**(2.0/m):.3f} ratio={lo[2]:.3f}")
# trend in p
for a,b in ((97,5000),(5000,15000),(15000,30000),(30000,60000)):
    s=[r for p,w,r in R if a<=p<b]
    if s: print(f"  p in [{a},{b}): n={len(s)} median ratio={statistics.median(s):.3f} min={min(s):.3f}")
