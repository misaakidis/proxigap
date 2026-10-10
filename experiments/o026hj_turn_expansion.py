"""o026hj -- towards R: the folded Pell polynomial is a norm, the imaginary alphabet is eta - 2/x exactly, the certificate is a finite Taylor series
in turns, and symmetric functions fold by Frobenius (framework section 69).

Claims.
  (1) [P]/[T] norm structure: with P(Y) = prod(Y - eta_i) and eta'_i = eta_i^2 - 2 the fold, P'(Z^2 - 2) = (-1)^N P(Z) P(-Z) as polynomials in Z (random Z in
          Z[zeta]), so the fold's Pell factor at the hole sqrt2 is minus the product of the original Pell factors at the next-finer holes
          +-2cos(pi/8): P'(sqrt2) = -P(c_1) P(-c_1), c_1 = zeta_16 + zeta_16^-1 (N = 5, level 64).
  (2) [P]/[T] xi_i = eta_i - 2/x_i exactly, so for any polynomial Q in the alphabet, Q(xi) = sum_k (-2)^k D^[k] Q(eta) with D = sum_i x_i^-1 d/d eta_i and
          D^[k] = D^k/k! the Hasse derivatives: a finite sum in which the k-th term is about k turns deep (measured: the k-th term of the (-2)-series
          Q_1^-(xi), Q_2^-(xi) is at least k half-turns deeper than the zeroth, typically one turn per order, at levels 32 and 64).  The certificate is therefore an exact finite turn expansion
          G = i (-1)^((N-1)/2) sum_k (-2)^k [ Q~2(eta) D^[k] Q_1^-(eta) - D^[k] Q~2^-(eta) Q_1(eta) ], and to first order
          G = 2 i (-1)^((N-1)/2) [ Q_1 D Q_2 - Q_2 D Q_1 + (N-1) Q_1^2 ]  (mod 4):
          the first turn of the certificate is the Wronskian of the two Pell coordinates along D plus the shear (checked: v(G - that) >= 2n).
  (3) [P]/[T] Frobenius folds: for every integer polynomial f in the alphabet, f(eta)^2 = f(eta') (mod 2) since eta_i^2 = eta'_i + 2, and x^-2 is the
          x^-1 of the fold; checked for e_m, F_j, K_m at levels 32, 64.  Hence the coarse Witt congruence H(x)^2 = c H(x^2) (mod 2) for H = G/2 is
          automatic, while the fine congruence of o026hi (relative depth >= n/2) is not explained by Frobenius alone: that is what R measures.
Runtime: seconds.
"""
import itertools
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gz_pell_determinant import esym  # noqa: E402


def P_at(C, etas, Y):
    v = C.mono(0)
    for e in etas:
        v = C.mul(v, C.sub(Y, e))
    return v


def pell_from_e(C, e, N, two):
    F = lambda j: C.sub(C.mul(e[1], e[j - 1]), e[j])
    K = lambda m: C.sub(C.mul(e[3], e[m]), C.mul(e[2], e[m + 1]))
    Q1, Q2 = [0] * C.n, [0] * C.n
    for j in range(1, N + 1, 2):
        Q1 = C.add(Q1, C.scal(two ** ((N - j) // 2), F(j)))
    for m in range(0, N, 2):
        Q2 = C.add(Q2, C.scal(two ** ((N - 1 - m) // 2), K(m)))
    return Q1, Q2


def taylor_terms(C, eta, xinv, N, two, kmax):
    """k-th order terms of Q^-(eta - 2 s x^-1) in s, by exact interpolation; returns ([Q1 terms], [Q2 terms])."""
    vals = []
    for s in range(kmax + 1):
        alpha = [C.sub(h, C.scal(2 * s, xv)) for h, xv in zip(eta, xinv)]
        vals.append(pell_from_e(C, esym(C, alpha), N, two))
    M = [[Fraction(s ** k) for k in range(kmax + 1)] for s in range(kmax + 1)]
    A = [row[:] + [Fraction(int(i == j)) for j in range(kmax + 1)] for i, row in enumerate(M)]
    for c in range(kmax + 1):
        p = next(r for r in range(c, kmax + 1) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        inv = 1 / A[c][c]
        A[c] = [x * inv for x in A[c]]
        for r in range(kmax + 1):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    Minv = [row[kmax + 1:] for row in A]
    out = []
    for which in (0, 1):
        terms = []
        for k in range(kmax + 1):
            t = [sum(Minv[k][s] * vals[s][which][e] for s in range(kmax + 1)) for e in range(C.n)]
            assert all(f.denominator == 1 for f in t)
            terms.append([int(f) for f in t])
        out.append(terms)
    return out


def claim_1(C, ks, rng):
    n = C.n
    etas = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    etasf = [C.sub(C.mul(e, e), C.scal(2, C.mono(0))) for e in etas]
    for _ in range(3):
        Z = [rng.randint(-3, 3) for _ in range(n)]
        assert P_at(C, etasf, C.sub(C.mul(Z, Z), C.scal(2, C.mono(0)))) == C.scal((-1) ** len(ks), C.mul(P_at(C, etas, Z), P_at(C, etas, C.scal(-1, Z))))
    s2 = C.add(C.mono(n // 4), C.mono(-n // 4))
    c1 = C.add(C.mono(n // 8), C.mono(-n // 8))
    assert P_at(C, etasf, s2) == C.scal((-1) ** len(ks), C.mul(P_at(C, etas, c1), P_at(C, etas, C.scal(-1, c1))))


def claims_23(C, ks):
    n, N = C.n, len(ks)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    xinv = [C.mono(-k) for k in ks]
    assert all(C.sub(h, C.scal(2, xv)) == x for h, xv, x in zip(eta, xinv, xi))
    tm = taylor_terms(C, eta, xinv, N, -2, N)
    for which in (0, 1):
        d = [C.val(t) for t in tm[which]]
        assert all(d[k] >= d[0] + k * (n // 2) for k in range(len(d))), (ks, d)
        # the full sum reproduces Q^-(xi)
        total = [0] * n
        for t in tm[which]:
            total = C.add(total, t)
        assert total == pell_from_e(C, esym(C, xi), N, -2)[which]
    G = C.G(list(ks))
    e = esym(C, eta)
    Q1, Q2 = pell_from_e(C, e, N, 2)
    DQ1 = [x // -2 for x in tm[0][1]]
    DQ2 = [x // -2 for x in tm[1][1]]
    W = C.add(C.sub(C.mul(Q1, DQ2), C.mul(Q2, DQ1)), C.scal(N - 1, C.mul(Q1, Q1)))
    cand = C.scal(2 * (-1) ** ((N - 1) // 2), C.mul(C.mono(n // 2), W))
    assert C.val(C.sub(G, cand)) >= 2 * n, ("mod 4 formula", ks, C.val(C.sub(G, cand)))
    # Frobenius: f(eta)^2 = f(eta') mod 2
    etaf = [C.sub(C.mul(h, h), C.scal(2, C.mono(0))) for h in eta]
    ef = esym(C, etaf)
    for m in range(1, N + 1):
        assert all(x % 2 == 0 for x in C.sub(C.mul(e[m], e[m]), ef[m])), ("Frobenius e", m)
    Q1f, Q2f = pell_from_e(C, ef, N, 2)
    for a, b in ((Q1, Q1f), (Q2, Q2f)):
        assert all(x % 2 == 0 for x in C.sub(C.mul(a, a), b)), "Frobenius Q"


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(69)
    C64 = Cyc(64)
    claim_1(C64, [5, 45, 49, 65, 121], rng)
    claim_1(C64, [1, 9, 29, 37, 53, 109, 113], rng)
    print("(1) P'(Z^2 - 2) = (-1)^N P(Z) P(-Z); P'(sqrt2) = (-1)^N P(c_1) P(-c_1) at level 64")
    cnt = 0
    for n, N, reps in ((32, 5, 4), (64, 7, 4)):
        C = Cyc(n)
        done = 0
        while done < reps:
            ks = sorted(rng.sample(range(1, 2 * n, 4), N))
            if len({k % n for k in ks}) < N:
                continue
            claims_23(C, ks)
            done += 1
            cnt += 1
    print(f"(2)-(3) xi = eta - 2/x; Taylor terms one turn apart and summing exactly; G = 2i(-1)^((N-1)/2)[Q1 D Q2 - Q2 D Q1 + (N-1) Q1^2] mod 4; Frobenius f(eta)^2 = f(eta') mod 2: {cnt} configurations")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
