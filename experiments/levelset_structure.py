#!/usr/bin/env python3
"""
levelset_structure.py -- the inverse problem for large values of W.

X(t,u) = |W(t,u)|^2 / n,  W(t,u) = sum_{a in mu_n} e_p(t a + u a^2),  n ~ sqrt p.
Completing the square, W(t,u) = e_p(-t^2/4u) * sum_a e_p(u (a+c)^2)  with  c = t/(2u),
so |W| is the Fourier coefficient at u of B_c = {(a+c)^2 : a in mu_n}.  We ask what (u,c)
must be for |W| to be large.

KNOWN symmetry (must be quotiented out before claiming "structure"): the twisted dilation
    (u,t) -> (u h^2, t h),  h in mu_n     leaves |W| invariant,
which in (u,c) reads (u,c) -> (u h^2, c/h).  So level sets are unions of orbits of size ~n,
with invariants (coset of c mod mu_n, coset of u mod mu_{n/2}).

For each u != 0 one length-p FFT gives W(.,u) for all t.  Full coverage over (t,u).

Usage: python3 experiments/levelset_structure.py
"""
import numpy as np, math, sys
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from uline_energy import subgroup, find_crit_prime


def level_sets(p, n, lambdas, collect_from):
    """Return counts |L_lambda| for each lambda, and the explicit (u,c) list for
    lambda >= collect_from."""
    S = np.array(subgroup(p, n)[0], dtype=np.int64)
    sq = (S * S) % p
    w = np.exp(2j * np.pi * np.arange(p) / p)
    counts = {lam: 0 for lam in lambdas}
    pts = []
    inv2 = pow(2, p - 2, p)
    for u in range(1, p):
        g = np.zeros(p, dtype=complex)
        g[S] = w[(u * sq) % p]
        X = (np.abs(np.fft.fft(g)) ** 2) / n
        for lam in lambdas:
            counts[lam] += int((X >= lam).sum())
        idx = np.nonzero(X >= collect_from)[0]
        if idx.size:
            invu = pow(int(u), p - 2, p)
            for t in idx.tolist():
                c = (t * inv2 % p) * invu % p
                pts.append((u, c, float(X[t])))
    return counts, pts


def structure_report(p, n, pts, lam):
    """Raw structure of L_lam in (u,c): orbit count, coset spread, specialness of u."""
    sel = [(u, c, x) for (u, c, x) in pts if x >= lam]
    if not sel:
        return f"  lam={lam:>4}: EMPTY"
    S = set(int(x) for x in subgroup(p, n)[0])
    Shalf = set(int(x) for x in subgroup(p, n // 2)[0])
    d = (p - 1) // n
    # discrete-log cosets: build once
    g = subgroup(p, n)[1]
    dl = {}
    x = 1
    for e in range(p - 1):
        dl[x] = e
        x = x * g % p
    ccos = Counter(dl[c] % d for (u, c, _) in sel if c != 0)
    ucos = Counter(dl[u] % (2 * d) for (u, c, _) in sel if u != 0)
    n_in_mun = sum(1 for (u, c, _) in sel if u in S)
    n_c_in_mun = sum(1 for (u, c, _) in sel if c in S)
    qr = sum(1 for (u, c, _) in sel if pow(u, (p - 1) // 2, p) == 1)
    N = len(sel)
    return (f"  lam={lam:>4}: |L|={N:>7}  orbits~|L|/n={N / n:>9.1f}  "
            f"distinct c-cosets={len(ccos):>5}/{d}  max per c-coset={max(ccos.values()) if ccos else 0:>4}  "
            f"distinct u-cosets={len(ucos):>5}/{2 * d}  "
            f"u in mu_n:{n_in_mun}({100 * n_in_mun / N:.1f}%, exp {100 * n / p:.1f}%)  "
            f"c in mu_n:{n_c_in_mun}({100 * n_c_in_mun / N:.1f}%)  "
            f"u a QR:{qr}({100 * qr / N:.1f}%, exp 50%)")


def significance(p, n, lambdas=(8, 10, 12), T=3000):
    """THE DECISIVE TEST.  Quotient the level set by BOTH known symmetries and compare the
    coset spread to a random null.

      * twisted dilation (u,t)->(u h^2, t h): orbit invariant  I = t^2/(4u).
      * conjugation |W(t,u)|=|W(-t,-u)|: maps I -> -I, and -1 in mu_n, so it pairs orbits
        WITHIN THE SAME coset.  The naive null (K independent orbits) therefore double-counts;
        the correct null uses Keff = #conjugation-pairs.
    """
    import random
    S = np.array(subgroup(p, n)[0], dtype=np.int64)
    sq = (S * S) % p
    w = np.exp(2j * np.pi * np.arange(p) / p)
    inv4 = pow(4, p - 2, p)
    d = (p - 1) // n
    g0 = subgroup(p, n)[1]
    dl = {}
    x = 1
    for e in range(p - 1):
        dl[x] = e
        x = x * g0 % p
    zf = lambda o, m, s: (o - m) / s if s > 1e-9 else float('nan')
    print(f"  {'lam':>4} {'K':>6} {'Keff':>6} {'cosetsOBS':>10} {'null(K)':>16} {'z':>7} "
          f"{'null(Keff)':>16} {'z_corrected':>12}")
    for lam in lambdas:
        invs = set()
        for u in range(1, p):
            g = np.zeros(p, dtype=complex)
            g[S] = w[(u * sq) % p]
            X = (np.abs(np.fft.fft(g)) ** 2) / n
            X[0] = -1                                   # drop the pure sector t=0
            for t in np.nonzero(X >= lam)[0].tolist():
                invs.add((t * t % p) * pow(u, p - 2, p) % p * inv4 % p)
        invs.discard(0)
        if not invs:
            print(f"  {lam:>4}  EMPTY")
            continue
        K = len(invs)
        Keff = len(set(min(i, (p - i) % p) for i in invs))
        obs = len(set(dl[i] % d for i in invs))
        r1 = [len(set(random.randrange(d) for _ in range(K))) for _ in range(T)]
        r2 = [len(set(random.randrange(d) for _ in range(Keff))) for _ in range(T)]
        m1 = sum(r1) / T; s1 = (sum((r - m1) ** 2 for r in r1) / T) ** .5
        m2 = sum(r2) / T; s2 = (sum((r - m2) ** 2 for r in r2) / T) ** .5
        print(f"  {lam:>4} {K:>6} {Keff:>6} {obs:>10} {f'{m1:.1f}+-{s1:.1f}':>16} "
              f"{zf(obs, m1, s1):>7.1f} {f'{m2:.1f}+-{s2:.1f}':>16} {zf(obs, m2, s2):>12.1f}")


def main():
    lambdas = [2, 3, 5, 8, 12, 16, 20]
    for v in [6, 7]:
        p, n, _ = find_crit_prime(v)
        print(f"\n===== p={p}, n={n} (rho={n / math.sqrt(p):.3f}), FULL coverage over (t,u) =====")
        counts, pts = level_sets(p, n, lambdas, collect_from=8)
        print(f"  {'lam':>4} {'|L_lam|':>10} {'/p^2':>10} {'e^-lam':>10} {'ratio':>7} "
              f"{'2/lam^2 (Cheb)':>15} {'lam^-3':>10}")
        for lam in lambdas:
            f = counts[lam] / p ** 2
            print(f"  {lam:>4} {counts[lam]:>10} {f:>10.3e} {math.exp(-lam):>10.3e} "
                  f"{f / math.exp(-lam):>7.2f} {2 / lam ** 2:>15.3e} {lam ** -3.0:>10.3e}")
        print("  --- raw structure of the large-value sets (in (u,c) coords) ---")
        for lam in [8, 12, 16, 20]:
            print(structure_report(p, n, pts, lam))
        print("  --- DECISIVE: coset spread vs random null, before/after the conjugation symmetry ---")
        significance(p, n)


if __name__ == "__main__":
    main()
