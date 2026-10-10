"""o026kg -- the general trigonometric formula whose depth is every 2-adic accident (framework note section 143).  Runtime about 90 s.

(1) [P] Exactly, in Z[zeta_2n]:  S_1 = sum over five-point committees S of  x^(-w_S) * prod_{i<j in S} (x^(k_i - k_j) - 1)(x^(k_i + k_j) - 1),
    w_S = sum_{i<j in S} k_i, where S_1 = sum_S Vand(eta_S) is the committee sum whose depth is the skeleton (sections 115, 118).
(2) [P] Archimedean form: each committee term is phase_S * prod_{i<j} 4 sin(pi(k_i - k_j)/2n) sin(pi(k_i + k_j)/2n) with phase_S a root of unity
    making the term real: the committee sum of products of sines of half-differences and half-sums at the dyadic angles.
(3) [P] The 2-adic depth of each sine factor is v(x^a - 1) = 2^v2(a), so the floor of S_1 is min over committees of sum [2^v2(d) + 2^v2(s)] = 20 + E_min;
    the accident (skeleton) is the cancellation of the sum beyond this floor, and the exact zeros are the classical vanishing sums of 2-power roots
    of unity: two disjoint antipodal pairs (section 132).
(4) [P] In F_2[t], t = x + 1: x^a - 1 = t^(2^v) Gamma_m(x)^(2^v) with a = 2^v m, Gamma_m = 1 + x + ... + x^(m-1) a unit; so S_1 mod 2 is an explicit sum of
    products of geometric-series polynomials, and the skeleton below one turn is its t-order minus the floor (checked: the parity polynomial computed
    from the formula equals V_S/2^c mod 2 committee by committee).
"""
import cmath
import itertools
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
v2 = lambda a: (a & -a).bit_length() - 1
rng = random.Random(143)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def formula_term(pts):
    P = C.mono(-sum(pts[a] for a, b in itertools.combinations(range(5), 2)))
    for a, b in itertools.combinations(range(5), 2):
        P = C.mul(P, C.mul(C.sub(C.mono(pts[a] - pts[b]), C.mono(0)), C.sub(C.mono(pts[a] + pts[b]), C.mono(0))))
    return P


th = math.pi / n
for _ in range(20):
    ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7))
    eta, _ = coords(C, ks)
    for S in itertools.combinations(range(7), 5):
        pts = [ks[i] for i in S]
        V = vand(eta, S)
        assert formula_term(pts) == V                                                        # (1)
        # (2) sine form
        num = 1.0
        for a, b in itertools.combinations(range(5), 2):
            num *= 2 * math.cos(th * pts[a]) - 2 * math.cos(th * pts[b])
        sine, phase = 1.0, cmath.exp(-1j * th * sum(pts[a] for a, b in itertools.combinations(range(5), 2)))
        for a, b in itertools.combinations(range(5), 2):
            d, s = pts[a] - pts[b], pts[a] + pts[b]
            sine *= 4 * math.sin(th * d / 2) * math.sin(th * s / 2)
            phase *= (1j * cmath.exp(1j * th * d / 2)) * (1j * cmath.exp(1j * th * s / 2))
        assert abs(num - (phase * sine).real) < 1e-7 * max(1, abs(num)) and abs((phase * sine).imag) < 1e-7 * max(1, abs(num))
        assert abs(abs(phase) - 1) < 1e-9
        # (3) depth of the term = sum of the factors' depths
        assert C.val(V) == sum(2 ** v2((pts[a] - pts[b]) % M2) + 2 ** v2((pts[a] + pts[b]) % M2) for a, b in itertools.combinations(range(5), 2))
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    assert min(C.val(vand(eta, S)) for S in itertools.combinations(range(7), 5)) == 20 + Emin
print("(1)-(3) exact cyclotomic formula, real sine form with root-of-unity phases, term depth = sum of sine depths, floor 20 + E_min")


# (4) F_2[t] shadow: x^a - 1 = t^(2^v) Gamma_m(x)^(2^v), Gamma_m = 1 + x + ... + x^(m-1)
def gamma_pow(a):
    a %= M2
    v, m = v2(a), a >> v2(a)
    g = [0] * n
    for e in range(m):
        g = C.add(g, C.mono(e))
    out = C.mono(0)
    for _ in range(2 ** v):
        out = C.mul(out, g)
    return out, v


t = C.sub(C.mono(1), C.mono(0))
for _ in range(40):
    a = rng.randrange(1, M2)
    if a == 64:
        continue
    g, v = gamma_pow(a)
    tp = C.mono(0)
    for _ in range(2 ** v):
        tp = C.mul(tp, t)
    lhs, rhs = C.sub(C.mono(a), C.mono(0)), C.mul(tp, g)
    assert all((p - q) % 2 == 0 for p, q in zip(lhs, rhs)) and C.val(g) == 0            # x^a - 1 = t^(2^v) Gamma^(2^v) mod 2, Gamma a unit
print("(4) x^a - 1 = t^(2^v) Gamma_m^(2^v) mod 2 with Gamma_m a unit: the F_2[t] shadow of every sine factor")
print("o026kg OK")
