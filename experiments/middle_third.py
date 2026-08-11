import math
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
print("sign(sigma_c) = (-1)^nu(c),  nu(c) = #{j<m : (c*omega^j mod p)/p in (1/3,2/3)}  -- the MIDDLE THIRD")
allok=True; stats=[]
for p in [97,353,881,1153,2113,3889,9377]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); ok=True; nus=[]
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u)}
        v=1.0; nu=0
        for j in range(m):
            x=((t*pw[j])%p)/p
            v*=1+2*math.cos(2*math.pi*x)
            if 1/3<x<2/3: nu+=1
        nus.append(nu)
        if (v<0) != (nu%2==1): ok=False
    even=sum(1 for n in nus if n%2==0)
    stats.append((p,len(nus),even,len(nus)-even))
    allok&=ok
    print(f"  p={p:>5}: sign law holds for every coset: {ok}   #cosets={len(nus)}  even-nu={even} odd-nu={len(nus)-even}  balance={even-(len(nus)-even):+d}")
print(f"\nALL PRIMES: {allok}")
print("balance = (#even nu) - (#odd nu): the wall needs this near-balanced (signed cancellation)")
