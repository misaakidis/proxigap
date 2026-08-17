"""ROUND 192 -- Theorem 192-A: the CRT transfer recursion for the split-locus incidence count,
verified; and the degeneracy profile of the crystal measured (the backtrack of FINAL-D / H3).

Level v (domain mu_n, n = 2^v): count(W) = #{T in binom(mu_n, d) : sum_j c_j(P_T) W_{j+1} = 0}.
CRT: X^n - 1 = (X^{n/2} - 1)(X^{n/2} + 1) splits T = T^- u T^+ (evens/odds), coefficients
convolve, so the form is BILINEAR:

    l_W(P) = sum_{r,s} c_r(P^-) c_s(P^+) W_{r+s+1}  =  <c(P^-), u(P^+)>,
    u_r(P^+) = sum_s c_s(P^+) W_{r+s+1}.

THEOREM 192-A (exact, type-preserving): count_v(W; d) = sum_b sum_{P^+ in Div_b(X^{n/2}+1)}
count_{v-1}(u(P^+); d-b), where the inner count is the SAME incidence problem one fold level
down; P^+ with u = 0 are DEGENERATE and contribute the full C(n/2, d-b).

This verifies the identity and measures, for the crystal W and for random W, how the count
distributes over P^+ (degenerate / generic-hit / generic-miss) -- the input FINAL-D needs.
"""
import random
import sys
import os
from itertools import combinations
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round174_involution_crystals_20260817 import (is_prime, rootn, polymul,
                                                         poly_from_roots, nullspace)

N, K = 16, 8
D = N - K - 1                       # 7


def crystal_W(p, L, rng):
    m, y0 = D // 2, L[0]
    blocks = [[0] * (2 * i) + [1] for i in range(m + 1)]
    fam = [polymul([(-y0) % p, 1], b, p) for b in blocks]
    rows = [[(P[j] if j < len(P) else 0) for j in range(D + 1)] for P in fam]
    ns = nullspace(rows, D + 1, p)
    W = [0] * (D + 1)
    for b in ns:
        t = rng.randrange(1, p)
        W = [(x + t * y) % p for x, y in zip(W, b)]
    return W                        # W[j] multiplies c_j  (i.e. W_{j+1} in note language)


def profile(W, p, L, label):
    evens = [L[i] for i in range(0, N, 2)]      # roots of X^8 - 1
    odds = [L[i] for i in range(1, N, 2)]       # roots of X^8 + 1
    direct = 0
    for T in combinations(range(N), D):
        c = poly_from_roots([L[i] for i in T], p)
        if sum(c[j] * W[j] for j in range(D + 1)) % p == 0:
            direct += 1
    total = 0
    print(f"\n[{label}]  direct count = {direct}")
    print(f"{'b':>3} {'#P+':>5} {'DEG':>5} {'const0':>7} {'generic':>8} "
          f"{'inner hits (sum)':>17} {'full-if-DEG':>12}")
    for b in range(0, D + 1):
        a = D - b
        if a > 8 or b > 8:
            continue
        ndeg = nconst0 = ngen = hits = 0
        for Sp in combinations(range(8), b):
            e = poly_from_roots([odds[i] for i in Sp], p)
            u = [sum(e[s] * W[r + s] for s in range(b + 1) if r + s <= D) % p
                 for r in range(a + 1)]
            if all(x == 0 for x in u):
                ndeg += 1
                hits += comb(8, a)
                continue
            if all(x == 0 for x in u[:a]) and u[a] != 0:
                nconst0 += 1
                continue
            ngen += 1
            for Sm in combinations(range(8), a):
                cm = poly_from_roots([evens[i] for i in Sm], p)
                if sum(cm[r] * u[r] for r in range(a + 1)) % p == 0:
                    hits += 1
        total += hits
        print(f"{b:>3} {comb(8,b):>5} {ndeg:>5} {nconst0:>7} {ngen:>8} {hits:>17} "
              f"{ndeg * comb(8, a):>12}")
    print(f"   TRANSFER TOTAL = {total}   vs direct {direct}   "
          f"{'IDENTITY OK' if total == direct else 'MISMATCH'}")


if __name__ == "__main__":
    rng = random.Random(7)
    p = next(q for q in range(10 ** 5, 10 ** 5 + 50000) if q % N == 1 and is_prime(q))
    L = [pow(rootn(p, N), i, p) for i in range(N)]
    profile(crystal_W(p, L, rng), p, L, "CRYSTAL W")
    profile([rng.randrange(p) for _ in range(D + 1)], p, L, "RANDOM W")
