import math, cmath, statistics
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=16; m=8
print("Is the carry-parity sign eps_c a character? corr with Legendre chi, and direct cancellation.")
print(f"{'p':>7} {'|G|':>6} {'<eps*chi>':>10} {'|Tr|/RMS':>9} {'sqrt|G|/RMS':>11} {'exponent':>9}")
for p in [x for x in range(30000,200000) if (x-1)%32==0 and isp(x)][::11][:12]:
    # generator
    fac=[]; t=p-1; d=2
    while d*d<=t:
        if t%d==0:
            fac.append(d)
            while t%d==0: t//=d
        d+=1
    if t>1: fac.append(t)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): break
    om=pow(g,(p-1)//u,p)
    # cosets of <om> in (Z/p)*: representatives = g^i for i in 0..(p-1)/u - 1
    Gsize=(p-1)//u
    sig=[]; eps=[]; chi=[]
    for i in range(Gsize):
        c=pow(g,i,p)
        s=1.0
        for j in range(m):
            cc=c*pow(om,j,p)%p
            s*=(1+2*math.cos(2*math.pi*cc/p))
        sig.append(s); eps.append(1 if s>=0 else -1)
        chi.append(1 if pow(c,(p-1)//2,p)==1 else -1)
    ec=sum(e*ch for e,ch in zip(eps,chi))/Gsize
    Tr=sum(sig); RMS=math.sqrt(sum(s*s for s in sig))
    ratio=abs(Tr)/RMS if RMS>0 else 0
    expo=math.log(abs(Tr))/math.log(Gsize) if abs(Tr)>1 else 0
    print(f"{p:>7} {Gsize:>6} {ec:>+10.4f} {ratio:>9.4f} {math.sqrt(Gsize)/RMS:>11.4f} {expo:>9.4f}")
print()
print("<eps*chi> ~ +-1 => eps IS the Legendre character (route: Weil/Burgess on Tr = sum chi(c)|sig_c|)")
print("<eps*chi> ~ 0   => eps is NOT chi; exponent = log|Tr|/log|G|: 0.5 would be sqrt-cancellation")
