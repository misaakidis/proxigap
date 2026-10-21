"""o026wl: the spectral tower, exact identities at small conductor (notes/SPECTRAL_TOWER_20261021.md).

Object.  For N = 2^n, p = 1 mod N, psi(a) = exp(2 pi i a / p), window length h and a direction
xi in F_p^h, let f_xi(x) = sum_{m <= h} xi_m x^m and

    Z(xi; Y) = prod_{x in mu_N} (1 + Y psi(f_xi(x))),      Z_j(xi) = [Y^j] Z(xi; Y) = sum_{|A| = j} psi(f_xi(A)).

Claims checked exactly (all [P], the asserts are the proof at N = 16):
  1. count law      bad_j(h) = #{A : |A| = j, p_1(A) = ... = p_h(A) = 0 mod p} = p^(-h) sum_xi Z_j(xi).
  2. shell law      xi supported on even frequencies  =>  Z_N(xi; Y) = Z_{N/2}(xi_down; Y)^2.
  3. butterfly      |Z_j(xi)| <= min_r r^(-j) (1 + 2 r (1 - kappa) + r^2)^(N/2),
                    kappa(xi) = 1 - N^(-1) sum_x |cos(2 pi g_odd(x) / p)|,  and kappa = 0 iff the odd part is 0.
  4. trace law      sum_{xi != 0} Z_j(xi) = p sum_{[xi]} E_j(xi),  E_j(xi) = #{A : f_xi(A) = 0} - C(N, j)/p,
     and the second moment over directions is the projective collision count of window vectors:
        sum_{xi != 0} E_j(xi)^2 = p^(h-2) [ (p-1)^2 bad^2 + (p-1) sum_classes n_class^2 ] - (p-1)^2 C^2 / p^2.
  5. blindness      a mu_4-closed set A has psi(f_xi(A)) depending only on the V_2-component of xi,
                    so the closed bad sets are exactly the bad sets of the folded window at level N/4.

Runtime: about 80 s (three cases, every direction, every subset).
"""
import itertools, math, cmath
import numpy as np


def setup(N, p):
    g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1)
    z = pow(g, (p - 1) // N, p)
    pts = [pow(z, i, p) for i in range(N)]
    assert len(set(pts)) == N
    return pts


def Zpoly(vals, p):
    poly = np.array([1.0 + 0j])
    for v in vals:
        poly = np.convolve(poly, np.array([1.0, cmath.exp(2j * math.pi * v / p)]))
    return poly


def case(N, p, h, j):
    pts = setup(N, p)
    pw = [[pow(x, m, p) for x in pts] for m in range(h + 1)]
    C = math.comb(N, j)

    # set side: bad sets, projective classes of nonzero window vectors, mu_4-closed bad sets
    bad = 0
    closed_bad = 0
    classes = {}
    for A in itertools.combinations(range(N), j):
        P = tuple(sum(pw[m][i] for i in A) % p for m in range(1, h + 1))
        if not any(P):
            bad += 1
            S = set(A)
            if all(((i + N // 4) % N) in S for i in A):
                closed_bad += 1
        else:
            k = next(i for i, v in enumerate(P) if v)
            inv = pow(P[k], p - 2, p)
            key = tuple(v * inv % p for v in P)
            classes[key] = classes.get(key, 0) + 1

    # direction side
    xis = list(itertools.product(range(p), repeat=h))
    Zj = {}
    for xi in xis:
        vals = [sum(xi[m - 1] * pw[m][i] for m in range(1, h + 1)) % p for i in range(N)]
        Zj[xi] = Zpoly(vals, p)[j]

    # 1. count law
    spec = sum(Zj.values()).real / p ** h
    assert abs(spec - bad) < 1e-6, (spec, bad)

    # 2. shell law
    pts2 = [x * x % p for x in pts][: N // 2]
    assert len(set(pts2)) == N // 2
    for xi in xis:
        if any(xi[m - 1] for m in range(1, h + 1, 2)):
            continue
        vals2 = [sum(xi[m - 1] * pow(y, m // 2, p) for m in range(2, h + 1, 2)) % p for y in pts2]
        Z2 = Zpoly(vals2, p)
        assert abs(np.convolve(Z2, Z2)[j] - Zj[xi]) < 1e-6

    # 3. butterfly bound with the odd content
    rs = np.linspace(0.05, 5, 2000)
    for xi in xis:
        godd = [sum(xi[m - 1] * pw[m][i] for m in range(1, h + 1, 2)) % p for i in range(N)]
        kappa = 1 - sum(abs(math.cos(2 * math.pi * v / p)) for v in godd) / N
        odd = any(xi[m - 1] for m in range(1, h + 1, 2))
        assert (kappa > 1e-12) == odd
        bound = min(r ** (-j) * (1 + 2 * r * (1 - kappa) + r * r) ** (N / 2) for r in rs)
        assert abs(Zj[xi]) <= bound * (1 + 1e-9)

    # 4. trace law and second moment over directions
    E = {}
    for xi in xis:
        if not any(xi):
            continue
        k = next(i for i, v in enumerate(xi) if v)
        inv = pow(xi[k], p - 2, p)
        key = tuple(v * inv % p for v in xi)
        if key in E:
            continue
        E[key] = sum(Zj[tuple(c * v % p for v in key)] for c in range(1, p)).real / p
    lhs = sum(Zj[xi] for xi in xis if any(xi)).real
    assert abs(lhs - p * sum(E.values())) < 1e-6
    m2 = (p - 1) * sum(e * e for e in E.values())
    coll = p ** (h - 2) * ((p - 1) ** 2 * bad ** 2 + (p - 1) * sum(n * n for n in classes.values())) \
        - (p - 1) ** 2 * C * C / p ** 2
    assert abs(m2 - coll) < 1e-6 * max(1.0, abs(coll)), (m2, coll)

    # 5. blindness: closed bad sets = bad sets of the level-N/4 window of length floor(h/4)
    h4 = h // 4
    pts4 = [pow(x, 4, p) for x in pts][: N // 4]
    lower = 0
    if j % 4 == 0:
        for B in itertools.combinations(range(N // 4), j // 4):
            if all(sum(pow(pts4[i], m, p) for i in B) % p == 0 for m in range(1, h4 + 1)):
                lower += 1
    assert closed_bad == lower, (closed_bad, lower)

    print(f"N={N} p={p} h={h} j={j}: bad={bad} random={C / p ** h:.2f} closed={closed_bad} "
          f"directions={len(E)} mean E^2={m2 / (p ** h - 1):.1f} C/p={C / p:.1f}  all five laws hold")


if __name__ == "__main__":
    case(16, 17, 2, 6)
    case(16, 17, 3, 8)
    case(16, 97, 2, 8)
    print("o026wl: spectral tower identities verified exactly at N = 16")
