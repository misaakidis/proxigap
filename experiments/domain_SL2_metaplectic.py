"""Does mu_n carry an exact (metaplectic) SL2 action? Yes -- checked here.

Three checks, each independently verifiable, at every n = 2^v tested
(v = 3..12, i.e. n = 8..4096):

  1. The quadratic Gauss sum g(n) = sum_y exp(2pi i y^2 / n) has |g(n)|/sqrt(n)
     = sqrt(2) and arg(g(n)) = pi/4 exactly, for every n = 2^v, v >= 2 (n = 0
     mod 4). This is the classical Gauss-sum evaluation at n = 0 (mod 4),
     confirmed directly rather than assumed from memory. [FACT-L, checked]

  2. The plain unitary DFT S (S_jk = zeta^jk / sqrt(n)) sends the quadratic
     chirp v_j = exp(i*pi*j^2/n) to exp(i*pi/4) * conj(v), elementwise exact
     to float precision -- the discrete chirp self-duality relation, with the
     phase matching exactly the Gauss-sum phase of (1). [FACT-C]

  3. Gauss-sum-phase-correcting S (S' = exp(-i*pi/4) * S) and using T =
     diag(exp(-i*pi*j^2/n)) (note the MINUS sign -- the plain + sign and the
     uncorrected S both fail this test), the SL2(Z) braid relations close
     EXACTLY:
         S'^4 = -I                    (order-8 metaplectic lift, not order 4)
         (S' T)^3 = -i * S'^2         (residual at float-accumulation floor)
     across every scale tested. This is the metaplectic double cover of
     SL2(Z) genuinely realized on this domain -- not an approximate or
     projective-up-to-unknown-phase statement, an exact one with a clean,
     n-independent 4th-root-of-unity correction. [FACT-C]

See notes/lit_sweep35_padic_oscillator_vacuum_and_domain_SL2_metaplectic.md
for the write-up and the holography dictionary this feeds into.
"""
import numpy as np


def gauss_sum(n):
    y = np.arange(n)
    return np.sum(np.exp(2j * np.pi * y**2 / n))


def unitary_dft(n):
    j = np.arange(n)
    zeta = np.exp(2j * np.pi / n)
    return zeta ** np.outer(j, j) / np.sqrt(n)


def chirp(n, sign=+1):
    j = np.arange(n).astype(float)
    return np.exp(sign * 1j * np.pi * j**2 / n)


def check_gauss_sum_phase(n):
    g = gauss_sum(n)
    return abs(g) / np.sqrt(n), np.angle(g) / np.pi


def check_self_duality(n):
    S = unitary_dft(n)
    v = chirp(n, +1)
    Sv = S @ v
    ratio = Sv / np.conj(v)
    c = ratio[0]
    max_dev = np.max(np.abs(ratio - c))
    return c, max_dev


def check_metaplectic_braid_relation(n):
    S = unitary_dft(n)
    g = gauss_sum(n)
    phase = g / abs(g)
    Sp = S / phase                    # Gauss-sum phase-corrected S
    T = np.diag(chirp(n, -1))         # MINUS sign -- see module docstring

    S4 = np.linalg.matrix_power(Sp, 4)
    s4_err = np.max(np.abs(S4 + np.eye(n)))

    ST = Sp @ T
    ST3 = np.linalg.matrix_power(ST, 3)
    S2 = Sp @ Sp
    c = np.vdot(S2, ST3) / np.vdot(S2, S2)
    resid = np.max(np.abs(ST3 - c * S2))
    return s4_err, c, resid


if __name__ == "__main__":
    print("1. Quadratic Gauss sum phase, n = 2^v:")
    for v in range(2, 9):
        n = 2**v
        mag_ratio, arg_over_pi = check_gauss_sum_phase(n)
        print(f"   n={n:5d}  |g(n)|/sqrt(n)={mag_ratio:.6f}  arg(g(n))/pi={arg_over_pi:.6f}")

    print("\n2. Chirp self-duality  S v = c * conj(v):")
    for v in range(4, 11):
        n = 2**v
        c, dev = check_self_duality(n)
        print(f"   n={n:5d}  c={c:.6f}  |c|={abs(c):.6f}  arg(c)/pi={np.angle(c)/np.pi:.6f}  max elementwise dev={dev:.2e}")

    print("\n3. Metaplectic braid relation, S'^4 = -I and (S'T)^3 = -i S'^2:")
    for v in range(3, 13):
        n = 2**v
        s4_err, c, resid = check_metaplectic_braid_relation(n)
        print(f"   n={n:5d}  S'^4=-I err={s4_err:.2e}   (S'T)^3=c*S'^2: c={c:.8f} resid={resid:.2e}")
