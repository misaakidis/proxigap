#!/usr/bin/env python3
r"""THE QUENCHED delta*: the ACTUAL C1 object (not the vertical/annealed model).

G(z) = #{ m-subsets S of mu_n : power-sum syndrome (sum a, sum a^2) = z mod p },
N_bar = max_{z != 0} G(z)  (worst-case list over the ~p^2 nonzero syndromes).
Typical (annealed) = C(n,m) / (#nonzero syndromes) ~ C(n,m)/p^2.

Self-averaging (C1): N_bar ~ typical, with square-root fluctuation. Measure:
  ratio      = N_bar / typical           (-> 1 if self-averaging)
  fluct_norm = (N_bar - typical)/sqrt(typical)   (bounded => sqrt fluctuation;
               growing with p => super-sqrt = C1 in danger)
  quenched delta*_q := p-exponent of (N_bar - typical) minus (1/2)*p-exponent(typical)
Enumerate exactly for small n (n=16: 12870 subsets; n=20: 184756; n=24: 2.7M).
mu_n = order-n subgroup of F_p^x, needs n | p-1 (smooth 2-power n, w=2).
"""
import math, itertools, time
import numpy as np


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0: nn //= q
        q += 1
    if nn > 1: fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu_n(p, n):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x); x = x * h % p
    return np.array(out, dtype=np.int64)


def syndrome_hist(p, n, m):
    """G(z) over all m-subsets of mu_n; return N_bar (max over z!=0), typical, and
    the z-moment array for higher-moment discrepancy."""
    H = mu_n(p, n)
    H2 = (H * H) % p
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[combs].sum(axis=1) % p
    s2 = H2[combs].sum(axis=1) % p
    key = s1 * p + s2                                   # encode syndrome
    vals, counts = np.unique(key, return_counts=True)
    # exclude z=(0,0)
    zero = 0 * p + 0
    mask = vals != zero
    G = counts[mask]
    total = int(counts.sum())
    n_synd = len(vals) - (0 if mask.all() else 1)       # #distinct nonzero syndromes
    Nbar = int(G.max()) if len(G) else 0
    typ = (total - (int(counts[vals == zero].sum()) if (vals == zero).any() else 0)) / max(1, n_synd)
    return Nbar, typ, G, total, n_synd


def theil_sen(xs, ys):
    sl = []
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            if xs[j] != xs[i]:
                sl.append((ys[j] - ys[i]) / (xs[j] - xs[i]))
    sl.sort()
    return sl[len(sl) // 2] if sl else float('nan')


def run(n, m, primes):
    print(f"\n=== n={n}, m={m}, w=2  (C(n,m)={math.comb(n,m)}) ===")
    print(f"{'p':>6}{'N_bar':>8}{'typical':>10}{'ratio':>8}{'(Nb-typ)/sqrt(typ)':>20}")
    rows = []
    for p in primes:
        if (p - 1) % n or not is_prime(p): continue
        t0 = time.time()
        Nbar, typ, G, tot, ns = syndrome_hist(p, n, m)
        fn = (Nbar - typ) / math.sqrt(typ) if typ > 0 else float('nan')
        rows.append((p, Nbar, typ, fn))
        print(f"{p:>6}{Nbar:>8}{typ:>10.2f}{Nbar/typ:>8.3f}{fn:>20.3f}"
              f"   [{time.time()-t0:.1f}s]")
    # scaling: is (N_bar - typical) ~ sqrt(typical) (self-averaging) or bigger?
    good = [(p, Nb, ty, fn) for (p, Nb, ty, fn) in rows if ty > 0 and Nb > ty]
    if len(good) >= 3:
        xs = [math.log(p) for p, _, _, _ in good]
        ye = [math.log(Nb - ty) for _, Nb, ty, _ in good]
        yt = [math.log(ty) for _, _, ty, _ in good]
        be = theil_sen(xs, ye); bt = theil_sen(xs, yt)
        dq = be - 0.5 * bt
        print(f"  excess ~ p^{be:.2f}, typical ~ p^{bt:.2f}  =>  quenched delta*_q = "
              f"{dq:+.3f}")
        print(f"  (delta*_q ~ 0 => N_bar-typical ~ sqrt(typical): SELF-AVERAGING;")
        print(f"   delta*_q > 0 => super-sqrt worst-case: C1 in danger at this n)")
        fns = [fn for *_, fn in good]
        print(f"  fluct_norm (Nb-typ)/sqrt(typ): median={np.median(fns):.2f} "
              f"range=[{min(fns):.2f},{max(fns):.2f}]  "
              f"{'BOUNDED' if max(fns)<3*min(fns)+3 else 'GROWING?'}")


if __name__ == "__main__":
    print("DENSE REGIME ONLY (typical = C(n,m)/p^2 >= ~10); sparse regime is a")
    print("floor artifact (N_bar>=2 while typical->0). C1 lives in the dense regime.")
    # n=24 dense: primes ==1 mod 24 with typical>=~10 (p<=~500)
    C24 = math.comb(24, 12)
    P24 = [p for p in range(25, 520) if is_prime(p) and (p - 1) % 24 == 0
           and C24 / p ** 2 >= 8]
    run(24, 12, P24)

    # MATCHED-TYPICAL band: (n,p) with typical ~ 25-50, growing n with p.
    # This is the quenched analog of rho~1: hold the density fixed as scale grows.
    print("\n=== MATCHED-TYPICAL band (typical ~ 25-50; n grows with p) ===")
    print("tests self-averaging at FIXED density as the problem size grows:")
    print(f"{'n':>3}{'m':>3}{'p':>6}{'N_bar':>7}{'typical':>9}{'ratio':>7}")
    band = []
    for (n, m) in [(16, 8), (20, 10), (24, 12)]:
        C = math.comb(n, m)
        # pick the prime ==1 mod n making typical closest to 35
        best = None
        for p in range(n + 1, 2000):
            if is_prime(p) and (p - 1) % n == 0:
                typ = C / p ** 2
                if best is None or abs(typ - 35) < abs(best[1] - 35):
                    best = (p, typ)
        p = best[0]
        Nbar, typ, G, tot, ns = syndrome_hist(p, n, m)
        band.append((n, p, Nbar, typ))
        print(f"{n:>3}{m:>3}{p:>6}{Nbar:>7}{typ:>9.1f}{Nbar/typ:>7.3f}")
    if len(band) >= 3:
        ratios = [Nb / ty for _, _, Nb, ty in band]
        print(f"  ratio N_bar/typical across the band: {[round(r,2) for r in ratios]}")
        print(f"  {'BOUNDED (self-averaging at fixed density)' if max(ratios)<2*min(ratios) else 'GROWING (worst-case outruns typical)'}")
        # delta*_q via matched band: N_bar ~ typical * (excess); excess exponent
        xs = [math.log(p) for _, p, _, _ in band]
        ye = [math.log(max(1e-9, Nb - ty)) for _, _, Nb, ty in band]
        yt = [math.log(ty) for _, _, _, ty in band]
        be = theil_sen(xs, ye); bt = theil_sen(xs, yt)
        print(f"  matched-band: excess~p^{be:.2f}, typ~p^{bt:.2f}, "
              f"delta*_q(matched)={be-0.5*bt:+.3f}")
