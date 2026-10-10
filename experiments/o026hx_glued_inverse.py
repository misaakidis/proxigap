"""o026hx -- the glued wave W, its reciprocal V = 1/W (the farther chart), the overlap band, the two zero zones, and where accidents fall
(framework section 83).  Draws notes/figures/fold_wave_inverse_20261010.png.

Claims.
  (1) [P]/[T] V(theta) := the farther chart (cot where |tan| <= 1, tan where |cot| <= 1) satisfies V = 1/W exactly; W lives in the band |y| <= 1 and V
          outside it, the two touching at the holes +-1 (the corners); W and V share the symmetries of the hole square: odd, antiperiodic under
          the quarter turn, symmetric about pi/4 (the dihedral group of the square with vertices at the eighth roots of unity).  The overlap
          band |y| <= 1 is where both charts are drawn (one on each tooth); the zone in between the teeth, |y| > 1, is the reciprocal chart.
  (2) [T] zones of the fold-plane angle phi (tan phi = D/T): W(phi) = (deeper leg)/(shallower leg) has depth |v(T) - v(D)| = 4 * odd >= 4, so phi is
          never in the corner zone (|W| = 1 within a click); it is in the cot-zero zone (W = cot phi = T/D small: the accident side, T the deep leg)
          or in the tan-zero zone (W = tan phi = D/T small: the anti-accident side, D the deep leg).  Level 64, 200 random configurations each for
          N = 5, 7: five points always on the accident side; seven points 164 accident side, 36 anti-accident side (the no-tie configurations).
  (3) [P] the quarter turn phi -> phi + pi/2 maps W to -W and exchanges the two zero zones: it swaps certificate and anti-certificate (the two
          legs, sections 54-55, secant and cosecant), so the accident and the anti-accident are the same phenomenon a quarter turn apart,
          and the parity law says the fold-plane angle sits one K-digit into one of them, never at the corner between.
Runtime: seconds.
"""
import itertools
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026hk_fold_wave import W  # noqa: E402


def V(t):
    tn = math.tan(t)
    if tn == 0:
        return float("inf")
    return 1 / tn if abs(tn) <= 1 else tn


def claim_1():
    for i in range(-3000, 3000):
        t = i * math.pi / 1500 + 1e-7
        assert abs(W(t) * V(t) - 1) < 1e-9 and abs(W(t)) <= 1 + 1e-12 and abs(V(t)) >= 1 - 1e-12
        for f in (W, V):
            tol = 1e-7 * (1 + abs(f(t)))
            assert abs(f(-t) + f(t)) < tol and abs(f(t + math.pi / 2) + f(t)) < tol and abs(f(math.pi / 2 - t) - f(t)) < tol, (f.__name__, t)


def claim_2():
    out = {}
    n = 64
    C = Cyc(n)
    d = C.mono(4)
    rng = random.Random(83)
    for N in (5, 7):
        acc = anti = 0
        done = 0
        while done < 200:
            ks = sorted(rng.sample(range(1, 128, 4), N))
            if len({k % n for k in ks}) < N:
                continue
            done += 1
            q1, q2 = pell_coords(C, ks)
            q2t = C.add(q2, C.scal(N - 1, q1))
            A1, B1 = channels(C, q1)
            A2, B2 = channels(C, q2t)
            T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
            D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
            gap = C.val(T) - C.val(D)
            assert gap % 4 == 0 and (abs(gap) // 4) % 2 == 1, (ks, gap)
            if gap > 0:
                acc += 1
            else:
                anti += 1
        out[N] = (acc, anti)
    assert out[5] == (200, 0) and out[7][1] > 0
    return out


def figure(path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception:
        return False
    xs = [i * math.pi / 800 for i in range(-800, 801)]
    fig, ax = plt.subplots(figsize=(10.5, 5))
    ax.axhspan(-1, 1, color="#eef3f8", zorder=0)
    ax.plot(xs, [W(x) for x in xs], color="#1f4e79", lw=2.2, label="W = nearer chart (|W| ≤ 1): tan near the axes 0, π, cot near ±π/2")
    vv = [V(x) if abs(V(x)) < 3.3 else float("nan") for x in xs]
    ax.plot(xs, vv, color="#c0392b", lw=1.6, label="V = 1/W = farther chart (|V| ≥ 1), poles at the axes")
    for h in (-3, -1, 1, 3):
        ax.axvline(h * math.pi / 4, color="#999", lw=0.6)
        ax.plot([h * math.pi / 4], [math.copysign(1, math.tan(h * math.pi / 4))], "ks", ms=5)
    for a, lab in ((0, "anti-accident zone\n(tan = 0: D deep)"), (math.pi / 2, "accident zone\n(cot = 0: T deep)"), (-math.pi / 2, "accident zone"), (math.pi, "anti-accident zone"), (-math.pi, "anti-accident zone")):
        ax.axvline(a, color="#e67e22", lw=0.8, ls="--")
        if abs(a) <= math.pi / 2:
            ax.text(a, -2.9, lab, ha="center", fontsize=8, color="#b35400")
    n = 16
    ks = [k for k in range(1, 2 * n, 4)]
    ax.plot([k * math.pi / n for k in ks], [W(k * math.pi / n) for k in ks], "o", color="#27ae60", ms=5, label="chiral points, n = 16 (archimedean; 2-adically one click from the corners)")
    ax.set_ylim(-3.3, 3.3)
    ax.set_xlim(-math.pi, math.pi)
    ax.set_xticks([i * math.pi / 4 for i in range(-4, 5)])
    ax.set_xticklabels(["−π", "−3π/4", "−π/2", "−π/4", "0", "π/4", "π/2", "3π/4", "π"])
    ax.set_title("Nearer chart W and farther chart V = 1/W: band |y| ≤ 1, corners (holes), zero zones (accidents)")
    ax.legend(loc="upper left", fontsize=7.5)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    return True


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) V = 1/W exactly; W in the band, V outside, touching at the corners; both carry the dihedral symmetry of the hole square")
    print(f"(2) fold-plane angles at level 64 (accident side, anti-accident side): {claim_2()}; depth of W(phi) is 4 * odd, never at a corner")
    print("figure:", figure(__file__.rsplit("/experiments/", 1)[0] + "/notes/figures/fold_wave_inverse_20261010.png"))
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
