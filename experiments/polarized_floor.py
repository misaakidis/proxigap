import itertools, math, random
random.seed(13)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=list(itertools.product((-1,0,1),repeat=8))
def find_accidents(p,om,cap=40):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H:
        r=sum(h[i]*pw[i] for i in range(8))%p
        A.setdefault(r,[]).append(h)
    out=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        if r in A:
            for g in A[r]:
                v=list(g)+list(h)
                if any(v):
                    out.append(v)
                    if len(out)>=cap: return out
    return out
def crosscorr(v,vp):     # negacyclic cross-correlation c_d = <v, S^d v'>
    c=[0]*m
    for d in range(m):
        s=0
        for j in range(m):
            k=(j-d)%m
            sign=-1 if j-d<0 else 1   # wrap through x^m = -1
            s+=v[j]*vp[k]*sign
        c[d]=s
    return c
print("THE POLARIZED FLOOR at u=32: for accident v and ANY nonzero ternary v',")
print("  c(v,v') lies in the kernel lattice, and (1/m) sum x*x' >= p^(2/m)\n")
import cmath
Z=[cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)]
def profile(v):
    return [abs(sum(v[j]*z**j for j in range(m)))**2 for z in Z]
tested=0;kernel_ok=0;floor_ok=0;min_margin=1e9
for p in (32993,51137,55009,56417):
    if not isp(p) or (p-1)%u: continue
    for g in range(2,p):
        c0=pow(g,(p-1)//u,p)
        if c0!=1 and pow(c0,u//2,p)!=1: om=c0; break
    accs=find_accidents(p,om,cap=6)
    floor=p**(2.0/m)
    for v in accs[:4]:
        x=profile(v)
        for trial in range(60):
            wp=random.randint(1,10)
            vp=[0]*m
            for j in random.sample(range(m),wp): vp[j]=random.choice((1,-1))
            c=crosscorr(v,vp)
            # kernel check: sum c_d om^d = 0 mod p
            ker=sum(c[d]*pow(om,d,p) for d in range(m))%p==0
            xp=profile(vp)
            ov=sum(a*b for a,b in zip(x,xp))/m
            tested+=1; kernel_ok+=ker; floor_ok+=(ov>=floor-1e-6)
            marg=ov/floor
            if marg<min_margin: min_margin=marg; argmin=(p,sum(map(abs,v)),wp,round(ov,2),round(floor,2))
print(f"pairs tested: {tested}")
print(f"  c(v,v') in kernel lattice: {kernel_ok}/{tested}")
print(f"  overlap >= p^(2/m):        {floor_ok}/{tested}")
print(f"  minimum margin overlap/floor = {min_margin:.3f}  at (p,w,w',overlap,floor)={argmin}")
