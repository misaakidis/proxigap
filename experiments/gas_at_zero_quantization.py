"""Gas at z=0: is it quantized in full mu_s-orbits?

  *** OUTCOME: P1 IS FALSE.  Falsified 2026-07-20 with 80,736 counterexamples
  *** by experiments/zero_fiber_dangerous_stratum.py.  P1 passed every test this
  *** script runs (12 informative rows, plus a full stabiliser census) because at
  *** these parameters the partially-structured stratum is EMPTY, not because it
  *** cannot be populated.  See notes/zero_fiber_recursion.md for the correct
  *** statement.  Kept as the pre-registration record, NOT as a result.


PRE-REGISTERED PREDICTIONS (written before the first run):

  P1  gas := X(0) - condensate  is  == 0 (mod s)  in every case.
      Reason: mu_s fixes z=0 (zeta*0 = 0), so it ACTS ON the fiber over 0.
      Condensate subsets are mu_{d0}-invariant, so have stabiliser mu_{d0} and
      orbit size s/d0.  Accidental subsets generically have trivial stabiliser,
      hence orbit size exactly s.

  P2  #orbits = gas/s is ~ Poisson(lambda/s), lambda = C(s,j)/p^w.
      In particular mean(gas/s) ~ lambda/s.

  P3  when lambda/s << 1, gas = 0, i.e. X(0) = condensate exactly.
      This is what condensate_measurement.md section 1 measured, and P3 is the
      precise scope of that equality.

FALSIFIER: any row with gas % s != 0 kills P1 outright.
"""
from itertools import combinations
from math import comb

def mu(p, s):
    g = next(a for a in range(2, p) if pow(a, (p-1)//s, p) != 1 and
             all(pow(a, (p-1)//s * (s//q), p) != 1 for q in set(_pf(s))))
    z = pow(g, (p-1)//s, p)
    return [pow(z, i, p) for i in range(s)]

def _pf(n):
    f=[]; d=2
    while d*d<=n:
        while n%d==0: f.append(d); n//=d
        d+=1
    if n>1: f.append(n)
    return f

def d0(s, j, w):
    for d in sorted(x for x in range(1, s+1) if s % x == 0 and j % x == 0):
        if d > w: return d
    return None

def run(s, j, w, p):
    M = mu(p, s)
    X0 = 0
    for S in combinations(M, j):
        ok = True
        for i in range(1, w+1):
            if sum(pow(a, i, p) for a in S) % p != 0: ok = False; break
        if ok: X0 += 1
    d = d0(s, j, w)
    cond = comb(s//d, j//d) if d else 0
    gas = X0 - cond
    lam = comb(s, j) / p**w
    return X0, cond, gas, lam

if __name__ == "__main__":
    print(f"{'s':>4}{'j':>3}{'w':>3}{'p':>7}{'X(0)':>7}{'cond':>6}{'gas':>7}"
          f"{'gas%s':>7}{'gas/s':>7}{'lam/s':>8}  P1")
    bad = []
    CASES = [(16,4,2,97),(16,4,2,193),(16,4,2,257),(16,6,2,97),(16,6,2,193),
             (32,4,2,97),(32,4,2,193),(32,4,2,449),(32,5,2,97),(32,5,2,193),
             (32,6,2,193),(32,6,2,449),(32,6,2,769),(16,8,2,97),(16,8,2,193),
             (32,4,3,97),(32,4,3,193),(16,5,2,97),(16,5,2,193)]
    for (s,j,w,p) in CASES:
        if (p-1) % s: continue
        X0, cond, gas, lam = run(s,j,w,p)
        ok = (gas % s == 0)
        if not ok: bad.append((s,j,w,p,gas))
        print(f"{s:>4}{j:>3}{w:>3}{p:>7}{X0:>7}{cond:>6}{gas:>7}"
              f"{gas%s:>7}{gas/s:>7.2f}{lam/s:>8.3f}  {'OK' if ok else '*** P1 FAILS ***'}")
    print()
    print("P1 violations:", bad if bad else "none -- gas is quantized in full mu_s-orbits")
