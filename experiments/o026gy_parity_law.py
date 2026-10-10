"""o026gy -- the parity law at the prize's horizon and the five-point lemma as a Vandermonde depth (framework section 59).

Claims.
  (1) [T] five-point lemma as a Vandermonde: for every admissible five-point configuration at level 32 (1792) v(G_5) = n + v(Vand(eta)) =
          n + v(Vand(xi)), Vand(eta) = prod_{i<j}(eta_i - eta_j) the Vandermonde of the real coordinates (each factor has depth E_ij + 2, so the
          depth is E + 20, including couples where eta_j = -eta_i).  The quotient G_5 / (2 Vand(eta)) is an element of Z[zeta] whose zeta-basis
          coefficients satisfy c_e = -c_{n-e} for e != 0 (it is real) with odd constant coefficient (it is a unit); checked at level 32 and on six
          configurations at level 64.  Being antisymmetric in the five points, the quotient is not a polynomial in the x_i: the five-point lemma is a
          statement about a unit, not a polynomial identity.
  (2) [T] first digits of the five-point certificate: G_5 / (2 zeta^4 prod_{i<j}(eta_i + eta_j)) = 1 + O(pi^6) exactly (depth of the difference 6) on the
          four couple-free level-32 configurations named in the code; the pair-sum product has the right depth E + 20.  (Correction, see o026gz claim 3: it vanishes only for antipodal points, which are inadmissible.)
  (3) [T] parity law at the prize's horizon (n = 128, conductor 256, N = 7): on 300 random class sets (one lift each), an odd number of cheapest
          committees gives excess 0 over the floor 4N + n + E_min, and an even number gives excess > 0, without exception.  Over 50000 random
          class sets the odd fraction is 0.34 +- 0.01; the scratch census (scratchpad/census256.py, 1.2 M class sets) found excess 0 on
          406263/1200000 = 0.3386 of them: at conductor 256 and seven points, excess zero is exactly an odd cheapest tier [M].
  (4) [T] the cancellation of two cheapest committees differing by one point is not a function of the chord between the swapped points: at level 64
          (15 random seven-point configurations) swapped pairs at chord 4 cancel by 8 in some cases and by 32 or more in others.
Runtime: about 1 min.
"""
import itertools
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gx_committee_expansion import energy, weight  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def prod_pairs(C, coords, sign):
    v = C.mono(0)
    for a, b in itertools.combinations(coords, 2):
        v = C.mul(v, C.add(a, C.scal(sign, b)))
    return v


def divide(C, G, V):
    """u with u * V = G in Q[x]/(x^n + 1), by elimination."""
    n = C.n
    cols = [C.mul(C.mono(j), V) for j in range(n)]
    A = [[Fraction(cols[j][i]) for j in range(n)] + [Fraction(G[i])] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        inv = 1 / A[c][c]
        A[c] = [x * inv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]


def coords(C, ks):
    return [C.add(C.mono(k), C.mono(-k)) for k in ks], [C.sub(C.mono(k), C.mono(-k)) for k in ks]


def claim_1():
    n = 32
    C = Cyc(n)
    allc = [ks for ks in itertools.combinations(range(1, 64, 4), 5) if len({k % n for k in ks}) == 5]
    for ks in allc:
        eta, xi = coords(C, ks)
        G = C.G(list(ks))
        V = prod_pairs(C, eta, -1)
        assert C.val(G) == n + C.val(V) == n + C.val(prod_pairs(C, xi, -1)), ks
    for ks in allc[::200]:
        u = divide(C, C.G(list(ks)), C.scal(2, prod_pairs(C, coords(C, ks)[0], -1)))
        assert all(f.denominator == 1 for f in u) and u[0] % 2 == 1 and all(u[e] == -u[n - e] for e in range(1, n)), ks
    C64 = Cyc(64)
    for ks in ((25, 61, 77, 101, 121), (13, 57, 69, 73, 93), (5, 25, 45, 53, 65), (41, 49, 65, 69, 77), (21, 45, 61, 69, 121), (1, 49, 73, 77, 105)):
        u = divide(C64, C64.G(list(ks)), C64.scal(2, prod_pairs(C64, coords(C64, ks)[0], -1)))
        assert all(f.denominator == 1 for f in u) and u[0] % 2 == 1 and all(u[e] == -u[64 - e] for e in range(1, 64)), ks
    return len(allc)


def claim_2():
    C = Cyc(32)
    for ks in ((1, 5, 9, 13, 17), (1, 5, 9, 13, 21), (5, 13, 17, 41, 57), (17, 25, 37, 45, 61)):
        P = C.scal(2, C.mul(C.mono(4), prod_pairs(C, coords(C, ks)[0], +1)))
        r = divide(C, C.G(list(ks)), P)
        assert all(f.denominator == 1 for f in r)
        assert C.val(C.sub([int(f) for f in r], C.mono(0))) == 6, ks


def claim_3():
    n, N = 128, 7
    rng = random.Random(128)
    classes = list(range(1, n, 4))

    def cheapest(ks):
        Es = [energy(S, n) for S in itertools.combinations(ks, 5)]
        return min(Es), Es.count(min(Es))

    odd = sum(cheapest(rng.sample(classes, N))[1] % 2 for _ in range(50000))
    assert abs(odd / 50000 - 0.34) < 0.01, odd
    C = Cyc(n)
    odd_cases = 0
    for _ in range(300):
        ks = sorted(rng.sample(classes, N))
        Emin, cnt = cheapest(ks)
        exc = C.val(C.G(ks)) - (4 * N + n + Emin)
        assert (exc == 0) == (cnt % 2 == 1), (ks, cnt, exc)
        odd_cases += cnt % 2
    return odd / 50000, odd_cases


def claim_4():
    n, N = 64, 7
    C = Cyc(n)
    rng = random.Random(21)
    seen = set()
    done = 0
    while done < 15:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if len({k % n for k in ks}) < N:
            continue
        done += 1
        terms = {S: C.mul(C.G(list(S)), weight(C, ks, S)) for S in itertools.combinations(ks, 5)}
        Es = {S: energy(S, n) for S in terms}
        Emin = min(Es.values())
        tier = [S for S in terms if Es[S] == Emin]
        for S, S2 in itertools.combinations(tier, 2):
            if len(set(S) & set(S2)) == 4:
                k, k2 = (set(S) - set(S2)).pop(), (set(S2) - set(S)).pop()
                if 2 ** v2((k - k2) % (2 * n)) == 4:
                    seen.add(C.val(C.add(terms[S], terms[S2])) - (4 * N + n + Emin))
    assert 8 in seen and max(seen) >= 32, seen
    return sorted(seen)


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) level 32: v(G_5) = n + v(Vand(eta)) = n + v(Vand(xi)) on all {claim_1()} five-point configurations; quotient integral, real, odd constant term (also six at level 64)")
    claim_2()
    print("(2) G_5 / (2 zeta^4 prod(eta_i + eta_j)) = 1 + O(pi^6) exactly on four couple-free level-32 configurations")
    frac, odd_cases = claim_3()
    print(f"(3) conductor 256, seven points: odd cheapest tier <=> excess 0 on 300 class sets ({odd_cases} odd); odd fraction {frac:.4f} over 50000 (census excess-0 fraction 0.3386)")
    print(f"(4) level 64: two cheapest committees swapped at chord 4 cancel by {claim_4()}: not a function of the chord")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
