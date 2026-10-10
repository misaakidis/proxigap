"""o026hk -- the glued tangent-cotangent wave (framework section 70): W(theta) = tan theta where |tan| <= 1 and cot theta where |cot| <= 1.

Claims.
  (1) [P]: W is continuous (tan = cot = +-1 at the holes +-pi/4, +-3pi/4), odd, of period pi, symmetric about pi/4, bounded by 1, with corners of slope
          +-2 at the holes, and antiperiodic under the quarter turn, W(theta + pi/2) = -W(theta): the tau-odd symmetry of the certificate.  Hence its
          Fourier series contains only sin(2 m theta) with m odd, the frequency class 2 mod 4 of the certificate (section 25).
  (2) [P]/[T] (exact integration, m <= 11): the coefficient of sin(2 m theta) is
              w_m = 2 - (4/pi) (L_K + L_{K+1}),  K = (m-1)/2,  L_K = sum_{k=1}^K (-1)^(k-1)/(2k-1)  (the Leibniz partial sums of pi/4 = arctan 1),
          so w_m -> 0 like (-1)^K/(4 K^2) (the corner), and w_m is the deficit of the Gregory-Leibniz series for the arctangent at the gluing point.
  (3) [T]: at the chiral points theta_k = k pi/n, W is a 2-adic unit congruent to +-1 to half a turn (both tan and cot are, section 50), levels 32, 64.
  (4) numerics: the partial Fourier sum to m = 41 reproduces W to within 0.02 on a fine grid (the corner slows convergence to 1/m^2).
The figure notes/figures/fold_wave_20261010.png is drawn by this harness when matplotlib is available.
Runtime: seconds.
"""
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def W(t):
    tn = math.tan(t)
    return tn if abs(tn) <= 1 else 1 / tn


def leibniz(K):
    return sum((-1) ** (k - 1) / (2 * k - 1) for k in range(1, K + 1))


def w_coeff(m):
    if m % 2 == 0:
        return 0.0
    K = (m - 1) // 2
    return 2 - (4 / math.pi) * (leibniz(K) + leibniz(K + 1))


def claim_1():
    for t in [i * math.pi / 1000 for i in range(-2000, 2000)]:
        assert abs(W(t + math.pi / 2) + W(t)) < 1e-9 and abs(W(t + math.pi) - W(t)) < 1e-9 and abs(W(-t) + W(t)) < 1e-9 and abs(W(t)) <= 1 + 1e-12
        assert abs(W(math.pi / 2 - t) - W(t)) < 1e-9
    for h in (math.pi / 4, 3 * math.pi / 4):
        assert abs(math.tan(h) - 1 / math.tan(h)) < 1e-12


def claim_2():
    import sympy as sp
    th = sp.symbols("theta", real=True)
    for m in range(1, 12):
        a = sp.integrate(sp.tan(th) * sp.sin(2 * m * th), (th, 0, sp.pi / 4))
        b = sp.integrate(sp.cot(th) * sp.sin(2 * m * th), (th, sp.pi / 4, sp.pi / 2))
        exact = sp.nsimplify(sp.simplify(4 / sp.pi * (a + b)))
        if m % 2 == 0:
            assert exact == 0, m
        else:
            K = (m - 1) // 2
            L = lambda K: sum(sp.Rational((-1) ** (k - 1), 2 * k - 1) for k in range(1, K + 1))
            assert sp.simplify(exact - (2 - 4 / sp.pi * (L(K) + L(K + 1)))) == 0, m


def claim_3():
    for n in (32, 64):
        C = Cyc(n)
        I = C.mono(n // 2)
        for k in range(1, 2 * n, 4):
            s = C.mul(C.scal(-1, I), C.sub(C.mono(k), C.mono(-k)))   # 2 sin
            c = C.add(C.mono(k), C.mono(-k))                           # 2 cos
            # tan = s/c: s = +-c + deep; check v(s - c) >= n/2 or v(s + c) >= n/2, and the same for cot (symmetric)
            assert max(C.val(C.sub(s, c)), C.val(C.add(s, c))) >= n // 2, (n, k)


def claim_4():
    M = 41
    grid = [i * math.pi / 400 for i in range(-400, 400)]
    worst = max(abs(W(t) - sum(w_coeff(m) * math.sin(2 * m * t) for m in range(1, M + 1, 2))) for t in grid)
    assert worst < 0.02, worst
    return worst


def figure(path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception:
        return False
    xs = [i * math.pi / 800 for i in range(-800, 801)]
    fig, ax = plt.subplots(figsize=(10, 4.2))
    tanv = [math.tan(x) if abs(math.tan(x)) < 3.2 else float("nan") for x in xs]
    cotv = [1 / math.tan(x) if abs(math.tan(x)) > 1 / 3.2 and abs(1 / math.tan(x)) < 3.2 else float("nan") for x in xs]
    ax.plot(xs, tanv, color="#b0b0b0", lw=1, ls="--", label="tan θ")
    ax.plot(xs, cotv, color="#b0b0b0", lw=1, ls=":", label="cot θ")
    ax.plot(xs, [W(x) for x in xs], color="#1f4e79", lw=2.2, label="W: the nearer chart")
    M = 41
    ax.plot(xs, [sum(w_coeff(m) * math.sin(2 * m * x) for m in range(1, M + 1, 2)) for x in xs], color="#c0392b", lw=0.9, label="Fourier sum, m ≤ 41 (frequencies 2 mod 4)")
    for h in (-3, -1, 1, 3):
        ax.axvline(h * math.pi / 4, color="#999", lw=0.6)
    n = 16
    ks = [k for k in range(1, 2 * n, 4)]
    ax.plot([k * math.pi / n for k in ks], [W(k * math.pi / n) for k in ks], "o", color="#e67e22", ms=5, label="chiral points, n = 16")
    ax.set_ylim(-3.2, 3.2)
    ax.set_xlim(-math.pi, math.pi)
    ax.set_xticks([i * math.pi / 4 for i in range(-4, 5)])
    ax.set_xticklabels([f"{i}π/4" if i not in (0,) else "0" for i in range(-4, 5)])
    ax.set_title("Tangent and cotangent glued at the holes: W(θ + π/2) = −W(θ), period π, corners at ±π/4, ±3π/4")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    return True


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) W continuous, odd, period pi, symmetric about pi/4, |W| <= 1, W(theta + pi/2) = -W(theta)")
    claim_2()
    print("(2) w_m = 2 - (4/pi)(L_K + L_{K+1}) for m odd (K = (m-1)/2, Leibniz partial sums), 0 for m even; exact for m <= 11")
    claim_3()
    print("(3) at chiral points W is a unit congruent to +-1 to half a turn, levels 32, 64")
    print(f"(4) Fourier sum to m = 41 within {claim_4():.4f} of W")
    print("figure:", figure(__file__.rsplit("/experiments/", 1)[0] + "/notes/figures/fold_wave_20261010.png"))
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
