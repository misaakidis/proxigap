#!/usr/bin/env python3
"""
ROUND 61 -- "we have Gaussian energies": the exact statement, its exact ceiling, and the band as a
branching random walk.

THE CLAIM, MADE PRECISE.  For C = RS[F,L,k] and ANY received word f, put E(c) := d_H(f,c).  Because
C is MDS, evaluation at any k distinct points is a BIJECTION C -> F^k.  Hence, for c uniform on C,
the indicators X_x := 1[c(x) != f(x)] are **k-WISE INDEPENDENT** Bernoulli(1 - 1/q), and

    E(c) = sum_x X_x

is a sum of k-wise independent Bernoullis.  Therefore the empirical energy distribution over the
code matches Binomial(n, 1-1/q) EXACTLY in its first k moments, for every f.  In particular the
j-th binomial moment is exactly

    E_c[ C(A(c), j) ] = C(n,j) q^{-j}      for every j <= k,      A(c) := n - E(c)

with NO error term.  ** "Gaussian energies" = MDS = k-wise independence.  The user is right, and
this is the precise form. **

§1 verifies the exact moment identity on real RS codes.
§2 computes the EXACT CEILING of that structure: the best bound obtainable from the whole binomial
   moment family is, by pure double counting (each k-subset carries exactly one codeword),

       |Lambda(C, delta, f)| <= C(n, k) / C((1-delta)n, k),

   and the j-th moment version for j < k is strictly worse (it pays q^{k-j}).  Evaluated at the
   prize's parameters this is exponentially weak -- so k-wise independence alone, i.e. Gaussianity
   alone, cannot reach Johnson, let alone pass it.  Whatever closes the prize is NOT in the
   Gaussian structure; it is in what makes RS more than a k-wise independent family.

§3 THE BAND IS THE CONFIGURATION SPACE.  Writing e = f - c, the constraint is e-hat|_{[k,n)} = sigma
   (the syndrome -- the QUENCHED DISORDER, n-k coordinates) while e-hat|_{[0,k)} is FREE (k
   coordinates).  So the energy landscape is the weight function on an affine subspace, indexed by
   the in-band spectrum.  ** The band is the configuration space; its complement is the disorder. **

§4 THE BAND FOLDS, AND THE FOLD IS A BRANCHING RANDOM WALK.  c(x) = c_0(x^2) + x c_1(x^2) splits a
   degree-<k codeword on mu_n into two degree-<k/2 codewords on mu_{n/2}.  And c agrees with f at
   BOTH preimages of y = x^2 iff (c_0, c_1) agrees with the folded pair at y -- i.e. iff the
   INTERLEAVED code C^{=2} agrees there.  So the fold tower is a binary tree of depth log2(n), the
   code splits at every node, and the level agreements are the increments of a branching random
   walk.  ** FRI is that walk; MCA is the statement that its levels are consistent. **  This gives
   R60's GREM hierarchy an exact algebraic realisation.
"""
import itertools
import math
import random


def primitive_root(p):
    m, d, f = p - 1, 2, []
    while d * d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g
    raise RuntimeError


def domain(p, n):
    z = pow(primitive_root(p), (p - 1) // n, p)
    return [pow(z, i, p) for i in range(n)]


def codewords(p, L, k):
    """All q^k codewords of RS[F_p, L, k] (feasible only for tiny parameters)."""
    n = len(L)
    for coeffs in itertools.product(range(p), repeat=k):
        yield tuple(sum(coeffs[j] * pow(x, j, p) for j in range(k)) % p for x in L)


# ---------------------------------------------------------------------------------------------
# §1  the exact moment identity
# ---------------------------------------------------------------------------------------------

def section1():
    print("=" * 100)
    print("§1  the energies are k-wise independent Bernoulli: E[C(A,j)] = C(n,j) q^-j EXACTLY")
    print("=" * 100)
    print(f"  {'p':>4} {'n':>4} {'k':>3} {'j':>3} | {'measured E[C(A,j)]':>22} "
          f"{'C(n,j)/q^j':>18} | exact?")
    ok = tot = 0
    for (p, n, k) in [(5, 4, 2), (7, 6, 2), (7, 6, 3), (11, 5, 2), (13, 12, 2), (5, 4, 3)]:
        L = domain(p, n)
        rng = random.Random(0)
        f = tuple(rng.randrange(p) for _ in range(n))          # arbitrary received word
        cws = list(codewords(p, L, k))
        assert len(cws) == p ** k
        for j in range(1, k + 2):                              # one past k, to see it break
            tot_moment = 0
            for c in cws:
                A = sum(1 for i in range(n) if c[i] == f[i])
                tot_moment += math.comb(A, j)
            meas = tot_moment / len(cws)
            pred = math.comb(n, j) / p ** j
            good = abs(meas - pred) < 1e-9
            tot += 1
            ok += (good == (j <= k))
            print(f"  {p:>4} {n:>4} {k:>3} {j:>3} | {meas:>22.12f} {pred:>18.12f} | "
                  f"{'EXACT' if good else 'differs'}{'   <- j > k' if j > k else ''}")
    print(f"\n  identity holds for j <= k and (generically) fails for j = k+1: {ok}/{tot} cells")


# ---------------------------------------------------------------------------------------------
# §2  the exact ceiling of the Gaussian structure
# ---------------------------------------------------------------------------------------------

def log2binom(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


def section2():
    print()
    print("=" * 100)
    print("§2  the ceiling: |Lambda| <= C(n,k)/C((1-delta)n, k), by double counting alone")
    print("=" * 100)
    print("  Sum_{c in Lambda} C(A(c),k) <= #{(c,K): |K|=k, c agrees with f on K} = C(n,k),")
    print("  because for EACH k-subset K exactly ONE codeword agrees with f on K (MDS).")
    print("  Every c in Lambda has A(c) >= (1-delta)n, so |Lambda| C((1-delta)n, k) <= C(n,k).")
    print()
    n = 1 << 20
    print(f"  {'rho':>6} {'delta':>9} | {'log2 bound':>12} | {'Johnson':>10} {'unique dec':>11}")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        k = int(rho * n)
        joh = 1 - math.sqrt(rho)
        for delta in (0.0001, 0.01, (1 - rho) / 2, joh):
            t = int((1 - delta) * n)
            b = log2binom(n, k) - log2binom(t, k)
            print(f"  1/{den:<4} {delta:>9.6f} | {b:>12.1f} | {joh:>10.6f} {(1-rho)/2:>11.6f}")
        # where does the bound meet the budget 2^127?
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            t = (1 - mid) * n
            if log2binom(n, k) - log2binom(t, k) <= 127:
                lo = mid
            else:
                hi = mid
        print(f"  {'':>6} {'':>9} | bound <= 2^127 only for delta <= {lo:.3e}  "
              f"(vs unique decoding {(1-rho)/2:.4f})")
    print()
    print("  => k-wise independence alone is worth a radius of order 1/n.  GAUSSIANITY IS NOT THE")
    print("     MISSING INPUT: it is exactly the MDS/interpolation content, and it is already spent.")


# ---------------------------------------------------------------------------------------------
# §4  the fold identity: agreement at both preimages == interleaved agreement
# ---------------------------------------------------------------------------------------------

def section4():
    print()
    print("=" * 100)
    print("§4  the fold is a branching random walk: both-preimage agreement == C^{=2} agreement")
    print("=" * 100)
    print("  c(x) = c_0(x^2) + x c_1(x^2);  for y = x^2 with preimages +-x,")
    print("      c(x) = f(x) AND c(-x) = f(-x)")
    print("  <=>  c_0(y) = (f(x)+f(-x))/2   AND   c_1(y) = (f(x)-f(-x))/(2x),")
    print("  i.e. the PAIR (c_0,c_1) agrees with the folded pair at y -- interleaved agreement.")
    print()
    print(f"  {'p':>5} {'n':>4} {'k':>3} | {'codewords':>10} {'both-preimage == interleaved':>30}")
    for (p, n, k) in [(17, 16, 4), (17, 16, 8), (41, 8, 4), (97, 32, 4)]:
        L = domain(p, n)
        h = n // 2
        Lh = domain(p, h)
        rng = random.Random(1)
        f = [rng.randrange(p) for _ in range(n)]
        inv2 = pow(2, p - 2, p)
        # index of -x in L: L[i] = z^i, -1 = z^{n/2}, so -L[i] = L[(i+h) % n]
        agree = True
        checked = 0
        for _ in range(300):
            co = [rng.randrange(p) for _ in range(k)]
            c = [sum(co[j] * pow(x, j, p) for j in range(k)) % p for x in L]
            c0co, c1co = co[0::2], co[1::2]
            for i in range(h):
                x = L[i]
                y = pow(x, 2, p)
                both = (c[i] == f[i]) and (c[(i + h) % n] == f[(i + h) % n])
                t0 = (f[i] + f[(i + h) % n]) * inv2 % p
                t1 = (f[i] - f[(i + h) % n]) * inv2 % p * pow(x, p - 2, p) % p
                v0 = sum(c0co[j] * pow(y, j, p) for j in range(len(c0co))) % p
                v1 = sum(c1co[j] * pow(y, j, p) for j in range(len(c1co))) % p
                inter = (v0 == t0) and (v1 == t1)
                checked += 1
                if both != inter:
                    agree = False
        print(f"  {p:>5} {n:>4} {k:>3} | {'sampled 300':>10} "
              f"{('ALL ' + str(checked) + ' MATCH') if agree else 'MISMATCH':>30}")


if __name__ == "__main__":
    section1()
    section2()
    section4()
