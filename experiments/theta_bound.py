import math, itertools
from collections import Counter
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def Ncount(p,om,m):
    h=m//2
    pw=[pow(om,j,p) for j in range(m)]
    A=Counter()
    for v in itertools.product((-1,0,1),repeat=h):
        A[sum(v[j]*pw[j] for j in range(h))%p]+=1
    N=0
    for v in itertools.product((-1,0,1),repeat=h):
        s=sum(v[j]*pw[h+j] for j in range(h))%p
        c=A.get((-s)%p)
        if c: N+=c
    return N-1
def theta_dual(p,om,m,s):
    """Theta_{p*}(1/s) = sum_{y in p*} exp(-pi s^2 |y|^2), exact to k in [-3,3]."""
    pw=[pow(om,j,p) for j in range(m)]
    a=math.pi*s*s
    tot=0.0
    for t in range(p):
        prod=1.0
        for j in range(m):
            x=(t*pw[j] % p)/p
            ssum=0.0
            for k in range(-3,4):
                ssum+=math.exp(-a*(x+k)**2)
            prod*=ssum
            if prod<1e-300: break
        tot+=prod
    return tot
print("THETA/DUAL COUNT BOUND:  #(p_ideal cap box) <= e^{pi m/s^2}(s^m/p) Theta_{p*}(1/s)")
print("closed form at the smoothing threshold s=p^{1/m}:   bound = exp(pi*m*p^{-2/m})\n")
print(f"{'u':>3} {'m':>3} {'p':>7} {'N+1':>6} {'closed-form B':>14} {'Theta_dual':>11} {'full RHS':>12} {'holds':>6}")
for (u,m,plist) in [(16,8,[97,193,241,337,577,881,1009,2081]),(32,16,[32993,51137,55009,56417])]:
    for p in plist:
        if not isp(p) or (p-1)%u: continue
        om=None
        for g in range(2,p):
            c=pow(g,(p-1)//u,p)
            if c!=1 and pow(c,u//2,p)!=1: om=c; break
        N=Ncount(p,om,m)
        s=p**(1.0/m)
        Bclosed=math.exp(math.pi*m*p**(-2.0/m))
        Th=theta_dual(p,om,m,s)
        rhs=math.exp(math.pi*m/s**2)*(s**m/p)*Th
        ok = (N+1)<=rhs+1e-9
        print(f"{u:>3} {m:>3} {p:>7} {N+1:>6} {Bclosed:>14.3f} {Th:>11.4f} {rhs:>12.3f} {'YES' if ok else 'NO!':>6}")
print()
m=128; lp=252.15
s2=(2**lp)**(2.0/m)
print(f"PRIZE (m=128, p=2^{lp}):  p^(2/m) = {s2:.3f} (= the sparsity floor)")
print(f"  ln B = pi*m/p^(2/m) = {math.pi*m/s2:.3f}   B = 2^{math.pi*m/s2/math.log(2):.2f}")
print(f"  budget 1024 = 2^10  ->  SHORT BY {math.pi*m/s2/math.log(2)-10:.1f} BITS")
need=math.pi*m/math.log(1024)
print(f"  bound closes iff p^(2/m) >= pi*m/ln(1024) = {need:.1f}, i.e. p >= {need}^{m//2} = 2^{m/2*math.log2(need):.0f}")
