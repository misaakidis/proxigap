"""o026kk -- the committee sum as one Pfaffian and as the area of a closed polygon, the floor as a tree recursion, the three Nyquist bins,
and the dilation towers read as Weierstrass preparation (framework section 148).

Claims.
  (1) [P] classical algebra / [T] the polygon form.  For N points y_c (sorted) with omega = prod (Y - y_c) and r = N - 5,
          S1 = sum_{|B|=5} Vand(y_B) = (-1)^r Vand(y_A) Vol_r(gamma),  gamma = the path with steps (-1)^c (1, y_c, .., y_c^(r-1)) / omega'(y_c),
          Vol_r = sum over c_1 < .. < c_r of det(step_c1, .., step_cr);  without the signs (-1)^c the path is closed in every moment of degree <= N - 2
          (Lagrange: sum_c y_c^j / omega'(y_c) = 0).  Exact over Q for N = 6..9.  For seven points S1 = Vand times the area of a heptagon with edge
          slopes y_c and edge lengths 1/omega'(y_c).
  (2) [P] de Bruijn 1955 / Ishikawa-Wakayama (odd, bordered) / [T].  For every N,  S1 = Pf [[A, p], [-p^T, 0]]  (6 x 6), A_ij = sum_{c<c'}
          (y_c^i y_c'^j - y_c^j y_c'^i) the Levy areas of the moment-curve path, p_i = sum_c y_c^i; and on the kernel side Vol_r = Pf of the r x r
          Levy-area matrix of gamma (bordered by the increments when r is odd).  Exact over Q for N = 5..11.
  (3) [P] sign blindness.  Flipping the sign of one committee changes S1 by 2 Vand(eta_B), of depth >= n + 20 + E_min > E_min + n, so lemma (S)
          (v(S1) <= E_min + n) cannot see signs.  Checked on the real eta's at level 64: 12 random seven-point configurations x 3 random sign
          patterns, the depth never moves and is <= E_min + n.
  (4) [P] / [T] the floor is a tropical q-binomial.  Splitting the classes at the root (1 vs 5 mod 8), cross pairs have energy 4 and each half
          is a level-n/2 configuration with doubled energies, so E_min(A, r) = min_j [2 E_min(A0, j) + 2 E_min(A1, r - j) + 4 j (r - j)].  Equal to
          the brute-force minimum on 40 random configurations at levels 64 and 128 for r = 5 (N = 7 and 9).
  (5) [P] / [T] the three Nyquist bins and the DFT of the floor.  (a) the pair-energy kernel w(d) = 2^(2 + v2(d)) on the necklace Z/M (M = n/4)
          has DFT w^(f) = 2M (v2(f) - 1) for f != 0 and 2M log2 M at f = 0, so the floor is a 2-adically weighted power spectrum,
          E(B) = |B|^2 log2 M + sum_(f != 0) (v2(f) - 1) |1_B^(f)|^2: odd bins weigh -1, the Nyquist bin f = M/2 is the heaviest (log2 M - 2), diagonal
          in the Haar / Kozyrev wavelet basis; checked M = 16, 32, 64.  (b) for odd k, k (1 + n/2) = k + n/2 mod n and 5^(n/8) = 1 + n/2 mod n: the
          necklace half-turn is the additive Nyquist shift of the classes (n = 16..4096).  (c) Kummer: (1+t)^n + 1 = t^n + 2 E(t) with
          E(t) = 1 + t^(n/2) mod 2, so every carry 2 = -t^n / E(t) echoes at the Nyquist digit n/2 (n = 8..4096).  (d) depths: the half-turn moves
          zeta by n/2, the lift flip (point -> -point, the Nyquist bin of Z/2n) by n.
  (6) [T] dilation towers (65 seven-point configurations at 64, dilated k -> 2k - 1 to 128 and 256).  With v_j = v(G) at the j-th dilate,
          lambda_j = 2 v_j - v_(j+1) = 4N + (2 sk_j - sk_(j+1)) + (2 u_j - u_(j+1)) (bookkeeping).  Observed: byte-aligned skeletons (55 cases) have
          u = 0 at all three levels, skeletons doubling and lambda = 4N = 28 at both steps; the other ten have skeleton 36 or 44 (44 only with an
          octagon {c, c + 16, c + 32, c + 48}), skeleton -> 2 skeleton + 4, and a unit part moving by u -> 4, 2u - 4 or 2u + 4, with u = 4 absorbing;
          lambda_1 in {20, 28}, = 20 exactly on the family u_j = 8 2^j - 4 (five cases); the departures lambda_0 != lambda_1 (four cases) are exactly
          the collapses u_0 > u_1 = 4 at the first dilation, with lambda_0 = 20 + 2 u_0.  [D] reading: the j-th dilate is the fixed configuration
          zeta_2n^(k-1) rotated by zeta_(2^(j+1) n), so G_j = g(pi_j) for one power series g over O_n, and Weierstrass preparation predicts
          v_j = 2^j mu + lambda once pi_j is below the roots of g's distinguished factor: the skeleton is the mu part, lambda counts the roots in
          the disc (4N generically), and a birth collapse of u is pi_0 sitting close to a root (root approximation at birth).
Runtime: about 1 min.
"""
import itertools
import random
import sys
from fractions import Fraction as F

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, coords, energy  # noqa: E402


def vandq(ys):
    p = F(1)
    for i, j in itertools.combinations(range(len(ys)), 2):
        p *= ys[j] - ys[i]
    return p


def detq(M):
    M = [r[:] for r in M]
    n, d = len(M), F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return d


def pf(M):
    n = len(M)
    if n == 0:
        return F(1)
    if n % 2:
        return F(0)
    s = F(0)
    for j in range(1, n):
        if M[0][j]:
            rest = [k for k in range(1, n) if k != j]
            s += (-1) ** (j - 1) * M[0][j] * pf([[M[a][b] for b in rest] for a in rest])
    return s


def area(steps, i, j):
    return sum(steps[c][i] * steps[d][j] - steps[c][j] * steps[d][i] for c, d in itertools.combinations(range(len(steps)), 2))


def omegas(ys):
    out = []
    for c in range(len(ys)):
        p = F(1)
        for l in range(len(ys)):
            if l != c:
                p *= ys[c] - ys[l]
        out.append(p)
    return out


def claims_1_2():
    rng = random.Random(148)
    for N in range(5, 12):
        for _ in range(2):
            ys = [F(v) for v in sorted(rng.sample(range(-40, 40), N))]
            S1 = sum(vandq([ys[i] for i in B]) for B in itertools.combinations(range(N), 5))
            r, om = N - 5, omegas(ys)
            assert all(sum(y ** j / o for y, o in zip(ys, om)) == 0 for j in range(N - 1))
            steps = [[(-1) ** c * ys[c] ** j / om[c] for j in range(r)] for c in range(N)]
            vol = sum(detq([steps[c] for c in C]) for C in itertools.combinations(range(N), r))
            assert S1 == (-1) ** r * vandq(ys) * vol, (N, "polygon")
            cols = [[y ** j for j in range(5)] for y in ys]
            p = [sum(c[i] for c in cols) for i in range(5)]
            M = [[area(cols, i, j) for j in range(5)] + [p[i]] for i in range(5)] + [[-x for x in p] + [F(0)]]
            assert S1 == pf(M), (N, "6x6 Pfaffian")
            K = [[area(steps, i, j) for j in range(r)] for i in range(r)]
            if r % 2:
                inc = [sum(s[i] for s in steps) for i in range(r)]
                K = [K[i] + [inc[i]] for i in range(r)] + [[-x for x in inc] + [F(0)]]
            assert vol == pf(K), (N, "kernel Pfaffian")
            if N == 7:
                e = [(F(1) / o, y / o) for y, o in zip(ys, om)]
                assert sum(x for x, _ in e) == 0 and sum(y for _, y in e) == 0
                shoelace = sum(e[c][0] * e[d][1] - e[c][1] * e[d][0] for c, d in itertools.combinations(range(N), 2))
                alt = sum((-1) ** (c + d) * (e[c][0] * e[d][1] - e[c][1] * e[d][0]) for c, d in itertools.combinations(range(N), 2))
                assert S1 == vandq(ys) * alt and shoelace != alt


def vand_cyc(C, co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[j], co[i]))
    return r


def claim_3():
    C, n = Cyc(64), 64
    rng = random.Random(3)
    for _ in range(12):
        ks = sorted(rng.sample(range(1, n, 4), 7))
        eta, _ = coords(C, ks)
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        terms = [vand_cyc(C, eta, S) for S in itertools.combinations(range(7), 5)]
        vals = []
        for pat in range(4):
            s = [0] * n
            for t in terms:
                s = C.add(s, t if pat == 0 or rng.random() < 0.5 else C.scal(-1, t))
            vals.append(C.val(s))
        assert len(set(vals)) == 1 and vals[0] <= Emin + n, (ks, vals, Emin)


def emin_rec(X, n, r, memo):
    key = (X, n, r)
    if key in memo:
        return memo[key]
    if len(X) < r:
        out = None
    elif r <= 1:
        out = 0
    else:
        inv5 = pow(5, -1, 2 * n)
        A0 = frozenset(((k + 1) // 2) % (n // 2) for k in X if k % 8 == 1)
        A1 = frozenset((((k * inv5) % n + 1) // 2) % (n // 2) for k in X if k % 8 == 5)
        best = None
        for j in range(r + 1):
            a, b = emin_rec(A0, n // 2, j, memo), emin_rec(A1, n // 2, r - j, memo)
            if a is not None and b is not None:
                c = 2 * a + 2 * b + 4 * j * (r - j)
                best = c if best is None or c < best else best
        out = best
    memo[key] = out
    return out


def claim_4():
    rng, memo = random.Random(4), {}
    for n in (64, 128):
        for N in (7, 9):
            for _ in range(10):
                ks = sorted(rng.sample(range(1, n, 4), N))
                brute = min(energy(S, n) for S in itertools.combinations(ks, 5))
                assert emin_rec(frozenset(ks), n, 5, memo) == brute, (n, ks)


def v2(x):
    return (x & -x).bit_length() - 1


def claim_5():
    import cmath
    out = {}
    for M in (16, 32, 64):
        w = [0] + [2 ** (2 + v2(d)) for d in range(1, M)]
        wh = [sum(w[d] * cmath.exp(2j * cmath.pi * f * d / M) for d in range(M)) for f in range(M)]
        by = {}
        for f in range(M):
            key = v2(f) if f else "dc"
            by.setdefault(key, []).append(wh[f])
        assert all(max(abs(z - zs[0]) for z in zs) < 1e-9 and abs(zs[0].imag) < 1e-9 for zs in by.values())
        L = M.bit_length() - 1
        assert all(abs(wh[f] - (2 * M * (v2(f) - 1) if f else 2 * M * L)) < 1e-9 for f in range(M))
        rng = random.Random(M)
        for _ in range(20):
            B = rng.sample(range(M), 5)
            E = sum(w[(a - b) % M] for a, b in itertools.combinations(B, 2))
            spec = sum(wh[f] * abs(sum(cmath.exp(2j * cmath.pi * f * b / M) for b in B)) ** 2 for f in range(M)) / (2 * M)
            assert abs(E - spec.real) < 1e-6
        out[M] = {k: round(v[0].real) for k, v in by.items()}
    for m in range(4, 13):
        n = 2 ** m
        assert all((k * (1 + n // 2) - k - n // 2) % n == 0 for k in range(1, n, 2))
        assert pow(5, n // 8, n) == (1 + n // 2) % n if n >= 16 else True
        from math import comb
        E = [comb(n, j) // 2 % 2 for j in range(1, n)]
        assert [j + 1 for j, e in enumerate(E) if e] == [n // 2]
    C = Cyc(64)
    assert C.val(C.sub(C.mono(32), C.mono(0))) == 32 and C.val(C.sub(C.mono(64), C.mono(0))) == 64
    return out


def octagon(ks, n):
    s = {k % n for k in ks}
    return any(all((c + j * n // 4) % n in s for j in range(4)) for c in range(1, n, 4))


def claim_6():
    Cs = {n: Cyc(n) for n in (64, 128, 256)}
    dil = lambda ks: [2 * k - 1 for k in ks]

    def parts(C, ks):
        Emin = min(energy(S, C.n) for S in itertools.combinations(ks, 5))
        sk = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
        v = C.val(C.G(ks))
        return v, sk, v - 28 - C.n - Emin - sk

    rng = random.Random(11)
    orbit = sorted(set(tuple(sorted((a * k) % 64 for k in (1, 5, 9, 17, 33, 37, 49))) for a in range(1, 64, 4)))
    cases = [list(o) for o in orbit[:4]] + [[1, 9, 17, 49, 69, 97, 101]]
    cases += [sorted(k + 64 * rng.randint(0, 1) for k in rng.sample(range(1, 64, 4), 7)) for _ in range(60)]
    aligned = births = lam20 = 0
    for ks in cases:
        t = [parts(Cs[64], ks), parts(Cs[128], dil(ks)), parts(Cs[256], dil(dil(ks)))]
        sk, u = [x[1] for x in t], [x[2] for x in t]
        lam0, lam1 = 2 * t[0][0] - t[1][0], 2 * t[1][0] - t[2][0]
        assert all(t[j][0] - 28 - (64 << j) - (2 ** j) * (t[0][0] - 28 - 64 - sk[0] - u[0]) == sk[j] + u[j] for j in range(3))
        assert lam0 == 28 + 2 * sk[0] - sk[1] + 2 * u[0] - u[1] and lam1 == 28 + 2 * sk[1] - sk[2] + 2 * u[1] - u[2]
        if sk[0] % 8 == 0:
            assert u == [0, 0, 0] and sk[1] == 2 * sk[0] and sk[2] == 2 * sk[1] and lam0 == lam1 == 28, (ks, t)
            aligned += 1
        else:
            assert sk[0] in (36, 44) and sk[1] == 2 * sk[0] + 4 and sk[2] == 2 * sk[1] + 4, (ks, t)
            assert all(u[j + 1] in (4, 2 * u[j] - 4, 2 * u[j] + 4) for j in range(2)) and (u[1] != 4 or u[2] == 4), (ks, u)
            if sk[0] == 44:
                assert octagon(ks, 64), ks
        assert lam1 in (20, 28) and (lam1 == 20) == (sk[0] % 8 != 0 and u[2] == 2 * u[1] + 4), (ks, t)
        lam20 += lam1 == 20
        if lam0 != lam1:
            assert u[1] == 4 < u[0] and lam0 == 20 + 2 * u[0], (ks, t)
            births += 1
    assert (aligned, births, lam20) == (55, 4, 5), (aligned, births, lam20)
    return aligned, births, lam20


if __name__ == "__main__":
    import time

    t0 = time.time()
    claims_1_2()
    print("(1)(2) S1 = (-1)^r Vand Vol_r(closed Lagrange path) and S1 = Pf(6x6 Levy-area matrix bordered by power sums), N = 5..11, exact")
    claim_3()
    print("(3) sign blindness: random committee signs never move v(S1) at level 64, and v(S1) <= E_min + n")
    claim_4()
    print("(4) floor = tropical q-binomial recursion over the root split, equal to brute force at 64 and 128 for N = 7, 9")
    print(f"(5) energy kernel DFT by dyadic scale {claim_5()}; half-turn = Nyquist shift on classes; E(t) = 1 + t^(n/2) mod 2")
    print(f"(6) dilation towers (aligned, birth departures, lambda_1 = 20) = {claim_6()}: lambda = 4N + (2sk - sk') + (2u - u'), u-families 0, 4, 4 + 8.2^j, 8.2^j - 4")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
