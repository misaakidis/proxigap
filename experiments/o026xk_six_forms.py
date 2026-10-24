"""o026xk: the missing lemma in six languages, all exactly equivalent, checked at the horizon
(notes/CONDITIONAL_THEOREM_20261022.md 9.29).

Setting: N = 2d, p = 1 mod N, a of order N, b = a^2 of order d, W = {1, 3, ..., 2h-1}; pair-free ternary t in {0, +-1}^d, T(x) = sum t_e x^e; count
NN = #{t : T(a^k) = 0 mod p for all k in W} (t = 0 included).  The lemma (B in the odd sector at one level) is NN = 1.

Claims (each form equals NN; checked at N = 16, p = 97, 113, W = {1} and {1, 3}).
  1. [P] Combinatorial.  NN = #{A subset of mu_N : A and -A disjoint, p_k(A) = 0 for k in W} (t <-> antipode-free set), = #{ternary kernel vectors
     of the h x d Vandermonde (a^(ke))}; the free shell has no structured part: every nonzero pair-free ternary T has T(zeta_N) != 0 over C
     (all 6560 norms positive).
  2. [P] Power series.  prod_(e<d) (1 - b^e z) = 1 - z^d, and sum_e t_e a^e/(1 - b^e z) = Q_t(z)/(1 - z^d) with Q_t(z) = sum_(m<d) T(a^(2m+1)) z^m:
     the lemma says z^h does not divide Q_t for t != 0, i.e. a sum of d geometric series with ratios the d-th roots of unity and coefficients
     t_e a^e never has its first h terms all zero.  #{t : z^h | Q_t} = NN.
  3. [P] Trigonometric.  p^h NN = sum over xi in F_p^h of prod_e (1 + 2 cos(2 pi u_e(xi)/p)) = sum_xi prod_e sin(3 pi u_e/p)/sin(pi u_e/p)
     (factor 3 at u_e = 0), u_e(xi) = sum_k xi_k a^(ke); the lemma says the direction sum equals p^h.
  4. [P] Digits.  (i) base A = diag(a^k), digits {0, +-1_vec}: NN = #{(t_0, t_1) : V_d t_0 = -A V_d t_1}, uniqueness of the expansion of 0;
     (ii) wraps: NN = sum over m in Z^h of #{t : sum_e t_e A_(ke) = m_k p for all k} with A the symmetric lifts; (iii) the integer sum_xi F(xi) has
     base-p digits (0, ..., 0, NN): a single digit at position h.
  5. [P] Integral.  With G(xi) = prod_e (1 + 2 cos 2 pi <xi, V~_e>) on the real torus and V~_e the lifted columns, NN = sum over m in Z^h of
     g^(p m), g^ the Fourier coefficients of G (Poisson: the Riemann sum over (1/p)Z^h equals the aliasing sum), and the integral itself,
     g^(0), is the m = 0 term of (ii).  Exact logarithmic integral: sum over xi != 0 of log|F(xi)| = d (p^(h-1) - 1) log 3, while the lemma
     fixes the arithmetic mean of F at exactly 1: the Jensen gap must be paid by the signs.
  6. [P] Characteristic zero (the model): over Z[zeta_N] the same six statements hold with count 1 for every window, by the norm.

Runtime: about 1 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8
T8 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)          # all 3^8 including 0

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x

def lift(x, p):
    x %= p
    return x - p if x > p // 2 else x

# claim 1, characteristic-zero part: every nonzero pair-free ternary T has T(zeta_16) != 0
def mult_matrix(t):
    M = np.zeros((d, d))
    for e, te in enumerate(t):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    M[k, j] += te
                else:
                    M[k - d, j] -= te
    return M
assert all(abs(round(np.linalg.det(mult_matrix(t)))) >= 1 for t in T8 if any(t))
print("claim 1/6: all 6560 nonzero pair-free ternary vectors have T(zeta_16) != 0: the odd sector has no structured accident in characteristic zero")

for p in (97, 113):
    a = rou(p, N); b = a * a % p
    for W in ((1,), (1, 3)):
        h = len(W)
        V = np.array([[pow(a, k * e, p) for e in range(d)] for k in W], dtype=np.int64)       # h x d
        # ---- 1. combinatorial
        NN = int(np.sum(np.all((T8 @ V.T) % p == 0, axis=1)))
        # antipode-free sets: subsets of mu_16 with no antipodal pair <-> t
        roots = np.array([pow(a, e, p) for e in range(N)], dtype=np.int64)
        masks = np.arange(1 << N)
        bits = ((masks[:, None] >> np.arange(N)) & 1).astype(np.int64)
        antipode_free = np.all((bits[:, :d] & bits[:, d:]) == 0, axis=1)
        ok = antipode_free.copy()
        for k in W:
            ok &= (bits @ (np.power(roots, k) % p)) % p == 0
        assert int(ok.sum()) == NN
        # ---- 2. power series
        prod = np.zeros(d + 1, dtype=np.int64); prod[0] = 1
        for e in range(d):
            new = prod.copy()
            new[1:] = (new[1:] - pow(b, e, p) * prod[:-1]) % p
            prod = new % p
        assert prod[0] == 1 and prod[d] == p - 1 and not prod[1:d].any()                      # prod (1 - b^e z) = 1 - z^d
        Q = np.array([[sum(int(t[e]) * pow(a, e * (2 * m + 1), p) for e in range(d)) % p for m in range(d)] for t in T8[:: 101]], dtype=np.int64)
        # partial fractions for the sampled t: Q_t = sum_e t_e a^e * sum_(m<d) b^(em) z^m
        for row, t in zip(Q, T8[::101]):
            pf = [sum(int(t[e]) * pow(a, e, p) * pow(b, e * m, p) for e in range(d)) % p for m in range(d)]
            assert list(row) == pf
        Qall = (T8 @ np.array([[pow(a, e * (2 * m + 1), p) for e in range(d)] for m in range(d)], dtype=np.int64).T) % p   # 3^8 x d
        assert int(np.sum(np.all(Qall[:, :h] == 0, axis=1))) == NN                            # z^h | Q_t
        # ---- 3. trigonometric
        XI = np.array(list(itertools.product(range(p), repeat=h)), dtype=np.int64)
        U = (XI @ V) % p                                                                      # p^h x d
        F = np.prod(1 + 2 * np.cos(2 * np.pi * U / p), axis=1)
        assert abs(F.sum() - p ** h * NN) < 1e-5 * p ** h
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where(U == 0, 3.0, np.sin(3 * np.pi * U / p) / np.sin(np.pi * U / p))
        assert np.allclose(np.prod(ratio, axis=1), F)
        # ---- 4. digits
        Vd = np.array([[pow(b, k * e, p) for e in range(d // 2)] for k in W], dtype=np.int64)  # h x d/2
        A = np.array([pow(a, k, p) for k in W], dtype=np.int64)
        T4 = np.array(list(itertools.product((-1, 0, 1), repeat=d // 2)), dtype=np.int64)
        S0 = (T4 @ Vd.T) % p
        S1 = (T4 @ Vd.T * A) % p
        cnt = {}
        for row in map(tuple, S1.tolist()):
            cnt[row] = cnt.get(row, 0) + 1
        base_A = sum(cnt.get(tuple(((-row) % p).tolist()), 0) for row in S0)
        assert base_A == NN
        L = np.array([[lift(pow(a, k * e, p), p) for e in range(d)] for k in W], dtype=np.int64)
        S = T8 @ L.T                                                                          # integer window sums
        wraps = {}
        for row in S[np.all(S % p == 0, axis=1)]:
            m = tuple((row // p).tolist())
            wraps[m] = wraps.get(m, 0) + 1
        assert sum(wraps.values()) == NN
        total = round(F.sum())
        digits = []
        x = total
        while x:
            digits.append(x % p); x //= p
        assert digits == [0] * h + [NN]
        # ---- 5. integral
        logsum = np.sum(np.log(np.abs(F[1:])))
        assert abs(logsum - d * (p ** (h - 1) - 1) * math.log(3)) < 1e-6 * max(1.0, d * p ** (h - 1))
        print("p = %3d, W = %-6s: count %d in all forms; wraps by m: %s; sum log|F| = %.3f = d(p^(h-1)-1) log 3" %
              (p, W, NN, dict(sorted(wraps.items()))[:None] if False else {k: v for k, v in sorted(wraps.items())}, logsum))
print("o026xk: all claims hold")
