#!/usr/bin/env python3
r"""THE COSET LADDER: the explicit attack Theorem A counts exactly, priced at the prize.

THE CONSTRUCTION (this is [KKH26]'s attack, written in Theorem A's language).
Fix a power of two m | k, put N := n/m (so mu_N = the m-th powers in mu_n),
    r := k/m + 1,     j := m*r = k + m,     h := j - k = m,
    f1 := x^j,        f2 := x^{j-m},        delta := 1 - j/n = 1 - rho - 1/N.
For every B subset mu_N with |B| = r let A := {x : x^m in B} (a union of m-cosets,
|A| = m*r = j) and
    z_A(x) = prod_{b in B} (x^m - b) = Q(x^m),   Q(y) = prod_{b in B}(y - b).
Writing Q(y) = sum_i (-1)^i e_i(B) y^{r-i}, we get z_A = sum_i (-1)^i e_i(B) x^{j-mi},
so with the choice
    gamma_B := -e_1(B) = -sum_{b in B} b
the x^{j-m} coefficient of  w := f1 + gamma*f2 - z_A  cancels, and the next surviving
term is x^{j-2m}.  Hence
    deg w <= j - 2m = k - m < k,   so   w in C = RS[F, L, k],
and w agrees with f1 + gamma_B f2 on all of A, i.e. Delta(f1 + gamma_B f2, C) <= delta.

THEREFORE:   eps_mca(C, delta)  >=  |{ gamma_B : B }| / q,
and by Theorem A this family is EXACTLY the char-0 solution set, of size C(N, r).

TWO SEPARATE QUESTIONS, AND THE WHOLE POINT OF THIS SCRIPT:
  (Q1) IS THE RUNG UNSAFE?      C(N, r) > eps* * q = 2^{b-128}?         <- pure counting
  (Q2) IS THE ATTACK PROVED?    are the gamma_B DISTINCT (enough)?      <- [KKH26] Lemma 1
The map B -> sum_{b in B} b is injective as soon as mu_N has no nontrivial signed
vanishing subset sum, for which Theorem B (notes/THEOREM_B..., applied at h=1 with
n -> N) gives the sufficient condition
    p > (N/2)^{N/4}
([KKH26]'s own stated condition, p > N^{N/2}, is weaker still).

The output below shows Q1 and Q2 answer differently, and that the gap between them is
EXACTLY ONE DOUBLING OF N.
"""
import math
from math import comb, log2


def Hq(x, q):
    if x <= 0:
        return 0.0
    if x >= 1 - 1.0 / q:
        return 1.0
    return x * math.log(q - 1, q) - x * math.log(x, q) - (1 - x) * math.log(1 - x, q)


def rE(rho, q):
    lo, hi = 0.0, 1 - 1.0 / q
    for _ in range(400):
        mid = (lo + hi) / 2
        if Hq(mid, q) < 1 - rho:
            lo = mid
        else:
            hi = mid
    return lo


def main():
    n, b = 2 ** 20, 255
    q, budget = 2 ** b, b - 128
    print("=" * 100)
    print("THE COSET LADDER AT THE PRIZE   (n = 2^20, log2|F| = 255, eps* = 2^-128)")
    print("=" * 100)
    print(f"  rung N = n/m:  delta_N = 1 - rho - 1/N,  list = C(N, rho*N + 1),"
          f"  unsafe iff list > 2^{budget}")
    print(f"  distinctness of the gamma's is PROVED iff p > (N/2)^(N/4),"
          f" i.e. (N/4)*log2(N/2) < {b}\n")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        re = rE(rho, q)
        print(f"  rho = {rho}   (r_E = {re:.7f},  Johnson = {1 - rho ** 0.5:.7f})")
        print(f"    {'N':>6} {'delta_N':>11} {'vs r_E':>10} {'log2 list':>10}"
              f" {'log2 eps_mca':>13} {'Q1 unsafe':>10} {'log2 p needed':>14} {'Q2 proved':>10}")
        t = 1
        while 2 ** t <= 1024:
            N = 2 ** t
            if (rho * N) != int(rho * N):
                t += 1
                continue
            r = int(rho * N) + 1
            if r > N:
                t += 1
                continue
            m = n // N
            if m < 1 or n % N or (rho * n) % m:
                t += 1
                continue
            delta = 1 - rho - 1.0 / N
            L = log2(comb(N, r))
            need = (N / 4) * log2(N / 2) if N >= 4 else 1.0
            print(f"    {N:>6} {delta:>11.7f} {'ABOVE' if delta > re else 'below':>10}"
                  f" {L:>10.1f} {L - b:>13.1f} {str(L > budget):>10}"
                  f" {need:>14.1f} {str(need < b):>10}")
            t += 1
        print()

    print("=" * 100)
    print("READING")
    print("=" * 100)
    print("""  * Q1 (counting) first fires one rung EARLIER than Q2 (distinctness) can certify.
    The largest rung whose gamma-distinctness Theorem B proves is N = 128 -- and every
    N = 128 rung is SAFE.  The first UNSAFE rung is N = 256 (N = 512 at rho = 1/16),
    where the distinctness needed is p > 2^448 (2^1152), against the prize's p < 2^256.

  * So 'the step to capacity' is literally ONE RUNG OF THIS LADDER.

  * The margin available is enormous: at the first unsafe rung the list is ~2^251 while
    only 2^127 distinct gammas are needed, so the sum map may collapse by a factor 2^124
    and the attack still fires.  We do NOT need [KKH26] Lemma 1's injectivity -- only
    that the fibres of B -> sum_B are below 2^124.  That is a far weaker statement, and
    it is the SAME object as S-B's zero-fibre, from the other side.

  * Where the rung lands relative to r_E is rate-dependent -- see the 'vs r_E' column.""")


if __name__ == "__main__":
    main()
