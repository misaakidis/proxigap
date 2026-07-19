"""Does the gas max stay below the condensate as s grows, on the open side?

This is the sharp residual left by condensate_exact_formula.py: there,
Lambda_max = X(z=0) = C(s/d0, j/d0) was measured on the open side at small s.
(K) needs the GAS max never to overtake that as s -> infinity.

DESIGN.  Hold lambda = A = C(s,j)/p^w ~ 0.2 fixed across s (every point on the
open side, A < 1), j = 4, w = 2, so d0 = 4 and

    condensate = C(s/4, 1) = s/4        -- DOUBLES at each step of s

If the gas is annealed, generic fibers are Poisson(lambda) over p^w/s orbit-cells,
so the gas max grows only like log(p^2/s)/log(1/lambda) -- i.e. LOGARITHMICALLY.
Linear-vs-logarithmic is a wide gap, so a few doublings of s should separate them
decisively.

PRE-REGISTERED PREDICTION (Poisson max, computed before running):
    s= 16: gas ~ 3   condensate  4   ratio ~0.75
    s= 32: gas ~ 3-4 condensate  8   ratio ~0.5
    s= 64: gas ~ 4   condensate 16   ratio ~0.25
    s=128: gas ~ 5   condensate 32   ratio ~0.16
    -> ratio FALLS.  If instead the ratio is flat or rising, the gas is tracking
       the condensate and (K) is in trouble in exactly the regime that matters.
"""
import itertools, math
from collections import defaultdict
from sympy import primitive_root

def poisson_max(M, lam):
    """largest k with M*P(Poisson(lam)=k) >= 1."""
    k, best = 0, 0
    while k < 60:
        pk = math.exp(-lam) * lam**k / math.factorial(k)
        if M * pk >= 1.0: best = k
        k += 1
    return best

def run(s, p, j=4, w=2):
    g = primitive_root(p); zt = pow(g, (p-1)//s, p)
    mu = [pow(zt, e, p) for e in range(s)]
    pw = [[pow(a, i, p) for i in range(1, w+1)] for a in mu]
    b = defaultdict(int)
    for A in itertools.combinations(range(s), j):
        k = [0]*w
        for a in A:
            r = pw[a]
            for i in range(w): k[i] += r[i]
        b[tuple(x % p for x in k)] += 1
    zero = tuple([0]*w)
    x0 = b.get(zero, 0)
    gas = max((v for kk, v in b.items() if kk != zero), default=0)
    return x0, gas

if __name__ == "__main__":
    print(f"{'s':>5} {'p':>6} {'lambda':>7} {'cond=s/4':>9} {'X(0)':>6} {'gasmax':>7} "
          f"{'poi_pred':>9} {'gas/cond':>9}")
    for s, p in [(16, 97), (32, 449), (64, 1601), (128, 7297)]:
        lam = math.comb(s, 4) / p**2
        M = p**2 // s
        x0, gas = run(s, p)
        print(f"{s:5d} {p:6d} {lam:7.3f} {s//4:9d} {x0:6d} {gas:7d} "
              f"{poisson_max(M, lam):9d} {gas/(s/4):9.3f}", flush=True)
    print("\nratio FALLING -> gas (log) loses to condensate (linear); (K)-consistent.")
    print("ratio FLAT/RISING -> gas tracks condensate; trouble in the open regime.")
