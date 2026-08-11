import math, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
print("W(t) := sum_c sigma_c |sigma_c|^{it};  W(0) = Tr(eta) = THE WALL.")
print("Mean-square identity: (1/2T)int|W|^2 -> sum_c sigma_c^2 = Tr(eta^2)  [distinct magnitudes]")
print("So RMS_t|W(t)| = sqrt(Tr(eta^2)) EXACTLY -- and the wall is: is t=0 exceptional?\n")
print(f"{'p':>7} {'|G|':>5} {'W(0)=Tr':>9} {'sqrt(sum s^2)':>13} {'|W(0)|/RMS':>11} {'RMSmeas/pred':>13} {'max_t|W|/RMS':>13}")
for p in [3889,9377,20161,28001]:
    if any(p%d==0 for d in range(3,int(p**.5)+1,2)) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); S=[]
    for c in range(1,p):
        if c in seen: continue
        seen|={(c*pow(om,k,p))%p for k in range(u)}
        v=1.0
        for j in range(m): v*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        S.append(v)
    nG=len(S); L=[math.log(abs(v)) for v in S]
    Tr=sum(S); M2=sum(v*v for v in S); rmspred=math.sqrt(M2)
    T=300.0; K=6000; acc=0.0; mx=0.0
    for i in range(K):
        t=-T+2*T*(i+0.5)/K
        W=sum(S[k]*cmath.exp(1j*t*L[k]) for k in range(nG))
        a=abs(W); acc+=a*a; mx=max(mx,a)
    rmsmeas=math.sqrt(acc/K)
    print(f"{p:>7} {nG:>5} {Tr:>9.1f} {rmspred:>13.1f} {abs(Tr)/rmspred:>11.3f} {rmsmeas/rmspred:>13.3f} {mx/rmspred:>13.2f}")
print("\n|W(0)|/RMS ~ O(1) and <1 => t=0 is TYPICAL, not exceptional -- the wall's shape, measured.")
