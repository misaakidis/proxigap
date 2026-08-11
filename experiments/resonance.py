import math, itertools, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
def isp(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=16;m=8
print("RESONANCE PROBE: resonator on the binary sub-box A = {S(v): v in {0,1}^m}")
print("predicted exact ratio (sum_{c!=0} sigma_c |R|^2)/(sum_{c!=0}|R|^2) = |A|(p-3^m)/(p-|A|)\n")
print(f"{'p':>7} {'ratio measured':>15} {'ratio predicted':>16} {'match':>6} {'max sigma':>10} {'max>=ratio':>11} {'|A|':>5}")
for p in [9377,12097,15361,17921,20161]:
    if not isp(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    A=sorted({sum(bi*a for bi,a in zip(b,pw))%p for b in itertools.product((0,1),repeat=m)})
    E=[cmath.exp(2j*math.pi*k/p) for k in range(p)]
    num=0.0; den=0.0; mx=-1e18
    for c in range(1,p):
        R=0j
        for n in A: R+=E[(c*n)%p]
        w=(R.real*R.real+R.imag*R.imag)
        s=1.0
        for j in range(m): s*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        num+=s*w; den+=w; mx=max(mx,s)
    ratio=num/den
    pred=len(A)*(p-3**m)/(p-len(A))
    print(f"{p:>7} {ratio:>15.3f} {pred:>16.3f} {str(abs(ratio-pred)<1e-5*max(1,abs(pred))):>6} {mx:>10.1f} {str(mx>=ratio-1e-6):>11} {len(A):>5}")
m2=128; lp=252.15; cap=m2*math.log2(3)
print(f"\ncritical rung m={m2}: resonance forces max sigma_c >= 2^m (1-2^-49) = 2^{m2}")
print(f"  hard cap 3^m = 2^{cap:.1f}  -> resonance sits {cap-m2:.1f} bits BELOW the cap")
print(f"  trace budget = 2^{lp+10-8:.1f} -> resonance sits {lp+2-m2:.1f} bits below the budget")
