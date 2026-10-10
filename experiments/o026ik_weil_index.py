"""o026ik -- the Weil index on the 2-power clock: the Fourier transform of a chirp swaps the charts and lands on a hole (framework section 95).

On Z/2^m (m >= 2) with e(t) = e^{2 pi i t}, a odd, chi(a) = +1 or -1 as a = 1 or 3 mod 4, the chirp c(x) = e(a x^2 / 2^m) has Fourier transform
F(xi) = sum_x e((a x^2 - x xi) / 2^m) and Gauss sum G(a, 2^m) = F(0).  All statements are classical (Gauss); the section gives a trigonometric
proof and reads them in the fold calculus.
Claims (checked exactly in Z[zeta_{2^m}]).
  (1) [P] the half turn x -> x + 2^(m-1) fixes the chirp and reverses odd harmonics: F(xi) = 0 for xi odd.
  (2) [P] completing the square: F(2 eta) = G(a, 2^m) e(-abar eta^2 / 2^m), abar = a^-1 mod 2^m: a chirp of rate -1/a (tan -> -cot).
  (3) [P] two folds per step: G(a, 2^k) = 2 G(a, 2^(k-2)) for k >= 4 (the odd squares fill the residues 1 mod 8 and their phases cancel around a
          full circle); bottom rungs G(a, 4) = 2(1 + i^a), G(a, 8) = 4 zeta_8^a; hence G(a, 2^m) = 2^(m/2) (1 + i^a) (2/a)^m, i.e.
          sum_x cos(2 pi a x^2 / 2^m) = 2^(m/2) (2/a)^m and sum_x sin(2 pi a x^2 / 2^m) = chi(a) 2^(m/2) (2/a)^m.
  (4) [P] the Weil phase G / |G| = zeta_8^chi(a) (2/a)^m: the hole chosen by chirality times the fold sign per rung; classes 1 and 7 mod 8
          keep their phase, classes 3 and 5 alternate it with the rung; each rung multiplies G by sqrt 2 (2/a), sqrt 2 = 2 cos(pi/4) the hole's
          real coordinate.
Ranges: (1)-(2) for m = 3..8 and odd a mod 2^m; (3)-(4) for m = 3..10 and odd a mod 2^(m+1).
Runtime: about 2 minutes.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def leg2(a):
    return 1 if a % 8 in (1, 7) else -1


def gauss(C, a, M):
    G = [0] * C.n
    for x in range(M):
        G = C.add(G, C.mono((a * x * x) % M))
    return G


if __name__ == "__main__":
    t0 = time.time()
    for m in range(3, 9):
        M = 2 ** m
        C = Cyc(M // 2)
        for a in range(1, M, 2):
            G = gauss(C, a, M)
            abar = pow(a, -1, M)
            for xi in range(M):
                F = [0] * C.n
                for x in range(M):
                    F = C.add(F, C.mono((a * x * x - x * xi) % M))
                if xi % 2:
                    assert F == [0] * C.n, ("claim 1", m, a, xi)
                else:
                    eta = xi // 2
                    assert F == C.mul(G, C.mono((-abar * eta * eta) % M)), ("claim 2", m, a, xi)
    print(f"(1)-(2) m = 3..8: odd frequencies vanish; even frequencies carry G e(-abar eta^2 / 2^m) [{time.time() - t0:.0f} s]")
    phases = {}
    for m in range(3, 11):
        M = 2 ** m
        C = Cyc(M // 2)
        sqrt2 = C.add(C.mono(M // 8), C.mono(-(M // 8)))
        for a in range(1, 2 * M, 2):
            G = gauss(C, a, M)
            pred = C.scal(2 ** (m // 2), C.add(C.mono(0), C.mono((M // 4) * a)))
            if m % 2:
                pred = C.mul(pred, sqrt2)
            assert G == C.scal(leg2(a) ** m, pred), ("claim 3", m, a)
            if m >= 4:
                G2 = [0] * C.n
                for x in range(M // 4):
                    G2 = C.add(G2, C.mono(4 * ((a * x * x) % (M // 4))))
                assert G == C.scal(2, G2), ("claim 3 recursion", m, a)
            chi = 1 if a % 4 == 1 else -1
            phases.setdefault(a % 8, set()).add((m % 2, (chi + (4 if leg2(a) ** m == -1 else 0)) % 8))
    assert phases == {1: {(0, 1), (1, 1)}, 3: {(0, 7), (1, 3)}, 5: {(0, 1), (1, 5)}, 7: {(0, 7), (1, 7)}}, phases
    print("(3) G(a, 2^m) = 2^(m/2) (1 + i^a) (2/a)^m and G(a, 2^m) = 2 G(a, 2^(m-2)), exactly, m = 3..10")
    print("(4) Weil phase zeta_8^k by (a mod 8, rung parity): 1 -> k = 1, 7 -> k = 7 at every rung; 5 -> 1, 5 and 3 -> 7, 3 alternating")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
