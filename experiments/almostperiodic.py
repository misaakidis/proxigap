import math, cmath, random
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
print("Kronecker test: does max_{|t|<=T}|W(t)| grow toward ||a||_1 = sum|sigma_c| as T grows?")
print("(if yes, the GLOBAL sup-vs-RMS route is dead: sup/RMS = ||a||_1/||a||_2)\n")
random.seed(7)
for p in [9377,20161]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); S=[]
    for c in range(1,p):
        if c in seen: continue
        seen|={(c*pow(om,k,p))%p for k in range(u)}
        v=1.0
        for j in range(m): v*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        S.append(v)
    L=[math.log(abs(v)) for v in S]
    l1=sum(abs(v) for v in S); l2=math.sqrt(sum(v*v for v in S))
    print(f"p={p}: |G|={len(S)}  ||a||_1={l1:.0f}  ||a||_2={l2:.0f}  ratio ||a||_1/||a||_2 = {l1/l2:.2f}")
    for T in [1e2,1e3,1e4,1e5,1e6]:
        mx=0.0
        for _ in range(60000):
            t=random.uniform(-T,T)
            W=sum(S[k]*cmath.exp(1j*t*L[k]) for k in range(len(S)))
            a=abs(W)
            if a>mx: mx=a
        print(f"    T={T:8.0e}: max|W| = {mx:9.0f}   /||a||_2 = {mx/l2:6.2f}   /||a||_1 = {mx/l1:.3f}")
    print()
m2=128
C=1+2*(math.sqrt(3)/math.pi-1/3)
lG=244.15
r=0.5*lG + m2*math.log2(C) - 0.5*m2*math.log2(3)
print(f"critical rung: ||a||_1/||a||_2 = sqrt|G|*(C/sqrt3)^m = 2^{r:.1f}")
print(f"  allowance 2^30.6  ->  global sup-vs-RMS route fails by {r-30.6:.1f} bits (= the recurring deficit)")
