"""WHAT IS THE FIBRE DEGENERACY D, AND WHAT MAKES IT BIG?

(1) For the ANTIPODAL pencil (j = 1) the gamma-map is exactly a SUBSET SUM of the half domain:
    T = {+-x_1,...,+-x_{m/2}}  =>  e_2(T) = -sum x_i^2, so  Phi(T) = sum_{a in A} a  over an
    (m/2)-subset A of mu_{n/2}.  Two subsets share a sum iff their symmetric difference splits
    into ANTIPODAL PAIRS on each side (2-power cyclotomic basis; R281-A).  Hence the image is
    indexed by the PAIR-FREE CORE = a ternary word in {-1,0,+1}^{n/4} of the right parity, and
            #bad gamma = sum_{s = m/2, m/2-2, ...} C(n/4, s) 2^s = (3^{n/4} - 1) / 2.
    Exact whenever every odd prime q | (n/2) exceeds m/2 (always, for n a two-power).

(2) For the MIDDLE pencil: are its collisions also antipodal-pair swaps?
"""
import itertools, sys
from math import comb, gcd, log2
import numpy as np
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

print("=== (1) antipodal pencil: distinct subset sums of mu_{n/2} vs the ternary formula ===")
print(f"{'n':>4} {'P=n/4':>6} {'|A|=m/2':>8} {'C(n/2,m/2)':>11} {'distinct sums':>14} "
      f"{'(3^P-1)/2':>11} {'match':>6}  {'odd q | n/2 with q <= m/2':>26}")
for n in range(12, 53, 4):
    P = n // 4; h = n // 2; a = P - 1                 # m/2 = n/4 - 1 at the prize's shape
    p = find_p(h, 10**9); L = [pow(int(x), 1, p) for x in domain(h, p)]
    sums = set()
    for A in itertools.combinations(L, a):
        sums.add(sum(A) % p)
    f = (3**P - 1) // 2
    bad = [q for q in range(3, h + 1, 2) if h % q == 0 and all(q % d for d in range(2, q)) and q <= a]
    print(f"{n:>4} {P:>6} {a:>8} {comb(h,a):>11} {len(sums):>14} {f:>11} "
          f"{str(len(sums)==f):>6}  {str(bad):>26}")
    sys.stdout.flush()

print()
print("=== the prize:  n = 256, |T| = 126, antipodal pencil ===")
P = 64; f = (3**P - 1) // 2
print(f"  family   C(128,63)      = 2^{log2(comb(128,63)):.2f}   (the campaign's crystal count)")
print(f"  IMAGE    (3^64 - 1)/2   = 2^{log2(f):.2f}   = the ternary cube {{-1,0,+1}}^64, half of it")
print(f"  D        family/image   = 2^{log2(comb(128,63)/f):.2f}")
print(f"  eps_mca  image/p        = 2^{log2(f) - 255:.2f}     vs allowance eps* = 2^-128  "
      f"=> SAFE by {abs(log2(f) - 255 + 128):.1f} bits")

print()
print("=== (2) middle pencil: is the collision mechanism also antipodal swaps? ===")
print(f"{'n':>4} {'j':>3} | {'|F|':>7} {'|image|':>8} | {'colliding pairs sampled':>23} "
      f"{'sym-diff = antipodal pairs':>27} {'frac':>7}")
for n in [12, 16, 20]:
    s0 = n // 2 + 2; m = n - s0; j = m // 2
    p = find_p(n, 10**9); L = np.array(domain(n, p), dtype=np.int64)
    inv = {int(v): i for i, v in enumerate(L)}
    fam, gam = [], {}
    for T in itertools.combinations(range(n), m):
        V = L[list(T)]
        e = [1] + [0] * m
        for x in V:
            for i in range(m, 0, -1): e[i] = (e[i] + int(x) * e[i-1]) % p
        if e[j] == 0:
            fam.append(T); gam.setdefault(int(((-1)**j * e[j+1]) % p), []).append(T)
    tot = anti = 0
    for g_, Ts in gam.items():
        for A, B in itertools.combinations(Ts, 2):
            sa, sb = set(A) - set(B), set(B) - set(A)
            if not sa: continue
            tot += 1
            ok = all(((t + n // 2) % n) in sa for t in sa) and all(((t + n // 2) % n) in sb for t in sb)
            anti += ok
    print(f"{n:>4} {j:>3} | {len(fam):>7} {len(gam):>8} | {tot:>23} {anti:>27} "
          f"{(anti/tot if tot else 0):>7.1%}")
    sys.stdout.flush()
