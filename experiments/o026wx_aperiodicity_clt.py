"""o026wx: aperiodicity, the local limit theorem and the Gaussian/extreme dividing line (notes/CONDITIONAL_THEOREM_20261022.md 9.19).

The count law is the finite Fourier integral of Tao's LLT: #bad + 1 = 3^d p^(-m) sum_theta prod_e g(<theta, w_e>/p), g(u) = (1 + 2cos 2 pi u)/3
the step characteristic function.  Claims:
  1. [P] Moments of the step factor 1 + 2cos: E|.| = 1.4360, E(.)^2 = 3, E|.|^3 = 7.2953, E(.)^4 = 19 = #{(a,b,c,d) in {0,+-1}^4 : a+b = c+d}
     (the fourth moment of the direction functions over directions is the coordinatewise-trivial count, not an LLT).
  2. [D] Lyapunov constant per step c3/3^(3/2) = 1.404; at the prize level 1024 the Lyapunov ratio is 1.404^512 p^(-4) = 2^(-769): in the
     i.i.d. model the direction sum is in the Gaussian domain.  The cap 3^d on a direction function is below the Gaussian scale
     3^(d/2) p^(m/2) iff p^m > 3^d, i.e. exactly in the hard phase; in the easy phase the sum can be extreme-dominated (concentrated
     directions), which is why the easy-phase LLT must control max|phi| (aperiodicity) and the hard phase cannot use it.
  3. [T] S = sum_{theta != 0}(phi - 1) = p^m nbad - 3^d + 1 exactly; at N = 16 the measured |S| is between 0.3 and 0.9 of the Gaussian
     scale in both phases (p = 97, 113, 193 with m = 1; p = 97 with m = 2 where S = 1 - 3^8 exactly).

Runtime: about 3 s.
"""
import itertools, math
import numpy as np

LOG2R = 254.857


def root_of_unity(p, N):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) == p - 1:
            return a


def main():
    th = np.linspace(0, 1, 400_001)[:-1]
    g = 1 + 2 * np.cos(2 * math.pi * th)
    c1, c2, c3, c4 = np.mean(np.abs(g)), np.mean(g ** 2), np.mean(np.abs(g) ** 3), np.mean(g ** 4)
    assert abs(c1 - 1.4360) < 2e-4 and abs(c2 - 3) < 1e-6 and abs(c3 - 7.2953) < 2e-3 and abs(c4 - 19) < 1e-5, (c1, c2, c3, c4)
    assert sum(1 for a, b, c, d in itertools.product((-1, 0, 1), repeat=4) if a + b == c + d) == 19
    lyap = 512 * math.log2(c3 / 3 ** 1.5) - 8 * LOG2R / 2
    assert -775 < lyap < -765, lyap
    gauss_scale, cap = 512 * math.log2(3) / 2 + 4 * LOG2R, 512 * math.log2(3)
    assert cap < gauss_scale
    T = np.array(list(itertools.product((-1, 0, 1), repeat=8)), dtype=np.int64)
    rows = []
    for p, m in ((97, 1), (113, 1), (193, 1), (97, 2)):
        a = root_of_unity(p, 16)
        Wm = np.array([[pow(pow(a, e, p), k, p) for k in range(1, 2 * m, 2)] for e in range(8)], dtype=np.int64)
        nbad = int(np.sum(np.all((T @ Wm) % p == 0, axis=1))) - 1
        Sv = p ** m * nbad - 3 ** 8 + 1
        ratio = abs(Sv) / (81 * p ** (m / 2))
        assert 0.3 < ratio < 0.9, (p, m, ratio)
        if (p, m) == (97, 2):
            assert nbad == 0 and Sv == 1 - 3 ** 8
        rows.append((p, m, nbad, Sv, round(ratio, 3)))
    print("step moments:", round(c1, 4), round(c2, 4), round(c3, 4), round(c4, 4), "; Lyapunov ratio at the prize 2^%d" % round(lyap))
    print("S = p^m nbad - 3^d + 1 and |S|/(3^(d/2) p^(m/2)) at N = 16:", rows)
    print("o026wx: aperiodicity/CLT dictionary constants verified")


if __name__ == "__main__":
    main()
