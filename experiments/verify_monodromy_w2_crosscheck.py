"""
INDEPENDENT cross-check of the p^{5/2} first-cohomological-stratum number
(STATE.md "safe to do independently"; base note monodromy_w2_execution.md §4).

Object (w=2): P(xi) = (1/d) sum_j T_j(xi),  d = (p-1)/s,
  T_j(xi) = sum_{a in F_p^*} chi_j(a) psi(xi_1 a + xi_2 a^2),
  chi_j = the d characters trivial on mu_s  (chi_j(a) = exp(2pi i j*ind(a)/d)),
  psi(x) = exp(2pi i x/p).
The k=3 twist-isotypic correlation
  F_3(J;J') = (1/p^2) sum_xi  T_{j1}T_{j2}T_{j3} * conj(T_{j1'}T_{j2'}T_{j3'}).
Classes (torus rule: F=0 unless sum J == sum J' mod d):
  paired            : {J} = {J'} as multisets  ->  ~ p^4 (untwisted top comp.)
  non-paired sum-res: sum J == sum J' mod d, not paired  ->  CLAIM ~ p^{5/2}
Reproduce their measured max|F_3| (8.1e3 @ p=41 d=2, 1.7e5 @ p=97 d=3) and the
exponent trend toward 5/2, from an INDEPENDENT implementation.
"""
import itertools, math, cmath
import numpy as np

def primitive_root(p):
    fac = {}; n = p - 1; d = 2
    while d * d <= n:
        while n % d == 0: fac[d] = 1; n //= d
        d += 1
    if n > 1: fac[n] = 1
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g

def discrete_logs(p, g):
    ind = [0] * p; x = 1
    for k in range(p - 1):
        ind[x] = k; x = (x * g) % p
    return ind  # ind[a] = log_g(a), a in 1..p-1

def compute_T(p, d):
    """T[j] : p x p complex, T_j(xi_1, xi_2)."""
    g = primitive_root(p); ind = discrete_logs(p, g)
    s = (p - 1) // d
    assert s * d == p - 1
    tp = 2j * math.pi / p
    zd = 2j * math.pi / d
    xi1 = np.arange(p).reshape(p, 1); xi2 = np.arange(p).reshape(1, p)
    T = [np.zeros((p, p), dtype=complex) for _ in range(d)]
    for a in range(1, p):
        a2 = (a * a) % p
        phase = np.exp(tp * ((xi1 * a + xi2 * a2) % p))   # rank-1 psi(xi.v_a)
        la = ind[a]
        for j in range(d):
            T[j] += cmath.exp(zd * j * la) * phase
    return T, s

def crosscheck(p, d):
    T, s = compute_T(p, d)
    triples = list(itertools.product(range(d), repeat=3))
    Prod = {J: (T[J[0]] * T[J[1]] * T[J[2]]) for J in triples}
    inv_p2 = 1.0 / p**2
    max_paired = 0.0; max_nonpaired = 0.0; max_nonres = 0.0
    n_np = 0
    for J in triples:
        sJ = sum(J) % d; mJ = tuple(sorted(J))
        for Jp in triples:
            F = inv_p2 * np.vdot(Prod[Jp], Prod[J])   # sum_xi Prod_J conj(Prod_J')
            aF = abs(F)
            if (sum(Jp) % d) != sJ:
                max_nonres = max(max_nonres, aF)
            elif tuple(sorted(Jp)) == mJ:
                max_paired = max(max_paired, aF)
            else:
                max_nonpaired = max(max_nonpaired, aF); n_np += 1
    exp_np = math.log(max_nonpaired) / math.log(p) if max_nonpaired > 0 else float('nan')
    return dict(p=p, d=d, s=s, max_nonres=max_nonres, max_paired=max_paired,
                max_nonpaired=max_nonpaired, exp_np=exp_np,
                paired_over_p4=max_paired / p**4,
                np_over_p2p5=max_nonpaired / p**2.5, n_np=n_np)

if __name__ == "__main__":
    print("Reproduce their two points, then fit the exponent (d=2 series):")
    print(f"{'p':>5} {'d':>2} {'s':>4} {'max|F3|non-res':>14} {'max|F3|paired':>14} "
          f"{'max|F3|nonpair':>14} {'/p^4':>7} {'exp_np':>7} {'/p^2.5':>7}")
    cases = [(41, 2), (97, 3),                       # their exact measured points
             (73, 2), (89, 2), (113, 2), (137, 2)]   # d=2 series for the exponent fit
    for p, d in cases:
        r = crosscheck(p, d)
        print(f"{r['p']:>5} {r['d']:>2} {r['s']:>4} {r['max_nonres']:>14.2e} "
              f"{r['max_paired']:>14.2e} {r['max_nonpaired']:>14.2e} "
              f"{r['paired_over_p4']:>7.3f} {r['exp_np']:>7.3f} {r['np_over_p2p5']:>7.3f}")
