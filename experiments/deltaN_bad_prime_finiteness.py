"""Is the kappa=3 vacuity at s ~ sqrt p STRUCTURAL or statistical?

At (p,n)=(193,16): 2592 off-diagonal even-solution pairs x 64 sign patterns / p
=> ~859 accidental completions expected if equidistributed.  OBSERVED 0.
At (97,16): ~2026 expected, observed 1440 -- matches.
So 97 behaves annealed and 193, 257 are exactly zero.  Scan p to find the rule.
"""
import itertools
from collections import defaultdict, Counter
from math import factorial

def setup(p,n):
    g=next(a for a in range(2,p) if pow(a,n,p)==1 and all(pow(a,n//q,p)!=1 for q in {2}))
    h=n//2
    return [pow(g,j,p) for j in range(h)],[pow(g,2*j,p) for j in range(h)],h

def offS(p,n,kap=3):
    R,C,h=setup(p,n)
    signs=list(itertools.product([1,-1],repeat=kap))
    buckets=defaultdict(list)
    for t in itertools.combinations_with_replacement(range(h),kap):
        cnt=Counter(t); mult=factorial(kap)
        for v in cnt.values(): mult//=factorial(v)
        buckets[sum(C[i] for i in t)%p].append((t,mult))
    tS=0;tP=0
    for _,mem in buckets.items():
        agg=Counter();cls=[]
        for (t,m) in mem:
            N=Counter()
            for sg in signs: N[sum(s*R[i] for s,i in zip(sg,t))%p]+=1
            for x,c in N.items(): agg[x]+=c*m
            cls.append((N,m))
        tot=sum(v*v for v in agg.values())
        dg=sum(sum((c*m)**2 for c in N.values()) for (N,m) in cls)
        np_=sum(m for _,m in mem)**2; nd=sum(m*m for _,m in mem)
        tS+=tot-dg; tP+=np_-nd
    return tS,tP

def isprime(n):
    if n<2: return False
    for q in range(2,int(n**.5)+1):
        if n%q==0: return False
    return True

print(f"{'p':>6}{'n':>4}{'d=(p-1)/n':>11}{'off pairs':>11}{'off S':>9}"
      f"{'expected':>10}{'s/sqrt p':>10}  verdict")
n=16
for p in [q for q in range(17,1500) if isprime(q) and (q-1)%n==0]:
    S,P=offS(p,n)
    exp=P*64/p
    print(f"{p:>6}{n:>4}{(p-1)//n:>11}{P:>11}{S:>9}{exp:>10.1f}{n/p**0.5:>10.2f}  "
          f"{'ZERO (structural?)' if S==0 else 'annealed-ish'}")
