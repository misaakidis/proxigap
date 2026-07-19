"""X(z=0) is EXACTLY the mu_{d0}-coset count -- the condensate, pinned with no
free parameters, and it is Lambda_max on the open side.

A union of mu_d-cosets has p_i = 0 for every i not divisible by d.  So
p_1 = ... = p_w = 0 holds in CHARACTERISTIC ZERO iff the subset is mu_d-invariant
with d > w.  Hence the structural fiber at z = 0 is

    X_struct(0) = C(s/d0, j/d0),   d0 = least divisor of gcd(j,s) exceeding w
                = 0 if no such divisor exists.

MEASURED (this file): 16 for (s,j,w)=(64,4,2) at p = 193, 449, 1153 -- constant
across a 35x range in lambda; 8 for (32,4,2) at p = 97, 193, 449; 8 for (32,4,3);
0 for (32,5,2).  Exact, p-independent, no fitting.

WHY IT IS EXACTLY THAT AND NOT MORE: mu_{d0}-cosets have stabiliser mu_{d0}, so
they form ONE orbit of size s/d0, whereas ACCIDENTAL subsets arrive in FULL orbits
of size s.  The expected number of accidental orbits at z=0 is lambda/s, so at
lambda = 17 one expects 0.27 of them -- usually none.  That is why X(0) = 16
exactly even where lambda = 17.

j = 6 LOOKS like a failure (predicted 0, observed 64 and 32) but is not: those are
multiples of s = 32, i.e. whole ACCIDENTAL orbits (expected lambda/s = 0.76 and
0.14; observed 2 and 1 -- unremarkable Poisson).  The structural count really is
0.  The mismatch was in the test, which compared a STRUCTURAL prediction against
a TOTAL observation.

WHY THIS MATTERS FOR (K).  On the open side (small lambda) the table shows
Lambda_max = X(0) = the condensate.  Pushing the formula to the prize regime,
w = eta*s and m = (rho+eta)s force eta*s < d0 <= (rho+eta)s, hence s/d0 < 1/eta
and

    condensate = C(s/d0, j/d0) <= 2^{1/eta} = O(1)   at constant gap eta,

so (K) holds there if Lambda_max is the condensate.  As eta -> 0 the same
expression blows up, hitting n^{Theta(1)} at eta ~ 1/log n -- exactly the KKH
threshold ("where the coset count crosses n^c").  One formula yields both the
theorem at constant gap and the counterexample near capacity.
"""
import itertools, math
from collections import defaultdict
from sympy import primitive_root

def d0(s,j,w):
    g=math.gcd(j,s); ds=[d for d in range(1,g+1) if g%d==0 and d>w]
    return min(ds) if ds else None

def measure(p,s,w,j):
    g=primitive_root(p); zt=pow(g,(p-1)//s,p); mu=[pow(zt,e,p) for e in range(s)]
    pw=[[pow(a,i,p) for i in range(1,w+1)] for a in mu]
    b=defaultdict(int)
    for A in itertools.combinations(range(s),j):
        k=[0]*w
        for a in A:
            r=pw[a]
            for i in range(w): k[i]+=r[i]
        b[tuple(x%p for x in k)]+=1
    zero=tuple([0]*w)
    gas=max((v for k,v in b.items() if k!=zero), default=0)
    return b.get(zero,0), gas, math.comb(s,j)/p**w

print(f"{'s':>4} {'j':>2} {'w':>2} {'p':>5} {'d0':>4} {'predX0':>7} {'obsX0':>6} "
      f"{'ok':>3} {'gasmax':>7} {'lambda':>8} {'max is':>10}")
for s,j,w,ps in [(64,4,2,[193,449,1153]), (32,4,2,[97,193,449]),
                 (32,5,2,[97,193]),        (32,4,3,[97,193]),
                 (32,6,2,[193,449])]:
    d=d0(s,j,w); pred = math.comb(s//d, j//d) if d else 0
    for p in ps:
        if p%s!=1: continue
        x0,gas,lam = measure(p,s,w,j)
        print(f"{s:4d} {j:2d} {w:2d} {p:5d} {str(d):>4} {pred:7d} {x0:6d} "
              f"{'OK' if x0==pred else 'NO':>3} {gas:7d} {lam:8.2f} "
              f"{'condensate' if x0>gas else 'gas':>10}", flush=True)
