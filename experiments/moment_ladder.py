"""Working the weight variable through the dual sum gives the SECOND MOMENT
(P_d annealed). But Lambda_max needs the whole MOMENT LADDER. This tests whether
the ladder closes: M_r = sum_z X_z^r vs the flat value p^w * A^r, for r=2,4,6.

If M_r / flat stays O(poly) (bounded, not growing with r), then Lambda_max <=
(M_{2r})^{1/2r} -> poly*A and the max closes. If M_r/flat grows (condensate
spike), the second moment (what the dual sum gives) is NOT enough -- the max-vs-
2nd-moment gap persists and the dual route delivers the 2nd moment but not Lambda_max.

Also: verify the weight-resolved dual sum reproduces the 2nd moment P
(main-dominated, annealed) -- grounding that the weight variable = 2nd moment.
"""
import itertools, math
from math import comb
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def run(p, s, w, mlist):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    roots = [powmod(zeta, i, p) for i in range(s)]
    def syn(M):
        return tuple(sum(powmod(roots[i], j, p) for i in M) % p for j in range(1, w + 1))
    print(f"=== RS[s={s},k={s-w},d={w+1}]/F_{p} (w={w}) ===")
    for m in mlist:
        if comb(s, m) > 1_500_000:
            print(f"  m={m}: C={comb(s,m)} skip"); continue
        fib = defaultdict(int)
        for M in itertools.combinations(range(s), m):
            fib[syn(M)] += 1
        vals = list(fib.values())
        A = comb(s, m) / p ** w
        Lmax = max(vals)
        row = f"  m={m:2d} A={A:8.3f} Lam={Lmax:>4} Lam/max(1,A)={Lmax/max(1.0,A):5.2f}  |"
        for r in (2, 4, 6):
            Mr = sum(v ** r for v in vals)
            flat = comb(s, m) ** r / p ** (w * (r - 1))
            row += f"  M{r}/flat={Mr/flat:6.2f}"
        print(row)
    print(flush=True)


if __name__ == "__main__":
    run(17, 16, 2, [6, 8])
    run(97, 16, 2, [6, 8])
    run(97, 32, 2, [5, 6])
    run(17, 16, 3, [6, 8])
    print()
    print("M_r/flat bounded across r => ladder closes, Lambda_max <= poly*A (dual")
    print("route + ladder works). M_r/flat growing with r => 2nd moment (what the")
    print("weight-resolved dual sum gives) is NOT enough; max needs rigidity, not moments.")
