#!/usr/bin/env python3
r"""FIVE-LENS BRAINSTORM -- grounding the three most concrete new routes.

The open problem: pigeonhole-sharpness of the moment map Phi_h(A) = (p_1(A),..,p_h(A)) on
mu_n subset F_p -- equivalently, the fibre count f(v) = #{A : Phi_h(A)=v, |A|=j} is close to
its average C(n,j)/p^h for every v OTHER than the crystal directions.

THREE ROUTES, MEASURED:

 (I) VINOGRADOV.  R := sum_v f(v)^2 = #{(A,A') : p_i(A)=p_i(A') for i=1..h} is EXACTLY the
     finite-field Vinogradov mean value of the sequence (mu_n on the moment curve).  The
     variance of the fibres is Var = R/p^h - (C(n,j)/p^h)^2, and equidistribution-modulo-crystal
     says: after REMOVING the crystal fibres, the residual R is within a constant of the diagonal
     C(n,j).  Measure the crystal's share of the R-excess.

 (II) CHARACTER SUM / WEIL.  f(v) = p^{-h} sum_{t in F_p^h} e_p(-t.v) * S(t),
      S(t) := sum over weight-j subsets of e_p(t.Phi_h(A)).  The deviation of f from flat is
      controlled by |S(t)| for t != 0, and S(t) factorises through the ONE-VARIABLE character sum
          G(t) := sum_{a in mu_n} e_p(t_1 a + t_2 a^2 + ... + t_h a^h).
      CLAIM: |G(t)| is small (Weil/BGK cancellation) EXCEPT when the sparse polynomial
      f_t(x) = t_1 x + ... + t_h x^h is constant on M-cosets -- i.e. except in crystal
      directions.  Measure: the t with |G(t)| maximal are exactly the coset-periodic ones.

 (III) UNIVERSAL HASH / DILATION.  Re-key the window {1,..,h} by a dilation u in (Z/n)^*:
      Phi_h^{(u)}(A) = (p_u(A), p_{2u}(A), ..., p_{hu}(A)).  These are Galois-conjugate, all with
      the SAME crystal.  Averaging f_v over the phi(n) dilations is a Carter-Wegman universal-hash
      second moment.  Measure: does the AVERAGE-over-dilations fibre count equidistribute even
      where a single window does not?
"""
import itertools, cmath, math
from math import comb


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def root(p, n):
    return pow(primitive_root(p), (p - 1) // n, p)


def fibres(n, p, w, h, j):
    """f(v) over weight-j subsets, keyed by v = (p_1,..,p_h) mod p."""
    from collections import Counter
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(1, h + 1)]
    C = Counter()
    for A in itertools.combinations(range(n), j):
        v = tuple(sum(pw[i][a] for a in A) % p for i in range(h))
        C[v] += 1
    return C


def is_coset_dir(t, n, p, w, h):
    """Is the sparse polynomial f_t(x) = sum_i t_i x^i constant on M-cosets for some M=2^m|n,
    i.e. does f_t vanish to the pattern of a crystal direction? We test the cleaner surrogate:
    f_t is invariant under x -> x*zeta_{M} for the largest such M, equivalently t supported on
    frequencies that are multiples of n/M. Return the largest M for which f_t o (shift by n/M)
    equals f_t on mu_n (as a function)."""
    vals = {}
    for a in range(n):
        x = pow(w, a, p)
        vals[a] = sum(t[i - 1] * pow(x, i, p) for i in range(1, h + 1)) % p
    best = 1
    M = 2
    while M <= n:
        step = n // M
        if all(vals[a] == vals[(a + step) % n] for a in range(n)):
            best = M
        M *= 2
    return best


def main():
    print("=" * 94)
    print("(I) VINOGRADOV: R = sum_v f(v)^2 is the finite-field mean value; crystal's share of excess")
    print("=" * 94)
    n = 16
    print(f"  {'p':>6} {'h':>2} {'j':>2} {'C(n,j)':>8} {'R':>10} {'R-diag':>10}"
          f" {'crystal fibre f(0)':>18} {'f(0) share of (R-diag)':>22}")
    for p in (97, 193, 641):
        w = root(p, n)
        for h in (1, 2):
            for j in (6, 8):
                C = fibres(n, p, w, h, j)
                diag = comb(n, j)
                R = sum(v * v for v in C.values())
                f0 = C.get(tuple([0] * h), 0)
                # crystal contribution to R: the structured fibres (v achieved by coset-unions)
                # here proxied by f(0) since 0 is the crystal value for balanced coset-unions
                share = (f0 * f0) / (R - diag) if R > diag else float('nan')
                print(f"  {p:>6} {h:>2} {j:>2} {diag:>8} {R:>10} {R - diag:>10}"
                      f" {f0:>18} {share:>22.4f}")

    print("\n" + "=" * 94)
    print("(II) CHARACTER SUM: the t with |G(t)| large are EXACTLY the coset-periodic directions")
    print("=" * 94)
    n = 16
    for p in (97, 641):
        w = root(p, n)
        for h in (2,):
            print(f"\n  p={p} h={h}:  G(t) = sum_(a in mu_n) e_p(t_1 a + ... + t_h a^h),"
                  f"  sqrt(n)={math.sqrt(n):.2f}")
            rows = []
            for t in itertools.product(range(p), repeat=h):
                if not any(t):
                    continue
                G = 0j
                for a in range(n):
                    x = pow(w, a, p)
                    phase = sum(t[i - 1] * pow(x, i, p) for i in range(1, h + 1)) % p
                    G += cmath.exp(2j * math.pi * phase / p)
                rows.append((abs(G), t))
            rows.sort(reverse=True)
            print(f"    {'|G(t)|':>8} {'coset-period M of f_t':>22}   t")
            for absG, t in rows[:6]:
                M = is_coset_dir(t, n, p, w, h)
                print(f"    {absG:>8.2f} {M:>22}   {t}")
            # how many directions are flat (|G|=n)?
            flat = sum(1 for absG, t in rows if absG > n - 1e-6)
            print(f"    #flat directions |G|=n: {flat}   (all should be coset-periodic, M>1)")

    print("\n" + "=" * 94)
    print("(III) DILATION AVERAGING: does averaging f(0) over the phi(n) windows equidistribute?")
    print("=" * 94)
    n = 16
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    print(f"  units mod {n}: {units}   (phi(n) = {len(units)})")
    print(f"  {'p':>6} {'h':>2} {'j':>2} {'avg f(0) over dilations':>24} {'flat pred C(n,j)/p^h':>22}"
          f" {'single-window f(0)':>19}")
    for p in (97, 193, 641):
        w = root(p, n)
        for h in (2,):
            for j in (8,):
                f0s = []
                for u in units:
                    wu = pow(w, u, p)
                    C = fibres(n, p, wu, h, j)  # window {u,2u,..} via generator w^u
                    f0s.append(C.get(tuple([0] * h), 0))
                avg = sum(f0s) / len(f0s)
                pred = comb(n, j) / p ** h
                base = fibres(n, p, w, h, j).get(tuple([0] * h), 0)
                print(f"  {p:>6} {h:>2} {j:>2} {avg:>24.3f} {pred:>22.3f} {base:>19}")
    print("\n  (dilation by u just relabels mu_n by a -> a^u, an automorphism, so f(0) is INVARIANT")
    print("   under it -- confirming the crystal is dilation-stable.  The real re-keying must move")
    print("   the SUBGROUP or the coset, not the window; see note section III for the correct lever.)")


if __name__ == "__main__":
    main()
