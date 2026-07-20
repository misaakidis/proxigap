#!/usr/bin/env python3
"""Diagnostics for the E+(B_c) mechanism (companion to uline_energy.py).

Key reduction:  E+(B_c) = sum_delta T(delta)^2,   T(delta) = #{(x,x') in mu_n^2 : b(x)-b(x')=delta},
b(x)=x^2+cx,  b(x)-b(x') = (x-x')(x+x'+c).  T(0)=n+O(1); for delta!=0, T(delta) counts mu_n x mu_n
points on the fixed conic (X-Y)(X+Y+c)=delta.   Since sum_delta T(delta)=n^2 and T(0)~n,
   E+ = T(0)^2 + sum_{delta!=0} T^2 <= n^2 + (max_{delta!=0} T) * (n^2)  --> E+ <= n^2 + n^2*maxT.
So E+ << n^{5/2} follows from  max_{delta!=0} T(delta) << n^{1/2}, and E+=O(n^2) from maxT=O(1).
This script MEASURES max_{delta!=0} T(delta) and its scaling, plus an exact E+ cross-check.
"""
import numpy as np, math
from collections import Counter
import sys
sys.path.insert(0, __file__.rsplit('/',1)[0])
from uline_energy import subgroup, coset_reps, is_prime

def diag(p, n, c):
    Smu,_ = subgroup(p,n); S=np.array(Smu,dtype=np.int64)
    # b(x)-b(x') for all ordered pairs -> T(delta)
    B = (S*S + c*S) % p
    T = Counter()
    for bx in B.tolist():
        d = (bx - B) % p
        for dd in d.tolist():
            T[dd]+=1
    T0 = T[0]
    maxT_nz = max(v for k,v in T.items() if k!=0)
    # exact E+ = sum T^2
    Ep = sum(v*v for v in T.values())
    # value-distribution of T over delta!=0
    from collections import Counter as C2
    hist = C2(v for k,v in T.items() if k!=0)
    return Ep, T0, maxT_nz, dict(sorted(hist.items()))

def main():
    cases = [(1249,32),(7681,64),(7681,128),(65537,256),(65537,512),(40961,256)]
    print(f"{'p':>7} {'n':>5} {'coset':>6} | {'E+':>10} {'E+/n^2':>7} {'T(0)':>6} "
          f"{'maxT_nz':>8} {'maxT/sqrt(n)':>12} | T(delta)-histogram (delta!=0)")
    print('-'*130)
    for (p,n) in cases:
        _,g = subgroup(p,n)
        for (c,lab) in coset_reps(p,n,g,3,seed=2):
            Ep,T0,mT,hist = diag(p,n,c)
            hs = ' '.join(f'{k}:{v}' for k,v in hist.items() if k>=3 or v< 999999)[:60]
            print(f"{p:>7} {n:>5} {lab:>6} | {Ep:>10} {Ep/n**2:>7.3f} {T0:>6} "
                  f"{mT:>8} {mT/math.sqrt(n):>12.3f} | {hs}")
        print()

if __name__=='__main__':
    main()
