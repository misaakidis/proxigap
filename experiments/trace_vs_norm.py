import math
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

u=16; m=8
print(f"{'p':>6} {'#cos':>5} {'Tr':>7} {'mean':>8} {'max':>10} {'max/Tr':>7} {'#|s|>1':>7} {'logavg':>8} {'N_pred':>7}")
for p in [97,113,193,241,257,337,353,401,433,449,577,881,1153,1201,1409,1889,2113,2657,3041,3889]:
    if not is_prime(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); sig=[]
    for t in range(1,p):
        if t in seen: continue
        orb={(t*pow(om,k,p))%p for k in range(u)}
        seen|=orb
        v=1.0
        for j in range(m): v*= 1+2*math.cos(2*math.pi*((t*pw[j])%p)/p)
        sig.append(v)
    Tr=sum(sig); ncos=len(sig)
    mx=max(sig,key=abs)
    logavg=sum(math.log(abs(s)) for s in sig)/ncos
    N=(p*0+ (3**m+u*round(Tr))/p)-1
    big=sum(1 for s in sig if abs(s)>1)
    print(f"{p:>6} {ncos:>5} {round(Tr):>7} {Tr/ncos:>8.2f} {mx:>10.1f} {abs(mx/Tr) if Tr else 0:>7.2f} {big:>7} {logavg:>8.4f} {N:>7.1f}")
print()
print("KEY: logavg = (1/#cos) sum log|sigma_c| -> should be ~0 since Norm = +-1 (Habegger/Duke's quantity)")
print("     the trace is NOT controlled by it: arithmetic mean >> geometric mean when one conjugate is large")
