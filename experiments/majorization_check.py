"""Machine-check the Newton majorization lemma and the unconditional Lambda_max bound.

Lemma (majorization). Let z_1..z_n on the unit circle with |p_k| <= beta for
p_k = sum_a z_a^k, k=1..m. Then |e_m(z)| <= binom(beta+m-1, m)  (rising/m!).

Unconditional bound. Lambda_max = max_z X_z <= A + max_{xi!=0}|Shat(xi)|
                                            <= A + binom(w*sqrt p + m-1, m),
A = C(n,m)/p^w, via Fourier inversion + triangle inequality, majorization,
and |p_k| <= w*sqrt p (Weil).

Checks:
  M1  |e_m| <= binom(beta_actual + m-1, m)     (beta_actual = max_k |p_k|)
  M2  max_xi|Shat| <= binom(w*sqrt p + m-1, m)  (Weil beta = w*sqrt p)
  M3  Lambda_max <= A + max_xi|Shat|            (Fourier/triangle, direct)
"""
import itertools, cmath
import numpy as np
from math import comb


def setup(n):
    p = n + 1
    while not (all(p % d for d in range(2, int(p**0.5)+1)) and (p-1) % n == 0):
        p += 1
    for g in range(2, p):
        h = pow(g, (p-1)//n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def bigger_field(n, mult):
    p = n*mult + 1
    while not all(p % d for d in range(2, int(p**0.5)+1)):
        p += n
    for g in range(2, p):
        h = pow(g, (p-1)//n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def rising_binom(beta, m):
    # binom(beta+m-1, m) = prod_{i=0}^{m-1}(beta+i)/m!
    num = 1.0
    for i in range(m):
        num *= (beta + i)
    from math import factorial
    return num / factorial(m)


def em(z, m):
    # elementary symmetric e_m via Newton from power sums
    pk = [sum(zz**k for zz in z) for k in range(1, m+1)]
    e = [1.0+0j]
    for k in range(1, m+1):
        s = sum((-1)**(i-1)*e[k-i]*pk[i-1] for i in range(1, k+1))
        e.append(s/k)
    return e[m], pk


def run(n, m, w, p, MU, regime):
    subsets = list(itertools.combinations(range(n), m))
    C = len(subsets)
    worst_ratio_M1 = 0.0
    max_Shat = 0.0
    beta_weil = w*p**0.5
    ok_M2 = True
    for xi in itertools.product(range(p), repeat=w):
        if not any(xi):
            continue
        z = [cmath.exp(2j*cmath.pi*(sum(xi[j]*pow(MU[a], j+1, p) for j in range(w)) % p)/p)
             for a in range(n)]
        e_m, pk = em(z, m)
        beta_act = max(abs(v) for v in pk)
        bound_act = rising_binom(beta_act, m)
        worst_ratio_M1 = max(worst_ratio_M1, abs(e_m)/bound_act)   # must stay <= 1
        max_Shat = max(max_Shat, abs(e_m))
    M2_bound = rising_binom(beta_weil, m)
    ok_M2 = max_Shat <= M2_bound + 1e-9
    # Lambda_max = actual max fiber
    from collections import Counter
    Xz = Counter(tuple(sum(pow(MU[a], j, p) for a in M) % p for j in range(1, w+1))
                 for M in subsets)
    Lam = max(Xz.values())
    A = C/p**w
    ok_M3 = Lam <= A + max_Shat + 1e-9
    print(f"[{regime}] n={n} m={m} w={w} p={p}  C={C}  A={A:.3g}  Lambda_max={Lam}")
    print(f"    M1 max |e_m|/binom(beta_act+m-1,m) = {worst_ratio_M1:.4f}  "
          f"({'OK <=1' if worst_ratio_M1 <= 1+1e-9 else 'VIOLATED'})")
    print(f"    M2 max|Shat|={max_Shat:.2f} <= binom(w√p+m-1,m)={M2_bound:.2f}  "
          f"({'OK' if ok_M2 else 'VIOLATED'})")
    print(f"    M3 Lambda_max={Lam} <= A+max|Shat|={A+max_Shat:.2f}  ({'OK' if ok_M3 else 'VIOLATED'})")
    print(flush=True)


if __name__ == "__main__":
    for n, m, w, tag in [(10,3,2,"large-mu"), (10,4,2,"large-mu"),
                         (8,3,2,"subgroup"), (8,4,2,"subgroup"), (12,3,2,"large-mu")]:
        p, MU = setup(n)
        run(n, m, w, p, MU, tag)
    p, MU = bigger_field(8, 20)
    run(8, 3, 2, p, MU, "annealed")
    print("M1 (majorization) and M2 (Weil) and M3 (Fourier/triangle) must all be OK.")
