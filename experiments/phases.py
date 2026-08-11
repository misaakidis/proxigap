import math, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=16;m=8;P3=3**m
alpha=2/3+math.sqrt(3)/math.pi; beta=math.sqrt(3)/math.pi-1/3
print("TWO PHASE SOURCES:  W(t) = sum_c |sigma_c| exp(i(theta_c + t L_c))")
print("  theta_c = pi*nu(c) : ARITHMETIC phase (middle-third carry parity)")
print("  t L_c              : ANALYTIC phase (Mellin parameter)")
print("At t=0 ALL analytic phases are 1 -- t=0 is the MAXIMALLY RESONANT point.")
print("Only the arithmetic phase cancels there.\n")
print("Generating function F(z) = sum_c z^{nu(c)} |sigma_c| :  F(1)=||a||_1 (trivial), F(-1)=Tr (THE WALL)")
print("model: F(z) = |G| (alpha + z beta)^m\n")
for p in [20161,105761]:
    if not isp(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=bytearray(p); dat=[]
    for c in range(1,p):
        if seen[c]: continue
        x=c
        for k in range(u):
            seen[x]=1; x=(x*om)%p
        v=1.0; nu=0
        for j in range(m):
            xx=((c*pw[j])%p)/p
            v*=1+2*math.cos(2*math.pi*xx)
            if 1/3<xx<2/3: nu+=1
        dat.append((abs(v),nu))
    nG=len(dat)
    print(f"p={p}  |G|={nG}")
    print(f"   {'arg(z)/pi':>10} {'|F(z)|':>12} {'model |G||a+zb|^m':>19} {'ratio':>7}")
    for k in range(7):
        th=math.pi*k/6
        z=cmath.exp(1j*th)
        F=sum(A*(z**nu) for A,nu in dat)
        mod=nG*abs(alpha+z*beta)**m
        print(f"   {k/6:>10.3f} {abs(F):>12.1f} {mod:>19.1f} {abs(F)/mod:>7.3f}")
    Tr=sum(A*((-1)**nu) for A,nu in dat)
    print(f"   z=-1 exactly: F(-1)={Tr:.1f}   model |G|(a-b)^m = {nG:.1f}   forced value (p-3^m)/u = {(p-P3)/u:.1f}")
    print()
