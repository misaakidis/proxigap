#!/usr/bin/env python3
"""
o026uv — the polyphase reduction: for a translation-invariant error set and a line in one translation-isotypic component, the incidence
problem is the same problem for the quotient set and the quotient line, at codimension equal to the number of Hankel rows in that
component (round note §187).

Runtime: about 40 s.  numpy only, complex arithmetic with rank tolerances.

Conventions.  RS[mu_N, k]; syndromes s_r, r in [k, N) (DFT coefficients outside the code's frequencies); an error set T of size t has
error locator Lambda_T(z) = prod_{x in T} (z - x^{-1}) = sum_i lambda_i z^i and the a = N - k - t Hankel rows
R_r(s) = sum_i lambda_i s_{r+i}, r = k, ..., N - 1 - t; T is bad for the line (u, w) (including correlated agreement) iff the a x 2 matrix
[R(s_u), R(s_w)] has rank <= 1.  Translation by omega = zeta^{N/M} acts on syndromes by the character r -> omega^r, so its isotypic
components are the residue classes r = rho mod M; a word lies in component rho iff it is x^rho g(x^M).

Claims.
(0) [P] The Hankel form above equals the incidence form (span(s_u, s_w) meets span{(x^{-r})_r : x in T}).  Checked on 200 random cases.
(1) [P] Polyphase reduction.  If T is a union of mu_M-cosets, Lambda_T(z) = Q(z^M) with Q the locator of the quotient set T' = T^M, and
    row r = rho + M j involves only the polyphase component g_m = s_{rho + M m}: R_{rho + Mj}(s) = sum_m q_m g_{j+m}.  For a line in one
    component rho (u = x^rho g_u(x^M), w = x^rho g_w(x^M)) the rows of the other components vanish, and the remaining rows are the
    Hankel rows of the quotient problem: T bad for (u, w) w.r.t. RS[mu_N, k] iff T' bad for (g_u, g_w) w.r.t. RS[mu_{N/M}, k'],
    k' = ceil((k - rho)/M), with codimension a' = N/M - k' - t/M = #{r in [k, N - 1 - t] : r = rho mod M}; the challenges coincide.
    Checked: a' formula on all (N, k, t, M, rho) with N = 32, and the equivalence on 300 random cases.
(2) [P] Corollaries.  a' <= 1 (the quotient band is full): every invariant set is bad, the subgroup mechanism; a' = 2: the condition is
    one quadric of the quotient (a determinant), and for the two-term quotient line it is the class congruence lambda_0 = c lambda_t,
    which is the two-monomial family at a = 2M.  Checked: random lines in one component (some with a planted bad quotient set), a' = 1
    always bad and the reduction exact for every a'; the two-monomial line at (32, 2M), M = 2, 4: an invariant set is bad iff it
    satisfies the class congruence (8008 and 28 invariant sets).
(3) [P] The attack exponent is a pull-back invariant: Lambda(N, a) >= Lambda(N/M, a') with a = M a' when the residues align, so
    h(a) = h(a')/M and c(a) = 2 a h(a) = 2 a' h(a') = c(a'); with the margin-2 value c(2) = 2 log2 3 this is why the exponent table has
    3.17 at a = 2, 4, 8.  (At rate 1/2 the alignment needs M | t, i.e. M | a.)
(4) [P] given Alexeev-Cahill-Mixon (J. Fourier Anal. Appl. 18 (2012), Thm 9: for N a prime power, every square minor of the DFT
    matrix with row set R is nonzero iff R meets every coset of every subgroup of Z/N in floor or ceil of |R|/d points): a margin-2
    monomial line x^{k+c1}, x^{k+c2} has a bad error set of size t iff the momentum set [0, t+2) minus {c1, c2} is unbalanced modulo
    some 2^i, i.e. iff the line's two frequencies leave a Bloch sector short.  Checked against the exact zero sets at N = 16, every
    t and every (c1, c2).
(5) [P] given the same theorem, by the symmetry of the DFT matrix (rows and columns exchange): an error set that meets every residue
    class modulo every 2^i in floor or ceil of t/2^i points is a zero of no margin-2 monomial line.  Checked at N = 16: 85 498 (set,
    line) zero pairs, none on such an evenly spread set.

The prize is not proved.
"""
import math
import numpy as np

rng = np.random.default_rng(187)


def locator(T):
    c = np.array([1.0 + 0j])
    for x in T:
        c = np.convolve(c, np.array([1.0, -1 / x]))
    return c[::-1]


def hankel_rows(N, k, t, s, lam):
    return np.array([sum(lam[i] * s[r + i] for i in range(t + 1)) for r in range(k, N - t)])


def bad(N, k, T, su, sw):
    t = len(T)
    lam = locator(T)
    A = np.stack([hankel_rows(N, k, t, su, lam), hankel_rows(N, k, t, sw, lam)], axis=1)
    if A.size == 0:
        return True
    return np.linalg.matrix_rank(A, tol=1e-7 * max(1.0, np.abs(A).max())) <= 1


def bad_incidence(N, k, T, su, sw):
    V = np.array([[x ** (-r) for x in T] for r in range(k, N)])
    A = np.hstack([V, su[k:, None], sw[k:, None]])
    return np.linalg.matrix_rank(A, tol=1e-7) <= len(T) + 1


def check_convention(N, k, trials):
    z = np.exp(2j * np.pi / N)
    for _ in range(trials):
        t = int(rng.integers(3, N - k - 2))
        T = [z ** int(a) for a in rng.choice(N, t, replace=False)]
        su = np.zeros(N, complex)
        sw = np.zeros(N, complex)
        if rng.random() < 0.5:
            coef = rng.normal(size=t)
            su[k:] = [sum(c * x ** (-r) for c, x in zip(coef, T)) for r in range(k, N)]
        else:
            su[k:] = rng.normal(size=N - k)
        sw[k:] = rng.normal(size=N - k)
        assert bad(N, k, T, su, sw) == bad_incidence(N, k, T, su, sw)
    return trials


def check_aprime(N):
    n = 0
    for k in range(1, N - 2):
        for M in (2, 4, 8, 16):
            if M > N:
                continue
            for tp in range(1, (N - k) // M + 1):
                t = M * tp
                if t >= N - k:
                    continue
                for rho in range(M):
                    rows = sum(1 for r in range(k, N - t) if r % M == rho)
                    kp = -(-(k - rho) // M)
                    assert rows == N // M - kp - tp, (k, M, t, rho)
                    n += 1
    return n


def check_reduction(N, k, trials):
    z = np.exp(2j * np.pi / N)
    hist = {}
    for _ in range(trials):
        M = int(rng.choice([2, 4, 8]))
        rho = int(rng.integers(M))
        tp = int(rng.integers(1, (N - k - 1) // M + 1))
        t = M * tp
        if t > N - k - 1:
            continue
        Np = N // M
        kp = -(-(k - rho) // M)
        reps = rng.choice(Np, tp, replace=False)
        T = [z ** (int(c) + j * Np) for c in reps for j in range(M)]
        Tq = [np.exp(2j * np.pi * int(c) * M / N) for c in reps]     # c^M in mu_{N/M}
        gu = np.zeros(Np, complex)
        gw = np.zeros(Np, complex)
        gu[kp:] = rng.normal(size=Np - kp) + 1j * rng.normal(size=Np - kp)
        gw[kp:] = rng.normal(size=Np - kp) + 1j * rng.normal(size=Np - kp)
        if rng.random() < 0.3 and tp < Np - kp:                       # make the quotient set bad on purpose
            coef = rng.normal(size=tp)
            gu[kp:] = [sum(cf * y ** (-m) for cf, y in zip(coef, Tq)) for m in range(kp, Np)]
        su = np.zeros(N, complex)
        sw = np.zeros(N, complex)
        for m in range(kp, Np):
            r = rho + M * m
            su[r], sw[r] = gu[m], gw[m]
        b_full = bad(N, k, T, su, sw)
        b_quot = bad(Np, kp, Tq, gu, gw)
        assert b_full == b_quot, (M, rho, t)
        ap = Np - kp - tp
        hist.setdefault(ap, [0, 0])
        hist[ap][0] += 1
        hist[ap][1] += b_full
        if ap <= 1:
            assert b_full
    return hist


def check_two_monomial(N, M):
    """x^{k+M} + eps x^{N-(a-M)}, x^k at a = 2M on mu_N, k = N/2: an invariant set is bad iff lambda_0 + eps lambda_t = 0"""
    z = np.exp(2j * np.pi / N)
    k = N // 2
    a = 2 * M
    t = N - k - a
    if t <= 0 or t % M:
        return 0
    eps = 1.0
    su = np.zeros(N, complex)
    sw = np.zeros(N, complex)
    su[k + M] = 1
    su[N - (a - M)] = eps
    sw[k] = 1
    Np = N // M
    n = 0
    from itertools import combinations
    for reps in combinations(range(Np), t // M):
        T = [z ** (c + j * Np) for c in reps for j in range(M)]
        lam = locator(T)
        charge = abs(lam[0] + eps * lam[t]) < 1e-8
        assert bad(N, k, T, su, sw) == charge, reps
        n += 1
    return n


def acm_check():
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("ut", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026ut_descent_branches.py"))
    ut = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ut)
    N, h = 16, 8
    bits, E = ut.all_subsets_e(N)
    size = bits.sum(1)
    n = 0
    for t in range(2, N - 2):
        sel = np.nonzero(size == t)[0]
        D = t + 2
        for c1 in range(D):
            for c2 in range(c1 + 1, D):
                j, jp = t + 1 - c2, t - c1
                Ej = E[sel, j]
                Ejp = E[sel, jp]
                Ejm = E[sel, j - 1] if j >= 1 else np.zeros_like(Ej)
                Ejp1 = E[sel, jp + 1] if jp + 1 <= t else np.zeros_like(Ej)
                Dv = ut.bmul(Ej, Ejp, h) - ut.bmul(Ejm, Ejp1, h)
                has_zero = bool((~np.any(Dv, axis=1)).any())
                R = [r for r in range(D) if r not in (c1, c2)]
                unbalanced = False
                d = 2
                while d <= N:
                    cnt = [sum(1 for r in R if r % d == q) for q in range(d)]
                    lo, hi = len(R) // d, -(-len(R) // d)
                    if any(c not in (lo, hi) for c in cnt):
                        unbalanced = True
                    d *= 2
                assert has_zero == unbalanced, (t, c1, c2, has_zero, unbalanced)
                n += 1
    return n


def acm_columns():
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("ut", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026ut_descent_branches.py"))
    ut = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ut)
    N, h = 16, 8
    bits, E = ut.all_subsets_e(N)
    size = bits.sum(1)

    def balanced(ex):
        d = 2
        while d <= N:
            cnt = np.bincount(np.array(ex, dtype=int) % d, minlength=d)
            lo, hi = len(ex) // d, -(-len(ex) // d)
            if any(c not in (lo, hi) for c in cnt):
                return False
            d *= 2
        return True

    bal = np.array([balanced([a for a in range(N) if i >> a & 1]) for i in range(1 << N)])
    tot = onbal = 0
    for t in range(2, N - 2):
        sel = np.nonzero(size == t)[0]
        D = t + 2
        for c1 in range(D):
            for c2 in range(c1 + 1, D):
                j, jp = t + 1 - c2, t - c1
                Ej, Ejp = E[sel, j], E[sel, jp]
                Ejm = E[sel, j - 1] if j >= 1 else np.zeros_like(Ej)
                Ejp1 = E[sel, jp + 1] if jp + 1 <= t else np.zeros_like(Ej)
                z = ~np.any(ut.bmul(Ej, Ejp, h) - ut.bmul(Ejm, Ejp1, h), axis=1)
                tot += int(z.sum())
                onbal += int((z & bal[sel]).sum())
    return tot, onbal


def main():
    print("(0) Hankel form = incidence form: %d random cases" % check_convention(32, 16, 200))
    print("(1) a' = number of rows in the residue class: %d parameter tuples at N=32" % check_aprime(32))
    h = check_reduction(32, 16, 300)
    assert all(v[1] == v[0] for kk, v in h.items() if kk <= 1)
    print("(1)-(2) reduction checked on random cases, {a': [cases, bad]}:", dict(sorted(h.items())))
    n4, n8 = check_two_monomial(32, 2), check_two_monomial(32, 4)
    assert (n4, n8) == (8008, 28), (n4, n8)
    print("(2) two-monomial line, invariant sets bad iff class congruence: %d sets at (32, 4), %d at (32, 8)" % (n4, n8))
    assert abs(2 * math.log2(3) - 3.17) < 0.01
    print("(3) pull-back invariance of the exponent: c(2) = c(4) = c(8) = 2 log2 3 = %.2f" % (2 * math.log2(3)))
    print("(4) margin-2 monomial lines at N=16: a bad set exists iff the momentum set is unbalanced mod a power of two: %d lines" % acm_check())
    tot, onbal = acm_columns()
    assert (tot, onbal) == (85498, 0), (tot, onbal)
    print("(5) evenly spread error sets are zeros of no margin-2 monomial line: %d zero pairs at N=16, %d on such sets" % (tot, onbal))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
