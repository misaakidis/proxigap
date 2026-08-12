#!/usr/bin/env python3
r"""THEOREM B -- the Galois/norm descent that PROVES S-B in a wide range.

THE ARGUMENT (n = 2^b, L = mu_n subset F_p^x, p = 1 mod n, zeta a primitive
n-th root of unity in C).

Let S subset Z/n, |S| = j, F(x) = sum_{alpha in S} x^alpha in Z[x].
Hypothesis (S-B's hypothesis):  F(w^i) = 0 in F_p for i = 1..h.

STEP 1 (splitting).  p splits completely in Q(zeta_n).  Fix the prime P_0 over p
with zeta -> w.  For i coprime to n, F(w^i) = 0 mod p  <=>  F(zeta) in
sigma_i^{-1}(P_0) =: P_(i), and the P_(i) are DISTINCT primes of norm p.
Hence, writing I := {i odd, 1 <= i <= h} (|I| = ceil(h/2)),

        prod_{i in I} P_(i)  divides  (F(zeta)),

so EITHER F(zeta) = 0 in char 0, OR  p^{ceil(h/2)} <= |Norm(F(zeta))|.

STEP 2 (the norm is SMALL -- this is the new ingredient).  Phi_n(x) = x^{n/2}+1,
so reducing F mod Phi_n gives F(zeta) = sum_{beta < n/2} eps_beta zeta^beta with
        eps_beta = 1_S(beta) - 1_S(beta + n/2)  in  {-1,0,1}.
The n/2 primitive n-th roots satisfy sum_{u odd} zeta^{u d} = (n/2)*[d = 0] for
|d| < n/2, so Parseval on that set reads

        sum_{u odd} |F(zeta^u)|^2  =  (n/2) * ||eps||_2^2 .

AM-GM then gives the KEY BOUND
        |Norm(F(zeta))| = prod_{u odd} |F(zeta^u)|  <=  ||eps||_2^{n/2 / 2}
                                                     =  ||eps||_2^{n/2}...
    careful: prod |.|^2 <= (mean)^{n/2} = (||eps||^2)^{n/2}, so
        |Norm| <= ||eps||_2^{n/2}  ... as a product of n/2 terms of |.|, i.e.
        |Norm| <= ( ||eps||_2^2 )^{n/4}.
And ||eps||_2^2 = #{beta : exactly one of beta, beta+n/2 lies in S} <= min(j, n-j, n/2).

STEP 3 (conclusion).  Therefore

    THEOREM B.  If   p^{ceil(h/2)}  >  ( min(j, n-j, n/2) )^{n/4},
    equivalently   h * log2(p)  >  (n/2) * log2( min(j, n-j, n/2) ),
    then F(zeta) = 0 in characteristic zero, and Theorem A (the char-0 rigidity
    theorem, notes/STEP_char0_rigidity_proved_20260812.md) applies verbatim:
    S is a union of cosets of the subgroup of order M = 2^{nu+1}, 2^nu <= h < 2^{nu+1},
    and the exact solution count is C(n/M, j/M) (zero unless M | j).

    The descent through even i survives the same hypothesis: at level l the
    condition reads (h/2^l) log2 p > (n/2^{l+1}) log2(min/2^l), which is the
    level-0 condition divided by 2^l and with a SMALLER right-hand side.

THIS SCRIPT VERIFIES, EXACTLY, AT n = 16:
  (V1) Norm(F(zeta)) computed as the determinant of the negacyclic circulant of
       eps over Z -- exact integer arithmetic -- agrees with prod_u |F(zeta^u)|.
  (V2) The AM-GM bound |Norm| <= (||eps||^2)^{n/4} holds for all 3^8 vectors eps,
       and how much it loses against the true maximum.
  (V3) THEOREM B ITSELF: over every (p, j, h) cell of the S-B data, whenever the
       hypothesis holds, the mod-p count N equals the char-0 count N_0.
  (V4) The sharp threshold max_{eps != 0} |Norm(eps)| -- the true "no accidental
       solutions at h = 1" barrier -- against the AM-GM surrogate.
"""
import itertools
from fractions import Fraction
from math import comb, log2
import cmath


# ------------------------------------------------------------------ utilities
def primitive_root(q):
    m, fac = q - 1, []
    d = 2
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


def root_of_order(p, n):
    return pow(primitive_root(p), (p - 1) // n, p)


def int_det(M):
    """Exact determinant of an integer matrix, Bareiss-free (Fraction Gauss)."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = Fraction(1) / A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv
                for cc in range(c, n):
                    A[r][cc] -= f * A[c][cc]
    assert det.denominator == 1
    return int(det)


def norm_negacyclic(eps):
    """|N_{Q(zeta_n)/Q}( sum_beta eps_beta zeta^beta )| for n = 2*len(eps).

    The norm is det of multiplication-by-F on Z[x]/(x^{n/2}+1) (a Z-basis),
    which is the NEGACYCLIC circulant of eps.
    """
    half = len(eps)
    M = [[0] * half for _ in range(half)]
    for m in range(half):                       # column: multiply by x^m
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + m) % half, (b + m) // half
                M[r][m] += e * (-1) ** wrap
    return abs(int_det(M))


def norm_analytic(eps):
    """prod over the phi(n) primitive n-th roots of |F(zeta^u)| -- float check."""
    half = len(eps)
    n = 2 * half
    prod = 1.0
    for u in range(1, n, 2):
        z = cmath.exp(2j * cmath.pi * u / n)
        prod *= abs(sum(e * z ** b for b, e in enumerate(eps)))
    return prod


# ------------------------------------------------------------------ exact counts
def counts(n, p, w, j, h):
    """(N, N_0): mod-p solutions and char-0 solutions of size j with h conditions."""
    half = n // 2
    N = N0 = 0
    for A in itertools.combinations(range(n), j):
        ok = all(sum(pow(w, (i * a) % n, p) for a in A) % p == 0
                 for i in range(1, h + 1))
        if not ok:
            continue
        N += 1
        z0 = True
        for i in range(1, h + 1):
            c = [0] * half
            for a in A:
                e = (i * a) % n
                c[e % half] += 1 if e < half else -1
            if any(c):
                z0 = False
                break
        if z0:
            N0 += 1
    return N, N0


# ------------------------------------------------------------------ main
def main():
    n, half = 16, 8

    print("=" * 78)
    print("(V1)+(V2)  THE NORM, EXACTLY, AND THE AM-GM BOUND")
    print("=" * 78)
    worst_ratio, worst_eps = 0.0, None
    maxnorm, argmax = 0, None
    bad = 0
    hist = {}
    for eps in itertools.product((-1, 0, 1), repeat=half):
        if not any(eps):
            continue
        Nm = norm_negacyclic(eps)
        w2 = sum(e * e for e in eps)
        bound = w2 ** (n // 4)                      # (||eps||^2)^{n/4}
        if Nm > bound:
            bad += 1
        if Nm > maxnorm:
            maxnorm, argmax = Nm, eps
        if bound:
            r = Nm / bound
            if r > worst_ratio:
                worst_ratio, worst_eps = r, eps
        hist[w2] = max(hist.get(w2, 0), Nm)
    print(f"  vectors eps != 0 checked           : {3 ** half - 1}")
    print(f"  AM-GM bound violations             : {bad}   (must be 0)")
    print(f"  max |Norm| over eps != 0           : {maxnorm}   at eps = {argmax}")
    print(f"  AM-GM surrogate (n/2)^(n/4) = 8^4  : {(n // 2) ** (n // 4)}")
    print(f"  tightest case  |Norm|/bound        : {worst_ratio:.4f}  at {worst_eps}")
    print(f"\n  max |Norm| by weight ||eps||^2 vs bound (w2)^(n/4):")
    for w2 in sorted(hist):
        print(f"     ||eps||^2 = {w2:>2}   max|Norm| = {hist[w2]:>6}"
              f"   bound = {w2 ** (n // 4):>6}"
              f"   ratio = {hist[w2] / w2 ** (n // 4):.4f}")
    # spot-check the analytic product on a few vectors
    print("\n  det-vs-analytic spot check (must match):")
    for eps in [(1, 1, 0, 0, 1, 0, 0, 0), (1, -1, 1, 0, 0, 0, 0, 1),
                (1, 1, 1, 1, 1, 1, 1, 1)]:
        print(f"     eps={eps}  det={norm_negacyclic(eps):>6}"
              f"  analytic={norm_analytic(eps):>10.3f}")

    print("\n" + "=" * 78)
    print("(V3)  THEOREM B, TESTED ON EVERY CELL")
    print("=" * 78)
    print("  hypothesis:  p^ceil(h/2) > (min(j, n-j, n/2))^(n/4)")
    print(f"  {'p':>5} {'j':>3} {'h':>2} {'min':>4} {'bound':>8} {'p^ceil(h/2)':>14}"
          f" {'hyp':>4} {'N':>6} {'N_0':>5} {'N_acc':>6} {'verdict':>10}")
    fails = 0
    for p in (17, 97, 193, 641, 1153, 3169):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        for j in (6, 8, 10):
            for h in (1, 2, 3, 4, 6, 8):
                mn = min(j, n - j, n // 2)
                bound = mn ** (n // 4)
                lhs = p ** ((h + 1) // 2)
                hyp = lhs > bound
                N, N0 = counts(n, p, w, j, h)
                if hyp and N != N0:
                    verdict, fails = "**FAIL**", fails + 1
                elif hyp:
                    verdict = "confirms"
                else:
                    verdict = "silent" if N == N0 else "silent(acc)"
                print(f"  {p:>5} {j:>3} {h:>2} {mn:>4} {bound:>8} {lhs:>14}"
                      f" {str(hyp):>5} {N:>6} {N0:>5} {N - N0:>6} {verdict:>12}")
    print(f"\n  THEOREM B FAILURES: {fails}   (must be 0)")

    print("\n" + "=" * 78)
    print("(V4)  SHARP vs SURROGATE THRESHOLD AT h = 1")
    print("=" * 78)
    print(f"  Theorem B needs p > (n/2)^(n/4) = {(n // 2) ** (n // 4)}")
    print(f"  the SHARP barrier is p > max|Norm| = {maxnorm}")
    print(f"  loss factor in p: {(n // 2) ** (n // 4) / maxnorm:.2f}x"
          f"   (in log2 p: {log2((n // 2) ** (n // 4)) - log2(maxnorm):.2f} bits)")
    print("  observed empirical transition (data_step_SB_second_moment): between")
    print("  p = 193 (32 accidentals) and p = 641 (0) -- w-dependent, so below the")
    print("  worst case over w, as it must be.")

    print("\n" + "=" * 78)
    print("(V5)  WHAT THEOREM B GIVES AT THE PRIZE")
    print("=" * 78)
    print("  h = n(1 - delta - rho),  j = n(1 - delta),  min(j,n-j) = n*min(delta,1-delta)")
    print("  condition:  1 - delta - rho  >  log2( n*min(delta,1-delta) ) / (2 log2 p)")
    nn, b = 2 ** 20, 255
    print(f"\n  n = 2^20, log2|F| = {b}")
    print(f"  {'rho':>6} {'Johnson':>9} {'ThmB floor':>11} {'r_E':>9} {'gap to r_E':>11}"
          f" {'window/1e-3':>12}")
    # r_E from the q-ary entropy inverse
    def Hq(x, q):
        if x <= 0:
            return 0.0
        import math
        return (x * math.log(q - 1, q) - x * math.log(x, q)
                - (1 - x) * math.log(1 - x, q)) if x < 1 else 1.0

    def rE(rho, q):
        lo, hi = 0.0, 1 - 1.0 / q
        for _ in range(200):
            mid = (lo + hi) / 2
            if Hq(mid, q) < 1 - rho:
                lo = mid
            else:
                hi = mid
        return lo

    q = 2 ** b
    for rho in (0.5, 0.25, 0.125, 0.0625):
        d = 1 - rho - 0.04
        for _ in range(200):
            d = 1 - rho - log2(nn * min(d, 1 - d)) / (2 * b)
        joh = 1 - rho ** 0.5
        re = rE(rho, q)
        print(f"  {rho:>6.4f} {joh:>9.5f} {d:>11.5f} {re:>9.5f} {re - d:>11.5f}"
              f" {(re - d) * 1000:>12.2f}")
    print("\n  (Johnson was the previous unconditional floor; ThmB floor is the new one,")
    print("   IN THE MODEL CASE deg f1 = |A|.  r_E is the proved ceiling.)")


if __name__ == "__main__":
    main()
