#!/usr/bin/env python3
"""
o026vt — zeros of fixed-degree windows are nearly coset-closed: the singles bound for every degree and every prime power, the
p-core (coset-blind) Schur functions, and the exponent-sharp count for odd degree (round note §211).

Runtime: about 10 s.  numpy only.

Setting.  N = p^m, T ⊂ mu_N, R = T minus its full mu_p-cosets (for p = 2: the singles), s = |R|, X = p_1(R) = p_1(T), sigma_c: zeta ->
zeta^c, M_q = E_iota |iota X|^q over the embeddings.  f = sum_{mu |- j} c_mu p_mu homogeneous of degree j with c_{1^j} != 0 (every Schur
function, e_j, h_j, every coordinate window of size j).

Claims.
(1) [P] Inputs.  (a) A full mu_p-coset cancels in p_c for p ∤ c, so p_c(T) = sigma_c(X).  (b) For p = 2, s = ||p_1(T)||^2 (the number of
    singles is the squared power-basis norm of the first power sum); for odd p, E|X|^2 >= s/(p-1) (Ramanujan sums).  (c) For every k,
    p_{pk}(T) is a sum of at most N roots of unity whose multiplicities are at most gcd(pk, N), so E|p_{pk}(T)|^2 <= 2 pk N and
    sup |p_{pk}(T)| <= N.  Checked on random sets: (b) at N = 64, (c) at N = 64 for k <= 6.
(2) [P] Singles bound.  If f(T) = 0 then s <= C_f max(1, N^{2/p - 1/j}), C_f depending on f only; for p = 2, s <= C_f N^{1 - 1/j}.
    Proof: the top term c_{1^j} X^j has norm M_{2j}^{1/2}; every other term has o <= j - 2 (p = 2) or o <= j - 1 twist factors and level-down
    factors p_{pk}(T) of total weight j - o; Hoelder (twists in L^{2j}, level-down factors equally in L^{2b}, b <= j/p) and interpolation
    bound it by C u^o (N^{2/p - 1/j})^{(j-o)/2}, u = M_{2j}^{1/2j} >= E|X|^2 ^{1/2}.
(3) [P] Count.  For p = 2, |Z(f)_t| <= sum_{s <= C_f N^{1-1/j}} C(N/2, s) 2^s C(N/2 - s, (t-s)/2) = 2^{O(N^{1-1/j} log N)} C(N/2, floor(t/2)).
    For odd j every antipodally closed set is a zero (s_lambda(-T) = (-1)^{|lambda|} s_lambda(T)), so for odd fixed degree and even t the
    zero count is the antipodal family up to a subexponential factor (for odd t an upper bound only).  Checked: odd Schur functions vanish on 200 random antipodally closed sets
    at N = 32.
(4) [P] Coset-blind Schur functions are exactly the p-cores.  A p-core has no hook divisible by p, so by Murnaghan–Nakayama s_lambda lies in
    Q[p_c : p ∤ c]; conversely the character then vanishes on p-singular classes, restricts to a multiple of the regular character on a Sylow
    p-subgroup, so p^{v_p(n!)} divides f^lambda and by the hook-length formula lambda is a p-core.  [T] checked up to degree 10 (p = 2), 9 (p = 3).
(5) [T] Data.  At N = 16 the zeros of e_j (j < t) have at most 3, 4, 6, 6, 4, 4 singles for j = 2..7.  At N = 9 (p = 3) the zeros of e_2
    are exactly the unions of full mu_3-cosets plus at most one point (e_2 = (X^2 - sigma_2 X)/2 is coset-blind, and X^2 = sigma_2 X forces
    E|X|^2 <= 1).

The prize is not proved.
"""
import math

import numpy as np

rng = np.random.default_rng(211)


def hvec(x, n):
    h = np.zeros(n + 1, dtype=complex)
    h[0] = 1
    for v in x:
        for k in range(1, n + 1):
            h[k] += v * h[k - 1]
    return h


def schur(lam, x):
    n = sum(lam) + len(lam) + 2
    h = hvec(x, n)
    l = len(lam)
    return np.linalg.det(np.array([[h[lam[i] - i + j] if 0 <= lam[i] - i + j <= n else 0 for j in range(l)] for i in range(l)]))


def parts(n, m=None):
    m = m or n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for q in parts(n - k, k):
            yield (k,) + q


def hooks(lam):
    conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    return [lam[i] - j - 1 + conj[j] - i for i in range(len(lam)) for j in range(lam[i])]


def is_core(lam, p):
    return all(h % p for h in hooks(lam))


def blind(lam, p, trials=3):
    w = np.exp(2j * np.pi / p)
    for _ in range(trials):
        x = list(rng.normal(size=len(lam) + 2) + 1j * rng.normal(size=len(lam) + 2))
        t = rng.normal() + 1j * rng.normal()
        a, b = schur(lam, [t * w ** k for k in range(p)] + x), schur(lam, x)
        if abs(a - b) > 1e-7 * max(1, abs(b)):
            return False
    return True


def embed_values(T, N, k=1):
    """iota(p_k(T)) over the phi(N) embeddings zeta -> zeta^c, gcd(c, N) = 1"""
    cs = [c for c in range(1, N) if math.gcd(c, N) == 1]
    z = np.exp(2j * np.pi / N)
    return np.array([sum(z ** ((c * k * a) % N) for a in T) for c in cs])


def check_inputs(N):
    h = N // 2
    for _ in range(200):
        T = set(rng.choice(N, size=int(rng.integers(1, N)), replace=False).tolist())
        s = sum(1 for a in T if (a + h) % N not in T)
        v = embed_values(T, N)
        assert abs(np.mean(np.abs(v) ** 2) - s) < 1e-8                      # (1b), p = 2
        for k in range(1, 7):
            w = embed_values(T, N, 2 * k)
            assert np.mean(np.abs(w) ** 2) <= 2 * (2 * k) * N + 1e-8          # (1c)
            assert np.abs(w).max() <= N + 1e-8
    return 200


def check_odd_vanishing(N):
    lams = [lam for n in (3, 5, 7) for lam in parts(n)]
    z = np.exp(2j * np.pi / N)
    for _ in range(200):
        half = rng.choice(N // 2, size=int(rng.integers(2, N // 2)), replace=False)
        T = [z ** a for a in half] + [-(z ** a) for a in half]
        lam = lams[int(rng.integers(len(lams)))]
        assert abs(schur(lam, T)) < 1e-6 * max(1, len(T)) ** sum(lam)
    return 200


def max_singles_e(N, jmax):
    h = N // 2
    z = np.exp(2j * np.pi / N)
    mx = {j: 0 for j in range(2, jmax + 1)}
    for mask in range(1, 1 << N):
        T = [a for a in range(N) if mask >> a & 1]
        c = np.array([1.0 + 0j])
        for a in T:
            c = np.convolve(c, [1, z ** a])
        s = sum(1 for a in T if (a + h) % N not in T)
        for j in range(2, jmax + 1):
            if j < len(T) and abs(c[j]) < 1e-7:
                mx[j] = max(mx[j], s)
    return mx


def check_p3_e2():
    N, p = 9, 3
    z = np.exp(2j * np.pi / N)
    for mask in range(1, 1 << N):
        T = [a for a in range(N) if mask >> a & 1]
        c = np.array([1.0 + 0j])
        for a in T:
            c = np.convolve(c, [1, z ** a])
        zero = len(T) >= 2 and abs(c[2]) < 1e-9
        full = [a for a in range(N // p) if all((a + k * (N // p)) in T for k in range(p))]
        rest = len(T) - p * len(full)
        if len(T) >= 2:
            assert zero == (rest <= 1), T
    return 1 << N


def main():
    print("(1) inputs checked on %d random sets at N = 64" % check_inputs(64))
    print("(3) odd-degree Schur functions vanish on %d random antipodally closed sets at N = 32" % check_odd_vanishing(32))
    for p, dmax in ((2, 10), (3, 9)):
        for n in range(1, dmax + 1):
            B = [l for l in parts(n) if blind(l, p)]
            C = [l for l in parts(n) if is_core(l, p)]
            assert B == C, (p, n, B, C)
    print("(4) coset-blind Schur functions = p-cores, p = 2 up to degree 10 and p = 3 up to degree 9")
    mx = max_singles_e(16, 7)
    assert mx == {2: 3, 3: 4, 4: 6, 5: 6, 6: 4, 7: 4}, mx
    print("(5) N = 16: max singles among zeros of e_j, j = 2..7:", mx)
    check_p3_e2()
    print("(5) N = 9: zeros of e_2 (|T| >= 2) are exactly the unions of full mu_3-cosets plus at most one point")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
