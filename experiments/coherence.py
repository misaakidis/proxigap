import math, itertools
# exact constants: alpha = mass of f outside middle third, beta = -(mass inside)
beta = math.sqrt(3)/math.pi - 1/3      # = -int_{1/3}^{2/3} f
alpha = 2/3 + math.sqrt(3)/math.pi     # = int_outside f
C = 1+2*(math.sqrt(3)/math.pi-1/3)
print(f"alpha = 2/3 + sqrt3/pi = {alpha:.6f}   beta = sqrt3/pi - 1/3 = {beta:.6f}")
print(f"  alpha - beta = {alpha-beta:.10f}   (should be 1: the mean, Kronecker)")
print(f"  alpha + beta = {alpha+beta:.10f}   (should be C = {C:.10f}: Thm 80 growth constant)")
print(f"  => the ENTIRE cancellation is the binomial (alpha-beta)^m vs (alpha+beta)^m\n")
m=128; u=256; lp=252.15; B=10.0
print(f"critical rung m={m}, per-coset budget B = 2^{B:.0f}:")
print(f"  no cancellation   (alpha+beta)^m = C^m      = 2^{m*math.log2(C):8.1f}  -> {m*math.log2(C)-B:+6.1f} bits vs budget")
print(f"  nu=0 stratum only  alpha^m                  = 2^{m*math.log2(alpha):8.1f}  -> {m*math.log2(alpha)-B:+6.1f} bits vs budget")
print(f"  full cancellation (alpha-beta)^m = 1        = 2^{0:8.1f}  -> {0-B:+6.1f} bits vs budget")
print(f"  (deficit C^m/B = 2^{m*math.log2(C)-B:.1f} reproduces the banked 56.8-bit deficit)\n")

# empirical stratum decomposition at u=16
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u16=16; m16=8
print(f"u=16 stratum check: sum over cosets with nu(c)=k of sigma_c, vs |G| C(m,k)(-beta)^k alpha^(m-k)")
for p in [3889,9377,20161]:
    om=next(c for c in range(2,p) if order(c,p)==u16)
    pw=[pow(om,j,p) for j in range(m16)]
    seen=set(); strat={}; nG=0
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u16)}
        nG+=1
        s=1.0; nu=0
        for j in range(m16):
            x=((t*pw[j])%p)/p
            s*=1+2*math.cos(2*math.pi*x)
            if 1/3<x<2/3: nu+=1
        strat[nu]=strat.get(nu,0.0)+s
    tot=sum(strat.values())
    pos=sum(v for k,v in strat.items() if k%2==0)
    print(f"  p={p:>6} |G|={nG:>4}: total={tot:9.1f}  nu=0 stratum={strat.get(0,0):9.1f} (pred {nG*alpha**m16:9.1f})  sum|strata|={sum(abs(v) for v in strat.values()):10.1f}")
    print(f"          even-nu (positive) total={pos:10.1f}   odd-nu (negative) total={tot-pos:10.1f}   ratio |pos|/|tot|={abs(pos/tot):7.1f}")
