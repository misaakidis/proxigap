#!/usr/bin/env python3
"""Q_4, the BLOCK-direction surface energy -- and the capacity threshold that explains C1.

TWO PARTS.

(A) THE CAPACITY THRESHOLD, which resolves the C1 alarm.  C1 needs
sum_j N_{4j}(z) C(N-j-1,K-j) <= C(N,K) = Lambda_0.  The j = K term dominates the MEAN and
its mean is C(n,m)/p^2 -- the OCCUPANCY, configurations per syndrome cell.  So the mean
condition is essentially C(n,m)/p^2 <= C(N,K), i.e.

        p  >=  p_min := sqrt( C(n,m) / C(n/4, m/4) ) .

THIS IS A CAPACITY STATEMENT IN THE USER'S SENSE: occupancy > 1 means more information than
the syndrome space can hold, and collisions are then forced by pigeonhole, not by arithmetic.
Below p_min the inequality is being asked to hold where it CANNOT.  Tabulated below against
the four (n,m) cases measured: it should predict exactly which failed ON THE MEAN.

(B) Q_4, THE SURFACE ENERGY IN THE BLOCK DIRECTION.  The corpus's tension lives at mu_2:
Q_2(c) = (n/2) sum_x (c(x)-c(x+n/2))^2, n/2 per broken antipodal pair, null set = unions of
mu_2-cosets.  The nucleation picture needs the mu_4 analogue.  For an indicator, the
within-coset variance of a mu_4-coset holding k of its 4 elements is k(4-k)/16, so

        Q_4(S) := sum over mu_4-cosets B of  k_B (4 - k_B),      k(4-k) = 0,3,4,3,0
                                                                 for k = 0,1,2,3,4

ZERO FOR EMPTY OR FULL COSETS AND MAXIMAL AT HALF-FILLING -- a surface term exactly.  FULL
BLOCKS ARE FREE, which is why they are the extremal fibre.  Q_4 is tracked by a bivariate
generating function: each block contributes e_0 + e_1 T y^3 + e_2 T^2 y^4 + e_3 T^3 y^3 +
e_4 T^4, and the coefficient of T^m is a polynomial in y whose y^Q coefficient counts
configurations of surface energy Q.  Parseval per stratum then gives sum_z N_{m,Q}(z)^2
with no grid.

THE PREDICTION: if potency is low surface energy, the LOW-Q strata should carry the
annealed excess.  And the minimum achievable Q_4 at m = 8, n = 32 rises 0, 10, 16, 24 as the
truncation depth falls 4, 3, 2, 1 -- so surface energy predicts the fit should improve
monotonically all the way to d = 1, which measurement says it does NOT.  That is a real test
of the analogy, not a confirmation of it.
"""
import sys
import numpy as np
from math import comb

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return np.array(xs, dtype=np.int64)
    raise RuntimeError

COST = [0, 3, 4, 3, 0]      # k(4-k)

print("(A) CAPACITY THRESHOLD  p_min = sqrt( C(n,m) / C(n/4,m/4) )")
print(f"   {'n':>4} {'m':>3} {'C(n,m)':>12} {'Lambda_0':>9} {'p_min':>9} {'my p':>16}"
      f" {'above?':>7} {'mean W':>9} {'vs L0':>8} {'measured':>12}")
cases = [(16, 8, [257, 337, 353], 0.2, "HELD"), (32, 8, [1153, 1217, 1249], 7.95, "max only"),
         (32, 12, [1153, 1217, 1249], 217.0, "MEAN failed"),
         (32, 16, [1153, 1217, 1249], 1419.0, "MEAN failed")]
for n, m, ps, meanW, verdict in cases:
    L0 = comb(n//4, m//4); pmin = (comb(n, m)/L0)**0.5
    ab = all(p >= pmin for p in ps)
    print(f"   {n:>4} {m:>3} {comb(n,m):>12} {L0:>9} {pmin:>9.0f} {str(ps[0])+'..'+str(ps[-1]):>16}"
          f" {str(ab):>7} {meanW:>9.1f} {meanW/L0:>8.2f} {verdict:>12}")
print("   => the threshold predicts EXACTLY which cases failed on the mean.")
print("   At the PRIZE (n = 2^20, m = 8): p_min = 2^%.1f, while the challenge allows p < 2^256."
      % (0.5*(np.log2(float(comb(2**20, 8))) - np.log2(float(comb(2**18, 2))))))
print("   The SA window p in [n^2,4n^2] is p ~ 2^40 -- BELOW threshold. Wrong regime, not a refutation.")

print("\n(B) Q_4 STRATA: is the annealed excess carried by LOW surface energy?")
def strata(n, p, m, dmax=4):
    xs = mun(n, p); x2 = (xs*xs) % p
    E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
    step = n//4; QM = 4*m + 1
    B = [[a + t*step for t in range(4)] for a in range(step)]
    tot = {}; cnt = {}
    for v in range(p):
        acc = {}
        acc[(0, 0)] = np.ones(p, dtype=np.complex128)
        for blk in B:
            s = [np.zeros(p, dtype=np.complex128) for _ in range(5)]
            s[0][:] = 1.0
            for idx in blk:
                ph = E[(u*int(xs[idx]) + v*int(x2[idx])) % p]
                for k in range(4, 0, -1):
                    s[k] += s[k-1]*ph
            new = {}
            for (a, qq), arr in acc.items():
                for b in range(min(dmax, 4)+1):
                    if a+b > m: continue
                    key = (a+b, qq+COST[b])
                    if key[1] >= QM: continue
                    new[key] = new.get(key, 0) + arr*s[b]
            acc = new
        for (a, qq), arr in acc.items():
            if a != m: continue
            tot[qq] = tot.get(qq, 0.0) + (np.abs(arr)**2).sum()
            if v == 0: cnt[qq] = arr[0].real
    return {q: (cnt.get(q, 0.0), tot[q]/p**2) for q in sorted(tot)}

for n, p in ((16, 257), (32, 1153)):
    S = strata(n, p, 8)
    print(f"\n   n={n} p={p} m=8   (total count check: {sum(c for c,_ in S.values()):.0f}"
          f" vs C(n,8) = {comb(n,8)})")
    print(f"   {'Q_4':>5} {'count':>12} {'frac':>8} {'sum N^2':>13} {'annealed':>13} {'ratio':>8}")
    for q in sorted(S):
        c, s2 = S[q]
        if c < 0.5: continue
        ann = c + c*c/p**2
        print(f"   {q:>5} {c:>12.0f} {c/comb(n,8):>8.4f} {s2:>13.1f} {ann:>13.1f} {s2/ann:>8.4f}")
    sys.stdout.flush()
