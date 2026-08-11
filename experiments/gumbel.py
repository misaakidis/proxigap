import math
# (1) the log-variance v0 = int_0^1 log^2|1+2cos(2 pi x)| dx  (log-mean is 0 by Kronecker)
n=2_000_000; s=0.0; s1=0.0
for i in range(n):
    x=(i+0.5)/n
    l=math.log(abs(1+2*math.cos(2*math.pi*x)))
    s+=l*l; s1+=l
v0=s/n
print(f"v0 = int log^2|f| = {v0:.6f}   (check int log|f| = {s1/n:.2e} ~ 0, Kronecker)")
print(f"lognormal-moment guess 2 ln C = {2*math.log(1+2*(math.sqrt(3)/math.pi-1/3)):.6f}   (need not match)")

# (2) the extreme-value threshold at the critical rung
m=128; u=256; lp=252.15; B=10.0
lnG=(lp-8)*math.log(2)
gumbel=math.sqrt(2*v0*m*lnG)/math.log(2)   # bits
budget=lp+B-8
print(f"\ncritical rung: predicted max log2|sigma_c| (Gumbel) = sqrt(2 v0 m ln|G|) = {gumbel:.1f} bits")
print(f"               trace budget log2(p B / u)            = {budget:.1f} bits")
print(f"               difference = {gumbel-budget:+.1f} bits")

# (3) verify the lognormal/Gumbel model at u=16 against measured max|sigma|
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u16=16;m16=8
print(f"\nu=16 check: predicted max log|sigma| = sqrt(2 v0 m ln|G|) vs measured")
for p in [881,3889,9377,12097]:
    om=next(c for c in range(2,p) if order(c,p)==u16)
    pw=[pow(om,j,p) for j in range(m16)]
    seen=set(); mx=0.0
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u16)}
        v=1.0
        for j in range(m16): v*=1+2*math.cos(2*math.pi*((t*pw[j])%p)/p)
        mx=max(mx,abs(v))
    nG=(p-1)//u16
    pred=math.sqrt(2*v0*m16*math.log(nG))
    print(f"  p={p:>6}: measured max|sigma|={mx:8.1f} (log={math.log(mx):5.2f} nats)  Gumbel pred={pred:5.2f} nats  ratio={math.log(mx)/pred:.2f}")

# (4) is the carry sign multiplicative? eps(c1 c2) =? eps(c1) eps(c2)
print(f"\nsign multiplicativity test (eps a character of G?):")
for p in [353,881]:
    om=next(c for c in range(2,p) if order(c,p)==u16)
    pw=[pow(om,j,p) for j in range(m16)]
    def eps(c):
        d=0
        for j in range(m16): d+=(3*((c*pw[j])%p))//p
        return (-1)**(d%2)
    viol=0; tot=0
    import random
    random.seed(2)
    for _ in range(400):
        c1=random.randrange(1,p); c2=random.randrange(1,p)
        tot+=1
        if eps((c1*c2)%p)!=eps(c1)*eps(c2): viol+=1
    print(f"  p={p}: violations {viol}/{tot}  -> {'CHARACTER' if viol==0 else 'NOT a character'}")
