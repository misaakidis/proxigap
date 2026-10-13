"""o026sc -- the general pencil in the fold's variables: at rung one, for a word f = sum_j a_j x^j and a (k+1)-set S, the piercing
determinant is det[V_k(S) | f|_S] = V(S) sum_j a_j h_(j-k)(S) with h the complete homogeneous symmetric functions (Schur functions of
one-row partitions), so the bad gamma of a pencil (f1, f2) on S is minus the ratio of the two words' h-transforms on S, and the attack's
two-monomial pencil is the ratio h_(rm-k)(S)/h_((r-1)m-k)(S); along a ray the h-transform is the Euler product prod_i 1/(1 - z t^(k_i)),
Pascal across all mods, and its zeros flow under the fold t -> t^2 when the coefficients are integers.  The fold induction for pencils: a set
pierced at level 2n for gamma with enough antipodal pairs folds, for every folding parameter alpha, to a set pierced at level n by the
folded pencil at the same gamma; the fold-invisible pierced sets are the pair-free ones.  Toy census over F_97 on mu_16: the attack pencil
(x^8, x^4) at k = 1 and |S| = 8 has exactly the six unions of two fibres as pierced sets, fully paired, with five distinct bad gammas (one
Lam-Leung collision); random pencils have none (framework section 242).

Claims.
  (1) [P] det[V_k(S) | f|_S] = V(S) sum_j a_j h_(j-k)(S) (the column x^j against the Vandermonde of degrees < k is the Schur function of the
          partition (j - k), which is h_(j-k); columns with j < k vanish).  [T] over F_97 for random words of degree <= 10, k = 4, all
          (k+1)-subsets of mu_16.
  (2) [P] fold covariance: if f1 + gamma f2 = P on S with deg P < k and {x, -x} subset of S, then for every alpha, f1^alpha + gamma f2^alpha =
          P_e + alpha P_o at x^2, deg < k/2, where f^alpha = f_e + alpha f_o: pierced sets fold to pierced sets at the same gamma on their
          full pairs.  [T] on the attack pencil's pierced sets.
  (3) [T] the toy census: attack pencil (x^8, x^4), k = 1, |S| = 8 on mu_16 in F_97: 6 pierced sets, all unions of two fibres of x -> x^4,
          each with 4 antipodal pairs, 5 distinct bad gammas; three random pencils (seed 3): 0 pierced sets; the pencil (x^8 + x, x^4) at
          |S| = 4: 0.
  (4) [D] the orbit formula extends to cyclotomic pencils (integer coefficients): the certificate along a ray is V times the h-transform, a
          polynomial whose zeros flow under t -> t^2; over F_p the words' coefficients carry no valuation and only exact zeros at torsion
          points exist, which is NS1001's statement that non-cyclotomic pencils have no ring side.  Not a route to the uniform statement.
Runtime: about 1 min.
"""
import itertools
import random
import time
from collections import Counter

P = 97
TWON = 16


def det_mod(M, p):
    M = [row[:] for row in M]
    n = len(M)
    d = 1
    for c in range(n):
        pr = next((i for i in range(c, n) if M[i][c] % p), None)
        if pr is None:
            return 0
        if pr != c:
            M[c], M[pr] = M[pr], M[c]
            d = -d
        d = d * M[c][c] % p
        inv = pow(M[c][c], -1, p)
        for i in range(c + 1, n):
            f = M[i][c] * inv % p
            if f:
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return d % p


def hcomplete(S, m, p):
    if m < 0:
        return 0
    # h_m via generating function product 1/(1 - z x)
    h = [1] + [0] * m
    for x in S:
        for i in range(1, m + 1):
            h[i] = (h[i] + x * h[i - 1]) % p
    return h[m]


def solve_pierced(S, f1, f2, k, p):
    rows = [[pow(x, j, p) for j in range(k)] + [(-f2[x]) % p, f1[x] % p] for x in S]
    m, ncol = len(rows), k + 1
    r, piv = 0, []
    for c in range(ncol):
        pr = next((i for i in range(r, m) if rows[i][c]), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], -1, p)
        rows[r] = [v * inv % p for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    if any(all(v == 0 for v in row[:-1]) and row[-1] for row in rows):
        return None
    if ncol - 1 in piv:
        return rows[piv.index(ncol - 1)][-1]
    return "free"


def domain(p, twon):
    g = next(x for x in range(2, p) if pow(x, twon, p) == 1 and pow(x, twon // 2, p) != 1)
    return [pow(g, a, p) for a in range(twon)]


def claim_1():
    L = domain(P, TWON)
    rng = random.Random(1)
    k = 4
    for _ in range(3):
        a = [rng.randrange(P) for _ in range(11)]
        f = {x: sum(a[j] * pow(x, j, P) for j in range(11)) % P for x in L}
        for S in itertools.combinations(L, k + 1):
            lhs = det_mod([[pow(x, j, P) for j in range(k)] + [f[x]] for x in S], P)
            V = det_mod([[pow(x, j, P) for j in range(k + 1)] for x in S], P)
            rhs = V * sum(a[j] * hcomplete(S, j - k, P) for j in range(11)) % P
            assert lhs == rhs, (S, lhs, rhs)
    return True


def claims_2_3():
    L = domain(P, TWON)
    f1 = {x: pow(x, 8, P) for x in range(P)}
    f2 = {x: pow(x, 4, P) for x in range(P)}
    pierced, gam = [], Counter()
    for S in itertools.combinations(L, 8):
        r = solve_pierced(S, f1, f2, 1, P)
        if r is None or r == "free":
            continue
        pierced.append((S, r))
        gam[r] += 1
    assert len(pierced) == 6 and len(gam) == 5
    assert all(len({pow(x, 4, P) for x in S}) == 2 and sum(1 for x in S if (P - x) in S) == 8 for S, _ in pierced)
    # (2) fold covariance on these sets: the folded pencil (y^4, y^2) on mu_8 pierces S^2 at the same gamma for any alpha (even words: alpha drops)
    L8 = [x * x % P for x in L]
    for S, g in pierced:
        S2 = sorted({x * x % P for x in S})
        f1f = {y: pow(y, 4, P) for y in range(P)}
        f2f = {y: pow(y, 2, P) for y in range(P)}
        r = solve_pierced(S2, f1f, f2f, 1, P)
        assert r == g or r == "free", (S2, r, g)
    rng = random.Random(3)
    for _ in range(3):
        f1r = {x: rng.randrange(P) for x in range(P)}
        f2r = {x: rng.randrange(P) for x in range(P)}
        assert all(solve_pierced(S, f1r, f2r, 1, P) is None for S in itertools.combinations(L, 8))
    f1c = {x: (pow(x, 8, P) + x) % P for x in range(P)}
    assert all(solve_pierced(S, f1c, f2, 1, P) is None for S in itertools.combinations(L, 4))
    return len(pierced), len(gam)


if __name__ == "__main__":
    t0 = time.time()
    claim_1()
    n, g = claims_2_3()
    print(f"(1) det[V | f] = V * h-transform on all 5-subsets of mu_16 for three random words; (2)(3) attack pencil: {n} pierced sets, all fibre unions and fully paired, {g} distinct bad gammas; random pencils: none")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
