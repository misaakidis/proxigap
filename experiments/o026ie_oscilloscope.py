"""o026ie -- the signal-processing dictionary: square wave, Hilbert pair, decimation, aliasing, bit depth, and what an oscilloscope shows
(framework section 89).  Draws notes/figures/oscilloscope_20261010.png.

Claims.
  (1) [P] classical / [T]: the square wave sq(t) = (4/pi) sum_{k odd} sin(k t)/k and the log chart log|tan(t/2)| = -2 sum_{k odd} cos(k t)/k are a
          Hilbert pair: H[sq] = -(2/pi) log|tan(t/2)| (numerically, 2000 odd harmonics, away from the jumps).  The square wave is the sign (the
          chirality digit), its quadrature is the Mercator chart of o026hy, and the analytic signal sq + i H[sq] is (4/pi) artanh-like: the 2-adic
          angle's function.
  (2) [P]/[T]: the certificate's trace G(t) = sum_e c_e e^{i e t} (integer coefficients, frequencies 2 mod 4) is antiperiodic under the quarter turn,
          G(t + pi/2) = -G(t), so an oscilloscope shows a waveform repeating with a sign flip every quarter period; its samples at the grid points
          zeta^a are the Galois conjugates (a odd), the certificates of the rotated configurations, all of the same 2-adic depth.
  (3) [P]/[T]: the fold x -> x^2 is decimation by 2 (the 2n-gon to the n-gon), the two lifts k, k + n of a point are the two frequencies that alias
          under it; the horizon M = log_2 n is the number of decimation stages of the radix-2 FFT; the content of the certificate is the number of
          dead low bits common to all its integer coefficients, and the Lucas order of the odd pattern is the minimum of the support of its
          F_2-Mobius (Reed-Muller, algebraic normal form) transform: the depth is a Walsh-domain quantity, the floor a Fourier-domain one.  Checked
          at level 32 on all five-point configurations (ord = min ANF support).
Runtime: about 30 s.
"""
import itertools
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def claim_1():
    worst = 0
    for i in range(1, 100):
        t = i * math.pi / 100 + 0.004
        H = -(4 / math.pi) * sum(math.cos(k * t) / k for k in range(1, 4000, 2))     # Hilbert transform of the square wave: sin -> -cos
        target = (2 / math.pi) * math.log(abs(math.tan(t / 2)))
        worst = max(worst, abs(H - target))
    assert worst < 5e-2, worst
    return worst


def claim_2():
    C = Cyc(32)
    for ks in ((1, 5, 9, 13, 17), (5, 13, 17, 41, 57), (1, 5, 13, 21, 29, 49, 57)):
        G = C.G(list(ks))
        assert all(G[e] == 0 for e in range(32) if e % 4 != 2)
        trace = lambda t: sum(c * complex(math.cos(e * t), math.sin(e * t)) for e, c in enumerate(G))
        for i in range(0, 64):
            t = i * 2 * math.pi / 64 + 0.01
            assert abs(trace(t + math.pi / 2) + trace(t)) < 1e-6 * (1 + abs(trace(t)))
        v = C.val(G)
        for a in range(1, 64, 2):
            conj = [0] * 32
            for e, c in enumerate(G):
                if c:
                    conj = C.add(conj, C.scal(c, C.mono(a * e)))
            assert C.val(conj) == v


def anf_min(M, n):
    """minimum k with odd number of e in M containing k (bitwise): the Lucas order = min support of the F_2 superset transform."""
    return min(k for k in range(n) if sum(1 for e in M if (k & ~e) == 0) % 2 == 1)


def claim_3():
    n = 32
    C = Cyc(n)
    for ks in itertools.combinations(range(1, 64, 4), 5):
        if len({k % n for k in ks}) < 5:
            continue
        c_e = C.G(list(ks))
        g = 0
        for x in c_e:
            g = math.gcd(g, x)
        c = v2(g)
        M = [e for e in range(n) if (c_e[e] >> c) & 1]
        assert C.val(c_e) == n * c + anf_min(M, n)
        # aliasing: the lifts k and k + n fold to the same point
        for k in ks:
            assert C.mul(C.mono(k), C.mono(k)) == C.mul(C.mono(k + n), C.mono(k + n))


def figure(path):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception:
        return False
    C = Cyc(32)
    fig, axes = plt.subplots(2, 1, figsize=(10.5, 6))
    ts = [i * 2 * math.pi / 1000 for i in range(1001)]
    for ks, col, lab in (((5, 21, 29, 33, 41), "#1f4e79", "five points (5,21,29,33,41): v(G)=116, excess 0"), ((1, 5, 13, 21, 29, 49, 57), "#c0392b", "seven points (1,5,13,21,29,49,57): v(G)=140, excess 16")):
        G = C.G(list(ks))
        norm = max(abs(c) for c in G)
        tr = [sum(c * math.cos(e * t) for e, c in enumerate(G)) / norm for t in ts]
        axes[0].plot(ts, tr, color=col, lw=1.3, label=lab)
    for q in range(1, 4):
        axes[0].axvline(q * math.pi / 2, color="#999", lw=0.6)
    axes[0].set_xlim(0, 2 * math.pi)
    axes[0].set_xticks([q * math.pi / 2 for q in range(5)])
    axes[0].set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
    axes[0].set_title("Oscilloscope: real trace of the certificate, Σ c_e cos(eθ), normalised; sign flips every quarter turn (frequencies 2 mod 4)")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.2)
    # digital view: coefficients in binary, dead low bits
    G = C.G([1, 5, 13, 21, 29, 49, 57])
    es = [e for e in range(32) if e % 4 == 2]
    bits = 24
    img = [[(abs(G[e]) >> b) & 1 for b in range(bits)] for e in es]
    axes[1].imshow(img, aspect="auto", cmap="Greys", interpolation="nearest")
    axes[1].set_yticks(range(len(es)))
    axes[1].set_yticklabels([f"c_{e}" for e in es], fontsize=7)
    axes[1].set_xlabel("bit (LSB at left)")
    axes[1].axvline(2.5, color="#c0392b", lw=1.2)
    axes[1].set_title("Digital view: the 8 nonzero coefficients of the seven-point certificate in binary; the 3 low bits are dead in every one (content 3), order 20")
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    return True


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) H[square wave] = (2/pi) log|tan(t/2)| to {claim_1():.2e}: the log chart is the quadrature of the sign")
    claim_2()
    print("(2) certificate traces are quarter-turn antiperiodic; grid samples are the Galois conjugates, all of the same depth")
    claim_3()
    print("(3) lifts alias under decimation; depth = n * (dead low bits) + min support of the F_2-Mobius transform of the odd pattern (all five-point, level 32)")
    print("figure:", figure(__file__.rsplit("/experiments/", 1)[0] + "/notes/figures/oscilloscope_20261010.png"))
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
