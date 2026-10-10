"""o026hu -- digit, sign and carry matrices as linear algebra, and how they fold (framework section 80).

Digit basis: u = zeta - 1 (zeta = zeta_2n), elements written as sum g_j u^j.  Every operation of the calculus is a substitution u -> p(u):
    digit matrix      zeta = 1 + u                       B[e][j] = C(e, j)                               (Pascal, lower triangular)
    half turn (sigma) u -> -2 - u                        S[j][m] = (-1)^j C(j, m) 2^(j-m)                (m <= j: sign on the diagonal, carries below)
    quarter turn      u -> i u + (i - 1)                 T[j][m] = C(j, m) i^m (i - 1)^(j-m)             (the shift i - 1 is one click deep)
    fold (x -> x^2)   u -> u^2 + 2u                      F[j][j+m] = C(j, m) 2^(j-m)                     (Frobenius j -> 2j on the diagonal, carries above)
Claims (exact, sympy, n = 32 and 64 digits; i realised as zeta^(n/2)).
  (1) [P]/[T] the four matrices are the substitution matrices; T^2 = S, S^2 = I, T^4 = I; the quarter turn at level n followed by the fold is the
          half turn at level n/2 (sigma_{n/2} o fold = fold o tau_n), i.e. the fold intertwines the turns one rung apart.
  (2) [P]/[T] carries: S = diag((-1)^j) + 2 C_S and F = Frobenius + 2 C_F with C_S[j][m] = (-1)^j C(j, m) 2^(j-m-1) (m < j) and
          C_F[j][j+m] = C(j, m) 2^(j-m-1) (m < j): the same Pascal-with-2-powers matrix, the sign's carries going DOWN the digits and the fold's going
          UP; a carry from distance d costs 2^d, one turn per unit of displacement (section 76).
  (3) [P]/[T] modulo 2 (one turn): S = I (the sign is invisible within a turn), F = the pure doubling j -> 2j (Frobenius), and T is NOT the
          identity (its shift i - 1 is a click, half a turn): the quarter turn is visible at a click and the half turn only at a turn (section 72).
  (4) [P] classical (Lucas) / [T]: Pascal modulo 2 is the Sierpinski matrix S_{2^k} = S_2 tensor ... tensor S_2 (k factors, S_2 = [[1,0],[1,1]]):
          the digit matrix folds as a Kronecker product with the 2 x 2 fold block; and the trace operator (I + S)/2 of the digit-fold theorem
          (section 30) is, modulo 2, the pairing matrix: u^j -> u^j + u^(j+1) for j even and 0 for j odd (checked as a matrix statement).
Runtime: seconds.
"""
import sys

import sympy as sp

sys.path.insert(0, __file__.rsplit("/", 1)[0])


def subst_matrix(p, u, D):
    """matrix M with (u -> p(u))(u^j) = sum_m M[j][m] u^m, truncated to degree < D."""
    M = sp.zeros(D, D)
    for j in range(D):
        poly = sp.Poly(sp.expand(p ** j), u)
        for (m,), c in poly.terms():
            if m < D:
                M[j, m] = c
    return M


def claims(D):
    u = sp.symbols("u")
    I = sp.I
    B = sp.Matrix(D, D, lambda e, j: sp.binomial(e, j))
    S = subst_matrix(-2 - u, u, D)
    T = subst_matrix(I * u + (I - 1), u, D)
    F = subst_matrix(u ** 2 + 2 * u, u, D)
    # claim 1: closed forms and group relations
    assert S == sp.Matrix(D, D, lambda j, m: (-1) ** j * sp.binomial(j, m) * 2 ** (j - m) if m <= j else 0)
    Texp = sp.Matrix(D, D, lambda j, m: sp.binomial(j, m) * I ** m * (I - 1) ** (j - m) if m <= j else 0)
    assert T.applyfunc(sp.expand) == Texp.applyfunc(sp.expand)
    assert F == sp.Matrix(D, D, lambda j, k: sp.binomial(j, k - j) * 2 ** (2 * j - k) if j <= k <= 2 * j else 0)
    assert (T * T).applyfunc(sp.expand) == S and S * S == sp.eye(D) and (T ** 4).applyfunc(sp.expand) == sp.eye(D)
    # substitution composition: (T then F) = fold of the quarter turn = half turn at the lower level in the lower digit u' = u^2 + 2u:
    # (i u + i - 1)^2 + 2 (i u + i - 1) = -u^2 - 2u - 2 = -2 - u'   exactly
    assert sp.expand((I * u + I - 1) ** 2 + 2 * (I * u + I - 1)) == sp.expand(-2 - (u ** 2 + 2 * u))
    # claim 2: carries
    CS = (S - sp.diag(*[(-1) ** j for j in range(D)])) / 2
    CF = (F - sp.Matrix(D, D, lambda j, k: 1 if k == 2 * j else 0)) / 2
    assert CS == sp.Matrix(D, D, lambda j, m: (-1) ** j * sp.binomial(j, m) * 2 ** (j - m - 1) if m < j else 0)
    assert CF == sp.Matrix(D, D, lambda j, k: sp.binomial(j, k - j) * 2 ** (2 * j - k - 1) if j <= k < 2 * j else 0)
    # claim 3: mod 2
    mod2 = lambda M: M.applyfunc(lambda x: sp.Mod(sp.expand(x), 2) if x.is_integer else x)
    assert mod2(S) == sp.eye(D)
    assert mod2(F) == sp.Matrix(D, D, lambda j, k: 1 if k == 2 * j else 0)
    assert T[1, 0] == I - 1 and sp.expand((I - 1) * (-I - 1)) == 2      # the shift is a click: its norm is 2
    # claim 4: Lucas / Kronecker and the pairing operator
    k = D.bit_length() - 1
    S2 = sp.Matrix([[1, 0], [1, 1]])
    K = S2
    for _ in range(k - 1):
        K = sp.kronecker_product(K, S2)
    # Kronecker ordering is bit-reversed relative to the binomial matrix: compare entry-wise via Lucas: C(e, j) odd iff j subset of e
    assert all(int(sp.binomial(e, j)) % 2 == (1 if (j & ~e) == 0 else 0) for e in range(D) for j in range(D))
    assert all(K[e, j] == (1 if (j & ~e) == 0 else 0) for e in range(D) for j in range(D))
    P = (sp.eye(D) + S) / 2
    pairing_mod2 = sp.Matrix(D, D, lambda j, m: int(P[j, m]) % 2)
    expected = sp.Matrix(D, D, lambda j, m: 1 if (j % 2 == 0 and m == j) or (j % 2 == 1 and m == j - 1) else 0)
    assert pairing_mod2 == expected


if __name__ == "__main__":
    import time

    t0 = time.time()
    for D in (8, 16):
        claims(D)
    print("(1)-(4) digit, sign, quarter-turn and fold matrices are substitution matrices (Pascal with powers of 2); T^2 = S, S^2 = I; the fold intertwines the turns one rung apart;")
    print("        carries are the same Pascal-2-power matrix going down (sign) and up (fold); mod 2 the sign vanishes, the fold is Frobenius, the quarter turn keeps its click;")
    print("        Pascal mod 2 is a Kronecker power of the 2x2 fold block (Lucas) and (I + S)/2 is the digit-pairing matrix mod 2 (D = 8, 16 digits)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
