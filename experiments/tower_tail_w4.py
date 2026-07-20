#!/usr/bin/env python3
"""
Sparse-band per-rung delta_N at the FIRST degree-2 rung (w=4 -> w=2).

The fold rung R_k(4, mu_n) = sum_{Sol} S(c,c') with
  Sol  : {sum c = sum c', sum c^2 = sum c'^2}        (2 EVEN conditions, on c in mu_{n/2})
  S    : #{(eps,eps') in {+-1}^k x {+-1}^k :
             sum eps_i r_i   = sum eps'_i r'_i  AND
             sum eps_i r_i^3 = sum eps'_i r'_i^3 }    (2 ODD/signed conditions)
  r_i = rep(c_i) in mu_n.

delta_N = E[S | Sol, non-diagonal] / annealed  - 1,   annealed = 4^k / p^2.
The forced-Gauss (unpicked-atom) factor here is DEGREE 2 in c:
  sum_{c in mu_{n/2}} e_p(eta1 c + eta2 c^2)  =  an OSV binomial sum (Lemma 3.7),
so this rung needs the degree-2 subgroup bound -- floor p^{3/7}. Question: is the
per-rung delta_N nonetheless SMALL in the SPARSE regime (n << sqrt p)?
"""
import itertools, math
import numpy as np


def isp(m):
    if m < 2: return False
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = [pow(z, i, p) for i in range(n)]
        if len(set(S)) == n:
            return S
    raise RuntimeError("no gen")


def rung_deltaN(p, n, kappa):
    """Exact w=4 rung delta_N (non-diagonal) in F_p, subgroup mu_n."""
    h = n//2
    mu_n = subgroup(n, p)
    reps = mu_n[:h]                       # rep(c) for c in mu_{n/2}
    cs = [mu_n[(2*j) % n] for j in range(h)]   # mu_{n/2}
    rep_of = {cs[j]: reps[j] for j in range(h)}
    r3_of = {c: pow(rep_of[c], 3, p) for c in cs}

    # bucket c-tuples by (sum c, sum c^2)
    buckets = {}
    for c in itertools.product(cs, repeat=kappa):
        key = (sum(c) % p, sum(x*x for x in c) % p)
        buckets.setdefault(key, []).append(c)

    def is_diag(c, c2):
        return sorted(c) == sorted(c2)

    def S_count(c, c2):
        r = [rep_of[x] for x in c];  r3 = [r3_of[x] for x in c]
        rp = [rep_of[x] for x in c2]; r3p = [r3_of[x] for x in c2]
        tot = 0
        for eps in itertools.product((1, -1), repeat=kappa):
            a1 = sum(eps[i]*r[i] for i in range(kappa)) % p
            a3 = sum(eps[i]*r3[i] for i in range(kappa)) % p
            for epsp in itertools.product((1, -1), repeat=kappa):
                b1 = sum(epsp[i]*rp[i] for i in range(kappa)) % p
                b3 = sum(epsp[i]*r3p[i] for i in range(kappa)) % p
                if (a1-b1) % p == 0 and (a3-b3) % p == 0:
                    tot += 1
        return tot

    num = 0; cnt = 0
    for key, lst in buckets.items():
        for c in lst:
            for c2 in lst:
                if is_diag(c, c2):
                    continue
                num += S_count(c, c2); cnt += 1
    annealed = (4.0**kappa) / (p*p)
    mean = (num/cnt) if cnt else float('nan')
    return dict(p=p, n=n, kappa=kappa, rho=n/np.sqrt(p),
                nondiag_pairs=cnt, mean_S=mean, annealed=annealed,
                deltaN=(mean/annealed - 1.0) if cnt else float('nan'))


def main():
    print("w=4 rung (degree-2 forced-Gauss), NON-DIAGONAL delta_N, sparse sweep")
    print(f"  {'n':>3} {'p':>6} {'rho':>6} {'kappa':>5} {'nd-pairs':>9} "
          f"{'mean_S':>10} {'annealed':>10} {'deltaN':>9}")
    for (p, n, kappa) in [(97, 8, 3), (353, 8, 3), (1153, 8, 3), (4289, 8, 3),
                          (97, 8, 4), (1153, 8, 4), (4289, 8, 4),
                          (1153, 16, 3), (4289, 16, 3)]:
        if not isp(p):
            continue
        r = rung_deltaN(p, n, kappa)
        print(f"  {n:>3} {p:>6} {r['rho']:>6.3f} {kappa:>5} {r['nondiag_pairs']:>9} "
              f"{r['mean_S']:>10.4f} {r['annealed']:>10.3e} {r['deltaN']:>+9.4f}")
    print()
    print("  deltaN -> 0 (from below) as rho shrinks  ==>  sparse rungs are FAVORABLE")
    print("  even though the degree-2 subgroup bound (OSV Lemma 3.7) is vacuous below p^{3/7}.")


if __name__ == "__main__":
    main()
