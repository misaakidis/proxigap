#!/usr/bin/env python3
"""Independent certification, in exact rational arithmetic, that
     LP2(n,k,q,d) = LP1(n,k,q,d) = C(n,k)/C(n-d,k)   for 0 <= d <= n-k
by exhibiting BOTH a feasible primal (from the simplex) and the explicit feasible dual
     F(w) = C(n-w,k)/C(n-d,k)
and checking weak duality closes. No reliance on the simplex being correct.
Agent's work.  Not vouched by the orchestrator."""
import sys
from fractions import Fraction
from math import comb
sys.path.insert(0, "/home/user/proxigap/experiments")
from two_sided_lp import krawtchouk_table, mds_dual_weights, solve_cell, lg


def check(n, k, q, d, verbose=True):
    K = krawtchouk_table(n, q); A = mds_dual_weights(n, k, q); N = q ** k
    pack = Fraction(comb(n, k), comb(n - d, k))
    ok = {}

    # ---- DUAL side: F(w) = C(n-w,k)/C(n-d,k) is degree-k in w, so its Krawtchouk support
    #      is contained in {0..k}; nu_0 = E[F]; nu_{j>k} = 0 so the (iii) penalty is ZERO.
    Fv = [Fraction(comb(n - w, k), comb(n - d, k)) for w in range(n + 1)]
    ok["dual_majorant"] = all(Fv[w] >= (1 if w <= d else 0) for w in range(n + 1))
    # nu_j = [q^n C(n,j)(q-1)^j]^{-1} sum_w C(n,w)(q-1)^w F(w) K_j(w)
    nu = []
    for j in range(n + 1):
        s = sum(Fraction(comb(n, w) * (q - 1) ** w) * Fv[w] * K[j][w] for w in range(n + 1))
        nu.append(s / (q ** n * comb(n, j) * (q - 1) ** j))
    ok["dual_nu_hi_all_zero"] = all(nu[j] == 0 for j in range(k + 1, n + 1))
    ok["dual_reconstructs_F"] = all(sum(nu[j] * K[j][w] for j in range(n + 1)) == Fv[w]
                                    for w in range(n + 1))
    dual_cost = nu[0] + sum(A[j] * abs(nu[j]) for j in range(k + 1, n + 1))
    ok["dual_cost_eq_packing"] = (dual_cost * N == pack)

    # ---- PRIMAL side: take the simplex vertex and verify it exactly.
    r = solve_cell(n, k, q, d, K, A, True)
    b = r["b"]
    ok["primal_nonneg"] = all(x >= 0 for x in b)
    ok["primal_(i)"] = (sum(b) == 1)
    ok["primal_(ii)"] = all(sum(b[w] * K[j][w] for w in range(n + 1)) == 0
                            for j in range(1, k + 1))
    ok["primal_(iii)"] = all(abs(sum(b[w] * K[j][w] for w in range(n + 1))) <= A[j]
                             for j in range(k + 1, n + 1))
    obj = sum(b[w] for w in range(d + 1))
    ok["primal_obj_eq_packing"] = (obj * N == pack)
    ok["duality_gap_zero"] = (obj == dual_cost)

    if verbose:
        print(f"n={n} k={k} q={q} d={d}: packing=C({n},{k})/C({n-d},{k})="
              f"{pack} = 2^{lg(pack):.5f}")
        for kk, vv in ok.items():
            print(f"    {kk:26s} {vv}")
    return all(ok.values()), ok


if __name__ == "__main__":
    cases = [(8, 4, 9, 3), (8, 4, 9, 0), (16, 8, 17, 7), (16, 8, 17, 6), (16, 8, 97, 7),
             (32, 16, 97, 12), (32, 16, 97, 14), (32, 16, 193, 15), (64, 32, 193, 28),
             (64, 32, 193, 30)]
    allok = True
    for (n, k, q, d) in cases:
        good, _ = check(n, k, q, d)
        allok = allok and good
    print("\nALL CERTIFICATES VALID:", allok)
