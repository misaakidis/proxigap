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
u=16;m=8
# model constant: E|f| = int_0^1 |1+2cos 2pi x| dx = 1 + 2(sqrt3/pi - 1/3)
C=1+2*(math.sqrt(3)/math.pi-1/3)
print(f"model: E|f| = 1+2(sqrt3/pi-1/3) = {C:.5f}   log2 = {math.log2(C):.5f}   predicts mean|sigma| = C^m = {C**m:.2f} at m={m}")
print(f"       E log|f| = 0 exactly (Mahler measure of 1+x+x^2 is 1 -- CYCLOTOMIC) => Norm = +-1, log-avg = 0\n")
print(f"{'p':>6} {'#cos':>5} {'mean|s|':>8} {'cycles':>7} {'cyc len':>18} {'all cycle prods=+1':>19}")
for p in [353,881,2113,3889,6689,9377,12097]:
    if not is_prime(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    def sig(c):
        r=1.0
        for j in range(m): r*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        return r
    # coset reps
    seen=set(); reps=[]
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u)}
        reps.append(t)
    # canonical coset id
    cid={}
    for r in reps:
        for k in range(u): cid[(r*pow(om,k,p))%p]=r
    S={r:sig(r) for r in reps}
    # x3 cycles on G
    left=set(reps); cyc=[]; ok=True
    while left:
        c=next(iter(left)); cycle=[]; x=c
        while True:
            cycle.append(x); left.discard(x)
            x=cid[(3*x)%p]
            if x==c: break
        pr=1.0
        for y in cycle: pr*=S[y]
        if abs(pr-1)>1e-6: ok=False
        cyc.append(len(cycle))
    mean=sum(abs(S[r]) for r in reps)/len(reps)
    print(f"{p:>6} {len(reps):>5} {mean:>8.2f} {len(cyc):>7} {str(sorted(set(cyc))):>18} {str(ok):>19}")
