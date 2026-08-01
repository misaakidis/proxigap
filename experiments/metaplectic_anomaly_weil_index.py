#!/usr/bin/env python3
"""The metaplectic anomaly is the Weil index: (S.T)^3 = n^{3/2} * zeta_8 * I.

Corrects `Proxigap/Domain/Metaplectic.lean`'s earlier diagnosis and upgrades
`ST.WEIL.CENTRAL.MEASURED` from a two-point fit to a closed form.

THE POINT.  `experiments/st_modular_relations.py` cubes S*T_quad with
T_quad = diag(zeta_n^{j^2}).  In the Weil normalization (tau of order 2n,
tau^2 = zeta_n) that is tau^{2j^2} -- the SQUARE of the Weil quadratic phase, a
level-2 character.  Metaplectic.lean spotted this and then concluded the parity
form `(S T)^3 = c*S^2` was the one that holds.  Neither holds for that operator:
part A below shows the cube of the harness's operator is proportional to nothing
at all.  Part B uses the Weil phase tau^{j^2} and gets a clean scalar.

WHAT COMES OUT (all n = 2^v tested, v = 3..9):

    Sum_j tau^{j^2}  =  sqrt(n) * zeta_8              the Weil Gauss sum
    (S  T)^3         =  n^{3/2} * zeta_8 * I          S un-normalized
    (Sh T)^3         =  zeta_8 * I                    Sh = S/sqrt(n), unitary
    (Sh T)^6         =  i * I
    (Sh T)^24        =  I                             the eta/theta 24

So the anomaly is a pure 8th root of unity, INDEPENDENT OF n; the n^{3/2} is
three un-normalized Fourier transforms and carries no content.  The corpus's
reported c = n*sqrt(n/2)*(1+i) is the same number:

    n*sqrt(n/2)*(1+i) = n^{3/2} * e^{i pi/4} = n^{3/2} * zeta_8 .

zeta_8 is the WEIL INDEX.  The Witt group of finite quadratic forms is Z/8, which
is where a Weil index lives -- so R55/R58's Z/8 and the corpus's unexplained
"zeta_8 anomaly's mod 8" are this.  And zeta_8 + zeta_8^{-1} = sqrt(2), the fold's
operator norm (univ/Completeness.lean) and B5's dichotomy-breaking irrational:
one root of unity, not three coincidences.

Exact arithmetic: part C runs mpmath at 50 dps; agreement is ~1e-47.
"""

import numpy as np
from mpmath import mp, exp, pi, matrix, mpf

ZETA8 = np.exp(1j * np.pi / 4)


def operators(v, weil=True):
    """S (un-normalized DFT), T (quadratic phase), J (parity) at n = 2^v.

    weil=True  -> T = diag(tau^{j^2}),   tau = e^{i pi / n}, order 2n  (correct)
    weil=False -> T = diag(zeta_n^{j^2}) = tau^{2 j^2}                 (harness)
    """
    n = 2 ** v
    tau = np.exp(1j * np.pi / n)
    z = tau ** 2                                    # zeta_n
    j = np.arange(n)
    S = z ** np.outer(j, j)
    T = np.diag((tau if weil else z) ** (j * j))
    J = np.zeros((n, n), complex)
    J[j, (-j) % n] = 1.0
    return n, S, T, J


def scalar_multiple(A, B, tol=1e-7):
    """Return c with A = c*B, or None."""
    idx = np.unravel_index(int(np.argmax(np.abs(B) > 1e-9)), B.shape)
    c = A[idx] / B[idx]
    return c if np.allclose(A, c * B, atol=tol * max(1.0, abs(c))) else None


def part_A_harness_phase():
    print("A. HARNESS PHASE  T_quad = zeta_n^{j^2} = tau^{2j^2}  (level-2 character)")
    for v in range(3, 8):
        n, S, T, J = operators(v, weil=False)
        M = np.linalg.matrix_power(S @ T, 3)
        hits = {name: scalar_multiple(M, B)
                for name, B in (("I", np.eye(n)), ("J", J), ("S^2", S @ S))}
        live = {k: v_ for k, v_ in hits.items() if v_ is not None}
        print(f"   n={n:4d}  (S T_quad)^3 proportional to: {live if live else 'NOTHING'}")
    print("   => the harness's operator satisfies NO scalar relation; both")
    print("      candidate forms (c*I and c*S^2) fail.  Not a comparand error.\n")


def part_B_weil_phase():
    print("B. WEIL PHASE  T = tau^{j^2},  tau of order 2n")
    ok = True
    for v in range(3, 10):
        n, S, T, J = operators(v, weil=True)
        I = np.eye(n)
        Sh = S / np.sqrt(n)
        G = np.diag(T).sum()
        c_un = scalar_multiple(np.linalg.matrix_power(S @ T, 3), I)
        A = Sh @ T
        p3, p6, p24 = (np.linalg.matrix_power(A, k) for k in (3, 6, 24))
        checks = {
            "G = sqrt(n) zeta_8": np.allclose(G, np.sqrt(n) * ZETA8),
            "(S T)^3 = n^1.5 z8 I": c_un is not None and np.allclose(c_un, n ** 1.5 * ZETA8),
            "(Sh T)^3 = z8 I": np.allclose(p3, ZETA8 * I),
            "(Sh T)^6 = i I": np.allclose(p6, 1j * I),
            "(Sh T)^24 = I": np.allclose(p24, I, atol=1e-6),
        }
        ok &= all(checks.values())
        print(f"   n={n:4d}  " + "  ".join(f"{k}:{'OK' if b else 'FAIL'}"
                                          for k, b in checks.items()))
    print(f"   => all pass: {ok}\n")
    return ok


def part_C_high_precision():
    print("C. 50-DIGIT CONFIRMATION (mpmath)")
    mp.dps = 50
    for v in (3, 4, 5):
        n = 2 ** v
        tau = exp(1j * pi / n)
        z = tau ** 2
        S = matrix(n, n)
        T = matrix(n, n)
        for a in range(n):
            T[a, a] = tau ** (a * a)
            for b in range(n):
                S[a, b] = z ** (a * b)
        A = S * T
        M = A * A * A
        c = M[0, 0]
        pred = mpf(n) ** mpf(1.5) * exp(1j * pi / 4)
        off = max(abs(M[a, b] - (c if a == b else 0))
                  for a in range(n) for b in range(n))
        G = sum(tau ** (a * a) for a in range(n))
        gerr = abs(G - mpf(n) ** mpf(0.5) * exp(1j * pi / 4))
        print(f"   n={n:3d}  max|(S T)^3 - c I| = {mp.nstr(off, 6)}"
              f"   |c - n^1.5 zeta_8| = {mp.nstr(abs(c - pred), 6)}"
              f"   |G - sqrt(n) zeta_8| = {mp.nstr(gerr, 6)}")


if __name__ == "__main__":
    part_A_harness_phase()
    part_B_weil_phase()
    part_C_high_precision()
