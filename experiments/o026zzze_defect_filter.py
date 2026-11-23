"""Polyphase reduction, the defect filter, the two left-kernel lemmas, and the census law.

RS[F_p, mu_N, k], D = N - k checks, syndromes S_j(w) = sum_x w(x) x^j (j = 1..D), error weight e, excess a = D - e.
A support E is bad on the line u + z v at z iff c_r = sum_{x not in E} (u + z v)(x) Lambda_E(x) x^r = 0 for r = 1..a.
pi(x) = x^M, N' = N/M, Phi_J(f) = sum_{y not in J} Lambda'_J(y) f(y) on mu_{N'}, W_c(y) = sum_{x^M = y} w(x) x^c.

Claims checked exactly (mod p = 2013265921 = 15*2^27 + 1, N | p - 1):
 1. Polyphase [P]: for E = pi^{-1}(I), c_{M rho + c} = Phi_I(y^rho W_c).
 2. Defect filter [P]: for E = pi^{-1}(I) minus R (at most one point per fibre), I' = I minus pi(R),
    Lambda_E(x) = Lambda'_{I'}(x^M) K_R(x) with K_R(x) = prod_{x0 in R} (x^M - x0^M)/(x - x0) (a polynomial), and
    c_r = Phi_{I'}(W^R_r), W^R_r(y) = sum_{x^M = y} w(x) K_R(x) x^r.
 3. Lemma B [P]: a line inside span{nu(beta) : beta in B} with deg B <= a - 1 (B mixing domain points, off-domain
    points and the curve points 0, infinity) has correlated agreement or at most one bad challenge.
 4. Moving recurrence outside the list regime [T]: with D = 2M, s_u = (t, 0), s_v = (0, -t), every member of the
    pencil satisfies the recurrence X^M + z (degree M > a - 1, so this is not a left-kernel vector of the a-row
    Hankel pencil). At N = 16, M = 4 (D = 8, e = 5, a = 3) the bad set is exactly -mu_4 (4 challenges), no CA.
    Lemma C [P] (proof, not tested): in the list regime 2a - 2 <= e + 1, a row-index-1 left-kernel vector
    lambda_0 + z lambda_1 forces s_u, s_v into the span of the common roots of lambda_0, lambda_1 (Vandermonde on the
    cross term), so Lemma B applies.
 5. Census law [D]: a* = 1 + 2 max{M : log2 C(N/M, D/M - 2) > A}, A = log2(eps* q) = 126.857, N = 2^20: last
    attacked rungs 8192, 8192, 8192, 4096 at rates 1/2, 1/4, 1/8, 1/16; binding census log2 C(128, 62) = 124.08;
    margins A - log2 C(N/M*, D/M* - 2) = 2.78, 23.61, 55.17, 36.25 bits.

Runtime well under a minute.
"""

import itertools
import random
from math import lgamma, log

P = 2013265921
rng = random.Random(20261123)


def root_of_unity(n):
    g = 31  # primitive root of P
    w = pow(g, (P - 1) // n, P)
    assert pow(w, n // 2, P) == P - 1
    return w


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % P
    return out


def peval(c, x):
    s = 0
    for co in reversed(c):
        s = (s * x + co) % P
    return s


def locator(pts):
    c = [1]
    for x in pts:
        c = pmul(c, [(-x) % P, 1])
    return c


def moments(w, E, dom, a):
    lam = locator([dom[i] for i in E])
    Es = set(E)
    return [sum(w[i] * peval(lam, dom[i]) * pow(dom[i], r, P) for i in range(len(dom)) if i not in Es) % P
            for r in range(1, a + 1)]


def check_polyphase_and_filter(N, M, D, trials=4):
    dom = [pow(root_of_unity(N), i, P) for i in range(N)]
    Np = N // M
    ydom = [pow(dom[i], M, P) for i in range(Np)]     # y = x^M; x = dom[i + t*Np] has the same image
    fib = {j: [j + t * Np for t in range(M)] for j in range(Np)}  # indices x with x^M = ydom[j]
    for i in range(N):
        assert pow(dom[i], M, P) == ydom[i % Np]
    for _ in range(trials):
        w = [rng.randrange(P) for _ in range(N)]
        # exact coset union
        I = rng.sample(range(Np), Np // 2)
        E = sorted(x for j in I for x in fib[j])
        a = D - len(E)
        if a < 1:
            continue
        lamI = locator([ydom[j] for j in I])
        c = moments(w, E, dom, a)
        for r in range(1, a + 1):
            rho, cc = divmod(r, M)
            if cc == 0:
                rho, cc = rho - 1, M
            Wc = [sum(w[x] * pow(dom[x], cc, P) for x in fib[j]) % P for j in range(Np)]
            phi = sum(peval(lamI, ydom[j]) * pow(ydom[j], rho, P) * Wc[j] for j in range(Np) if j not in I) % P
            assert phi == c[r - 1], ("polyphase", N, M, r)
        # defect filter: remove one point from each of d fibres of I
        d = min(2, len(I))
        Rfib = rng.sample(I, d)
        R = [fib[j][rng.randrange(M)] for j in Rfib]
        E2 = sorted(set(E) - set(R))
        Ip = [j for j in I if j not in Rfib]
        KR = [1]
        for x0 in R:
            # (x^M - x0^M)/(x - x0) = sum_t x^{M-1-t} x0^t
            KR = pmul(KR, [pow(dom[x0], M - 1 - i, P) for i in range(M)])
        lamIp_xM = [0] * (M * len(Ip) + 1)
        for i, co in enumerate(locator([ydom[j] for j in Ip])):
            lamIp_xM[M * i] = co
        lhs = locator([dom[x] for x in E2])
        rhs = pmul(lamIp_xM, KR)
        assert lhs == rhs[:len(lhs)] and all(v == 0 for v in rhs[len(lhs):]), "factorization"
        a2 = D - len(E2)
        c2 = moments(w, E2, dom, a2)
        lamIp = locator([ydom[j] for j in Ip])
        for r in range(1, a2 + 1):
            WR = [sum(w[x] * peval(KR, dom[x]) * pow(dom[x], r, P) for x in fib[j]) % P for j in range(Np)]
            phi = sum(peval(lamIp, ydom[j]) * WR[j] for j in range(Np) if j not in Ip) % P
            assert phi == c2[r - 1], ("filter", N, M, r)
    return True


def syndrome_point(beta, D):
    if beta == 'zero':
        return [1] + [0] * (D - 1)
    if beta == 'inf':
        return [0] * (D - 1) + [1]
    return [pow(beta, j, P) for j in range(1, D + 1)]


def bad_set(su, sv, dom, e, D):
    """Return (ca, set of bad z in F_p plus 'inf') over all e-supports, via the rank-one moment test."""
    a = D - e
    bad = set(); ca = False
    for E in itertools.combinations(range(len(dom)), e):
        lam = locator([dom[i] for i in E])
        A = [sum(lam[i] * su[r + i] for i in range(e + 1)) % P for r in range(a)]
        B = [sum(lam[i] * sv[r + i] for i in range(e + 1)) % P for r in range(a)]
        if all(x == 0 for x in A) and all(x == 0 for x in B):
            ca = True; continue
        if any((A[r1] * B[r2] - A[r2] * B[r1]) % P for r1 in range(a) for r2 in range(r1 + 1, a)):
            continue
        rr = next((r for r in range(a) if B[r]), None)
        bad.add('inf' if rr is None else (-A[rr] * pow(B[rr], P - 2, P)) % P)
    return ca, bad


def check_lemma_B(N=16, D=7, e=3):
    a = D - e
    dom = [pow(root_of_unity(N), i, P) for i in range(N)]
    count = 0
    for _ in range(12):
        size = rng.randint(1, a - 1)
        B = []
        for _ in range(size):
            kind = rng.random()
            if kind < 0.35:
                B.append(dom[rng.randrange(N)])
            elif kind < 0.5:
                B.append(rng.choice(['zero', 'inf']))
            else:
                B.append(rng.randrange(2, P))
        pts = [syndrome_point(b, D) for b in B]
        su = [sum(rng.randrange(P) * p_[j] for p_ in pts) % P for j in range(D)]
        sv = [sum(rng.randrange(P) * p_[j] for p_ in pts) % P for j in range(D)]
        ca, bad = bad_set(su, sv, dom, e, D)
        assert ca or len(bad) <= 1, ("Lemma B", B, len(bad))
        count += 1
    return count


def check_lemma_C(N=16, M=2, e=3):
    D = 2 * M
    dom = [pow(root_of_unity(N), i, P) for i in range(N)]
    t = [rng.randrange(1, P) for _ in range(M)]
    su = t + [0] * M
    sv = [0] * M + [(-x) % P for x in t]
    ca, bad = bad_set(su, sv, dom, min(e, D - 1), D)
    w = root_of_unity(N)
    target = {(-pow(w, M * i, P)) % P for i in range(N // M)}
    return ca, len(bad), len(bad & target), len(target)


def lb(n, k):
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / log(2)


def census_law():
    N, A = 2 ** 20, 126.857
    out = {}
    for rho in (2, 4, 8, 16):
        D = N - N // rho
        Ms = [2 ** j for j in range(1, 19) if lb(N // 2 ** j, D // 2 ** j - 2) > A]
        Mstar = max(Ms)
        nxt = 2 * Mstar
        out[rho] = (2 * Mstar, round(A - lb(N // nxt, D // nxt - 2), 2), round(lb(N // nxt, D // nxt - 2), 2))
    return out


if __name__ == '__main__':
    for N, M, D in ((32, 2, 20), (32, 4, 24), (64, 8, 40), (64, 4, 36)):
        assert check_polyphase_and_filter(N, M, D)
    nB = check_lemma_B()
    rC2 = check_lemma_C(16, 4, 5)
    law = census_law()
    print("polyphase + defect filter: exact at N = 32, 64")
    print(f"Lemma B: {nB} constructed lines, each CA or <= 1 bad challenge")
    print(f"moving recurrence X^M + z (D = 2M): (ca, |bad|, |bad & -mu_N/M|, |-mu_N/M|) = {rC2} (M=4)")
    print(f"census law: {law}")
    assert [law[r][0] for r in (2, 4, 8, 16)] == [8192, 8192, 8192, 4096]
    assert law[2][2] == 124.08 and law[2][1] == 2.78
    assert [law[r][1] for r in (4, 8, 16)] == [23.61, 55.17, 36.25]
    assert rC2 == (False, 4, 4, 4)
    print("all claims hold")
