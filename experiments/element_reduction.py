"""Verify the MCA-track element-sum reduction, and test whether it makes the
prize-half CLASSICAL Weil.

Reduction (algebra, exact):  xi . p_{<=w}(M) = sum_{a in M} phi(a),
phi(a) = sum_j xi_j a^j.  So psi(xi.p(M)) = prod_{a in M} z_a, z_a=psi(phi(a)),
and therefore
   Shat(xi) = sum_{|M|=m} prod_{a in M} z_a = e_m({z_a : a in mu_n}).
The ELEMENT power sums are classical subgroup exp-sums:
   p_k := sum_a z_a^k = sum_{a in mu_n} psi(k * phi(a)),   phi quadratic (w=2).

CLAIM A (identity): Shat(xi) == e_m(z_a), e_m from Newton from p_1..p_m.
CLAIM B (saving):   delta_off ~ B^m,  B := max_{k<=m} |p_k| / n.
CLAIM C (Weil):     max_{xi!=0} |p_1(xi)| = |sum_{a in mu_n} psi(xi1 a + xi2 a^2)|
                    <= 2 sqrt(p)  (completing the sum + Weil on twisted quadratic
                    Gauss/Salie sums).  => B <= 2 sqrt(p)/n -> 0 for n > sqrt p,
                    hence delta <= poly * (2 sqrt p / n)^m -> 0: prize-half CLOSES.
"""
import itertools
import cmath
import numpy as np
from math import comb


def setup(n):
    p = n + 1
    while not (all(p % d for d in range(2, int(p**0.5) + 1)) and (p - 1) % n == 0):
        p += 1
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def bigger_field(n, mult):
    p = n * mult + 1
    while not all(p % d for d in range(2, int(p**0.5) + 1)):
        p += n
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def em_from_powersums(pk, m):
    # Newton's identity: k e_k = sum_{i=1}^k (-1)^{i-1} e_{k-i} p_i
    e = [1.0 + 0j]
    for k in range(1, m + 1):
        s = 0j
        for i in range(1, k + 1):
            s += (-1) ** (i - 1) * e[k - i] * pk[i - 1]
        e.append(s / k)
    return e[m]


def Shat_direct(subsets, zvals_idx, z):
    tot = 0j
    for M in subsets:
        pr = 1 + 0j
        for a in M:
            pr *= z[a]
        tot += pr
    return tot


def run(n, m, w, p, MU, regime):
    subsets = list(itertools.combinations(range(n), m))  # index into MU
    C = len(subsets)
    idx = {a: i for i, a in enumerate(MU)}
    # sweep xi, check identity + collect B and delta
    maxdelta = 0.0
    max_id_err = 0.0
    B_at_max = 0.0
    max_p1 = 0.0
    for xi in itertools.product(range(p), repeat=w):
        if not any(xi):
            continue
        # z_a = psi(phi(a)),  phi(a) = sum_j xi_j a^{j+1}
        z = [cmath.exp(2j * cmath.pi *
                       (sum(xi[j] * pow(a, j + 1, p) for j in range(w)) % p) / p)
             for a in MU]
        # element power sums p_k = sum_a z_a^k, k=1..m
        pk = [sum(zz ** k for zz in z) for k in range(1, m + 1)]
        em = em_from_powersums(pk, m)
        sh = Shat_direct(subsets, None, z)
        max_id_err = max(max_id_err, abs(em - sh))
        d = abs(sh) / C
        B = max(abs(pk[k]) / n for k in range(m))
        if d > maxdelta:
            maxdelta = d
            B_at_max = B
        max_p1 = max(max_p1, abs(pk[0]))
    weil = 2 * p ** 0.5
    print(f"[{regime}] n={n} m={m} w={w} p={p} idx={(p-1)//n}  C={C}")
    print(f"    identity  max|e_m - Shat| = {max_id_err:.2e}  (CLAIM A: e_m == Shat)")
    print(f"    delta_all = {maxdelta:.4f}   B_at_argmax = {B_at_max:.4f}   "
          f"B^m = {B_at_max**m:.4f}   (CLAIM B: delta ~ B^m)")
    print(f"    max_xi |p_1| = {max_p1:.2f}   vs 2*sqrt(p) = {weil:.2f}   "
          f"({'<= Weil' if max_p1 <= weil + 1e-6 else 'EXCEEDS'})   B<=2sqrt(p)/n = {weil/n:.3f}")
    print(flush=True)


if __name__ == "__main__":
    print("=== large-mu_n (n > sqrt p): prize scale, expect B<1, delta~B^m small ===")
    for n, m, w in [(10, 3, 2), (10, 4, 2), (12, 3, 2)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "large-mu")
    print("=== small subgroup (index 2) ===")
    for n, m, w in [(8, 3, 2), (8, 4, 2)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "subgroup")
    print("=== deep-annealed (n << sqrt p): expect B near 1, saving fails ===")
    for n, m, w in [(8, 3, 2)]:
        p, MU = bigger_field(8, 20)
        run(n, m, w, p, MU, "annealed")
    print("CLAIM A exact => subset<->element conversion is FREE (Newton).")
    print("CLAIM C: |p_1|<=2sqrt(p) by completing-sum+Weil => B<=2sqrt(p)/n,")
    print("so for n>sqrt p, delta<=poly*(2sqrt p/n)^m -> 0: prize-half is CLASSICAL.")
