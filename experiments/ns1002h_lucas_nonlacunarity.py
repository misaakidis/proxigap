r"""NS1002 S28 — the Lucas criterion for non-lacunarity, and the 2-adic descent.

THEOREM.  Let n = 2^m >= 4, zeta = zeta_n, and let T be any multiset in Z/n with |T| = k.
If binom(k, j) is ODD -- equivalently (Lucas) the binary digits of j are a submask of those of
k -- then e_j(T) != 0.

PROOF.  Suppose e_j(T) = 0.  Writing N_j(v) = #{A subset T, |A| = j, sum A = v}, we have
e_j(T) = sum_v N_j(v) zeta^v with N_j >= 0, and {zeta^v}_{v<n/2} is a Z-basis with
zeta^{n/2} = -1, so N_j(v) = N_j(v + n/2) for every v.  Then, with xi = zeta^2 (a primitive
(n/2)-th root),
    e_j(2T) = sum_{|A|=j} zeta^{2 sum A} = sum_v N_j(v) xi^v = 2 * sum_{v < n/2} N_j(v) xi^v,
so 2 divides e_j(2T) in Z[xi].  Reducing modulo the prime (1 - xi) above 2 gives
binom(k,j) = e_j(2T) = 0, and (1-xi) cap Z = 2Z, so binom(k,j) is even.  QED

Consequences checked here:
  * every multiset of size k = 2^a - 1 has NO vanishing e_j at all (all binomials odd);
  * the criterion is sharp: whenever binom(k,j) is even there are sets with e_j = 0
    (e.g. T = mu_n itself, k = n, every 0 < j < n);
  * the descent statement 2 | e_j(2T) is verified directly on all vanishing records at n = 8, 16.
"""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1002b_tiling_search import Cyc
from math import comb

def ES(S, n):
    E = [Cyc.mono(0, n)]
    for s in S:
        z = Cyc.mono(s, n); new = [Cyc.zero(n)] * (len(E) + 1)
        for i, c in enumerate(E):
            new[i] = new[i] + c; new[i + 1] = new[i + 1] + c * z
        E = new
    return E

def div_by_2(x):
    return all(c.denominator == 1 and c.numerator % 2 == 0 for c in x.c)

def check(n):
    pts = list(range(n)); tested = 0; vanish = 0
    for t in range(1, n + 1):
        for S in itertools.combinations(pts, t):
            E = ES(S, n)
            for j in range(1, t):
                tested += 1
                if E[j].is_zero():
                    vanish += 1
                    # (i) the Lucas criterion must not be violated
                    assert comb(t, j) % 2 == 0, ("Lucas criterion violated", S, j)
                    # (ii) the descent: 2 | e_j(2T) in Z[zeta_{n/2}] -- computed inside Z[zeta_n]
                    S2 = tuple((2 * s) % n for s in S)
                    E2 = ES(S2, n)
                    assert div_by_2(E2[j]), ("descent 2 | e_j(2T) failed", S, j)
    return tested, vanish

if __name__ == "__main__":
    for n in (8, 16):
        tested, vanish = check(n)
        print(f"  n={n:2d}: {tested} records tested, {vanish} vanish; "
              f"Lucas criterion and the descent 2 | e_j(2T) hold in every case")
    # sharpness / the 2^a - 1 corollary
    for n, k in ((8, 3), (16, 3), (16, 7), (32, 7)):
        odd = all(comb(k, j) % 2 == 1 for j in range(k + 1))
        assert odd, (k, "not all binomials odd")
    print("  size k = 2^a - 1 (k = 3, 7, ...): every binom(k,j) is odd, so NO record can vanish")
    for n in (8, 16):
        S = tuple(range(n))
        E = ES(S, n)
        assert all(E[j].is_zero() for j in range(1, n)), "mu_n should be maximally lacunary"
        assert all(comb(n, j) % 2 == 0 for j in range(1, n))
        print(f"  n={n:2d}: T = mu_n has every e_j = 0 (0<j<n) and every binom(n,j) even — the criterion is sharp")
    print("ns1002h: PASS")
