#!/usr/bin/env python3
"""
stabiliser_structure.py -- how short can a sporadic orbit be?  (w = 2)

THEOREM (proved here, verified below).  Let n = 2^v, w >= 1, d0 = least power of
two exceeding w.  Let M be an m-subset of mu_n with p_1 = ... = p_w = 0, and let
Stab(M) = {lam in mu_n : lam M = M} = mu_t (a subgroup, so t | n).

  (i)  M is a union of mu_t-cosets.
  (ii) If t >= d0 then p_j(M) = 0 for j = 1..w AUTOMATICALLY, and M is exactly a
       characteristic-zero solution (a mu_t-coset union), i.e. M is in Lambda_0.
       [because p_j(M) = sum_cosets x^j * sum_{zeta in mu_t} zeta^j, and
        sum_{zeta in mu_t} zeta^j = 0 unless t | j; here t >= d0 > w >= j.]
  (iii) Hence a SPORADIC M has t <= d0/2, so |orbit| = n/t >= 2n/d0.

At w = 2: d0 = 4, so a sporadic orbit has t in {1, 2} and length n or n/2.
=> Sum|O|  and  n*N_sp  differ by AT MOST A FACTOR 2.  Only constants change.

Consequences, all checked below:
  * m odd  => no mu_2-stable sets at all => the old identity G(0)=L0+n*N_sp HOLDS.
  * m = 4  => the mu_2-stable solutions are exactly the mu_4-cosets (char-0),
              so there are no short SPORADIC orbits and the identity HOLDS.
  * m even, m >= 6 => short sporadic orbits can occur; the identity FAILS.

COUNTING THE SHORT ORBITS EXACTLY AND CHEAPLY.  A mu_2-stable M is a union of
m/2 antipodal pairs {a,-a}.  The map {a,-a} -> a^2 is a bijection from antipodal
pairs of mu_n onto mu_{n/2}, and p_2(M) = 2 * sum(a_i^2).  So

    #{mu_2-stable solutions} = #{(m/2)-subsets B of mu_{n/2} with sum B = 0}

a ONE-condition count (O(m p) DP), and the mu_4-stable ones among them are the B
that are themselves unions of antipodal pairs, i.e. C(n/4, m/4) of them.

Usage: python3 experiments/stabiliser_structure.py
"""
import sys, math
import numpy as np

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import mu_list, lambda0
from fibre_distribution_exact import fibre_table


def count_sum_zero(p, n2, k, S2=None):
    """#{k-subsets of mu_{n2} with sum = 0}.  DP over one coordinate: O(n2 k p)."""
    if S2 is None:
        S2 = mu_list(p, n2)
    f = np.zeros((k + 1, p), dtype=object)
    f[0, 0] = 1
    for x in S2:
        for j in range(min(k, len(S2)), 0, -1):
            f[j] += np.roll(f[j - 1], x)
    return int(f[k, 0])


def analyse(p, n, m):
    """Exact orbit-length bookkeeping at the z=0 fibre."""
    G = int(fibre_table(p, n, m)[0, 0])
    l0 = lambda0(n, m)                                  # char-0 sets, = C(n/4, m/4)

    if m % 2 == 0:
        mu2_stable = count_sum_zero(p, n // 2, m // 2)  # all mu_2-stable solutions
    else:
        mu2_stable = 0
    # char-0 sets are mu_4-stable hence mu_2-stable, and are counted inside mu2_stable
    short_sporadic = mu2_stable - l0                    # stabiliser exactly mu_2
    full_sporadic = G - l0 - short_sporadic             # stabiliser trivial

    ok_short = (short_sporadic >= 0) and (short_sporadic % (n // 2) == 0)
    ok_full = (full_sporadic >= 0) and (full_sporadic % n == 0)

    n_short = short_sporadic // (n // 2) if ok_short else float("nan")
    n_full = full_sporadic // n if ok_full else float("nan")
    n_orb = n_short + n_full
    sum_O = G - l0                                      # = Sum|O| over sporadic orbits
    ratio = sum_O / (n * n_orb) if n_orb else float("nan")
    return dict(p=p, n=n, m=m, G=G, l0=l0, mu2=mu2_stable,
                short=short_sporadic, full=full_sporadic,
                n_short=n_short, n_full=n_full, n_orb=n_orb,
                sum_O=sum_O, old_form=(sum_O / n), ratio=ratio,
                ok=ok_short and ok_full)


def main():
    print("Sporadic orbit lengths at w=2.  THEOREM: stabiliser is mu_1 or mu_2 only,")
    print("so |O| in {n, n/2} and  Sum|O| / (n*N_sp)  lies in [1/2, 1].\n")
    print(f"{'n':>4}{'m':>4}{'p':>6}{'G(0)':>10}{'Lam0':>6}{'mu2-stab':>10}"
          f"{'short sets':>11}{'full sets':>11}{'#short':>8}{'#full':>7}"
          f"{'N_sp':>7}{'old (G-L0)/n':>14}{'Sum|O|/(n N_sp)':>17}{'ok':>4}")
    rows = []
    jobs = []
    for p in (97, 193, 257, 449):
        for m in (4, 5, 6, 7, 8, 10, 12, 16):
            jobs.append((32, m, p))
    for p in (193, 257, 449):
        for m in (4, 6, 8):
            jobs.append((64, m, p))
    for n, m, p in jobs:
        r = analyse(p, n, m)
        rows.append(r)
        print(f"{n:>4}{m:>4}{p:>6}{r['G']:>10}{r['l0']:>6}{r['mu2']:>10}"
              f"{r['short']:>11}{r['full']:>11}{r['n_short']:>8}{r['n_full']:>7}"
              f"{r['n_orb']:>7}{r['old_form']:>14.1f}{r['ratio']:>17.4f}"
              f"{'OK' if r['ok'] else 'BAD':>4}")

    print("\n--- VERDICT ---")
    bad = [r for r in rows if not r["ok"]]
    print(f"  divisibility checks (short % (n/2) == 0 and full % n == 0): "
          f"{len(rows)-len(bad)}/{len(rows)} OK"
          + (f"   FAILURES: {[(r['n'],r['m'],r['p']) for r in bad]}" if bad else ""))
    rr = np.array([r["ratio"] for r in rows if r["n_orb"]])
    print(f"  Sum|O|/(n*N_sp): min={rr.min():.4f} max={rr.max():.4f} "
          f"mean={rr.mean():.4f}   [theorem says in [0.5, 1.0]]")
    odd = [r for r in rows if r["m"] % 2 == 1]
    m4 = [r for r in rows if r["m"] == 4]
    print(f"  m odd  : short orbits = {sorted({r['n_short'] for r in odd})} "
          "(theorem: always 0, so the OLD identity holds)")
    print(f"  m = 4  : short orbits = {sorted({r['n_short'] for r in m4})} "
          "(theorem: always 0, so the OLD identity holds)")
    ev = [r for r in rows if r["m"] >= 6 and r["m"] % 2 == 0]
    nz = [r for r in ev if r["n_short"] > 0]
    print(f"  m even >= 6: {len(nz)}/{len(ev)} cases have short orbits; "
          f"max #short = {max((r['n_short'] for r in ev), default=0)}, "
          f"max share of orbits = "
          f"{max((r['n_short']/r['n_orb'] for r in ev if r['n_orb']), default=0):.3f}")

    print("\n  asymptotic check: predicted #short/#full ~ 2 p C(n/2,m/2)/C(n,m)")
    print(f"  {'n':>4}{'m':>4}{'p':>6}{'#short':>8}{'#full':>8}{'measured':>10}{'predicted':>11}")
    for r in rows:
        if r["m"] % 2 or r["m"] < 6 or not r["n_orb"]:
            continue
        pred = 2 * r["p"] * math.comb(r["n"] // 2, r["m"] // 2) / math.comb(r["n"], r["m"])
        meas = r["n_short"] / r["n_full"] if r["n_full"] else float("inf")
        print(f"  {r['n']:>4}{r['m']:>4}{r['p']:>6}{r['n_short']:>8}{r['n_full']:>8}"
              f"{meas:>10.4f}{pred:>11.4f}")


if __name__ == "__main__":
    main()
