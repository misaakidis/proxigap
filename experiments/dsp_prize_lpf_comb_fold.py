#!/usr/bin/env python3
"""DSP-shaped prize story — interactive HTML + optional matplotlib / meters.

Artifacts
  experiments/dsp_prize_lpf_comb_fold.html   ← primary interactive viz
  this script                               ← open it, or --plot / --meters

D = frequency tooth spacing. Crystal support every n/D samples ⇒ DFT teeth
at 0,D,2D,.... Dark when D>q (first tooth below the LPF band).

Not a prize proof — see the HTML fence banner.
"""
from __future__ import annotations

import argparse
import math
import pathlib
import webbrowser

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE / "dsp_prize_lpf_comb_fold.html"


def dft(f: np.ndarray) -> np.ndarray:
    return np.fft.fft(f) / math.sqrt(len(f))


def circular_radius(k: int, n: int) -> int:
    return min(k, n - k)


def passband_energy(F: np.ndarray, q: int) -> float:
    n = len(F)
    e = 0.0
    for k in range(1, n):
        if 1 <= circular_radius(k, n) <= q:
            e += abs(F[k]) ** 2
    return float(e)


def apply_lpf(F: np.ndarray, q: int) -> np.ndarray:
    n = len(F)
    out = np.zeros_like(F)
    for k in range(n):
        r = circular_radius(k, n)
        if k == 0 or r <= q:
            out[k] = F[k]
    return out


def crystal(n: int, D: int) -> np.ndarray:
    """Comb with frequency teeth at multiples of D (requires D | n)."""
    f = np.zeros(n)
    if D <= 0 or n % D != 0:
        return f
    step = n // D
    f[::step] = 1.0
    return f


def gas(n: int, seed: int = 42) -> np.ndarray:
    return np.random.default_rng(seed).standard_normal(n)


def smooth(n: int, deg: int = 3) -> np.ndarray:
    t = np.arange(n)
    return sum(np.cos(2 * math.pi * k * t / n) for k in range(deg + 1))


def fri_fold(f: np.ndarray, gamma: float) -> np.ndarray:
    n = len(f)
    m = n // 2
    a, b = f[:m], f[m:]
    even = 0.5 * (a + b)
    odd = 0.5 * (a - b)
    return even + gamma * odd


def meters(n: int, D: int, q: int) -> None:
    Fc = dft(crystal(n, D))
    Fg = dft(gas(n))
    dark = D > q
    print(f"n={n} D={D} q={q}  dark(D>q)={dark}")
    print(f"  crystal teeth at k ≡ 0 (mod D): "
          f"{[int(k) for k in range(n) if abs(Fc[k]) > 1e-10]}")
    print(f"  crystal passband energy: {passband_energy(Fc, q):.6f}  "
          f"(total {np.sum(np.abs(Fc)**2):.6f})")
    print(f"  gas     passband energy: {passband_energy(Fg, q):.6f}  "
          f"(total {np.sum(np.abs(Fg)**2):.6f})")
    if dark:
        print("  → DARK: teeth in stopband; LPF sees ≈ vacuum (adversary wins the story).")
    else:
        print("  → BRAGG LEAK: a tooth sits in the passband.")


def plot(n: int, D: int, q: int, gamma: float, out: pathlib.Path | None) -> None:
    import matplotlib.pyplot as plt

    modes = [
        ("crystal", crystal(n, D)),
        ("gas", gas(n)),
        ("smooth", smooth(n, min(q, 3))),
    ]
    fig, axes = plt.subplots(len(modes), 3, figsize=(12, 2.6 * len(modes)),
                             constrained_layout=True)
    fig.suptitle(
        f"DSP prize story  n={n} D={D} q={q}  "
        f"{'DARK' if D > q else 'LEAK'} (crystal) · not a proof",
        fontsize=11,
    )

    for row, (name, f0) in enumerate(modes):
        F = dft(f0)
        Fl = apply_lpf(F, q)
        f_lpf = np.fft.ifft(Fl * math.sqrt(n)).real  # undo unitary scale for display

        ax0, ax1, ax2 = axes[row]
        ks = np.arange(n)
        colors = []
        for k in ks:
            r = circular_radius(int(k), n)
            if k == 0:
                colors.append("#888")
            elif 1 <= r <= q:
                colors.append("#4a90d9")
            else:
                colors.append("#dddddd")
        mags = np.abs(F)
        ax0.bar(ks, mags, color=colors, width=0.9, edgecolor="none")
        if name == "crystal":
            teeth = [k for k in range(n) if D > 0 and k % D == 0]
            ax0.scatter(teeth, mags[teeth], c="#27ae60", s=28, zorder=3, label="tooth")
        ax0.set_ylabel("|F̂|")
        ax0.set_title(f"{name} spectrum")
        ax0.set_xlim(-0.5, n - 0.5)

        ax1.bar(ks, np.abs(Fl), color=colors, width=0.9, edgecolor="none")
        ax1.set_title("after LPF")
        ax1.set_xlim(-0.5, n - 0.5)

        ax2.stem(np.arange(n), f0, linefmt="C0-", markerfmt="C0o", basefmt="k-")
        if name == "crystal":
            ff = fri_fold(f0, gamma)
            ax2_twin = ax2.twinx()
            ax2_twin.stem(np.arange(len(ff)), ff, linefmt="C3-", markerfmt="C3s",
                          basefmt=" ")
            ax2_twin.set_ylabel(f"fold γ={gamma:.2f}", color="C3", fontsize=8)
        ax2.set_title("time (crystal: +fold on twin)")
        ax2.set_xlim(-0.5, n - 0.5)

        ep = passband_energy(F, q)
        ax0.text(0.98, 0.92, f"E_pass={ep:.3f}", transform=ax0.transAxes,
                 ha="right", va="top", fontsize=8,
                 bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.8))

    axes[-1, 0].set_xlabel("freq k")
    axes[-1, 1].set_xlabel("freq k")
    axes[-1, 2].set_xlabel("t")

    if out is not None:
        fig.savefig(out, dpi=140)
        print(f"wrote {out}")
    else:
        plt.show()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--meters", action="store_true", help="print numeric meters only")
    ap.add_argument("--plot", action="store_true",
                    help="matplotlib 3×3 panel (needs matplotlib)")
    ap.add_argument("--save", type=pathlib.Path, default=None,
                    help="with --plot, write PNG instead of showing")
    ap.add_argument("--n", type=int, default=32)
    ap.add_argument("--D", type=int, default=8)
    ap.add_argument("--q", type=int, default=3)
    ap.add_argument("--gamma", type=float, default=1.0)
    ap.add_argument("--no-open", action="store_true", help="do not launch browser")
    args = ap.parse_args()

    if args.meters:
        meters(args.n, args.D, args.q)
        return

    if args.plot:
        meters(args.n, args.D, args.q)
        plot(args.n, args.D, args.q, args.gamma, args.save)
        return

    uri = HTML.as_uri()
    print(HTML)
    print(uri)
    print()
    print("Sliders: D (freq tooth spacing), q (LPF cutoff), γ (FRI mix).")
    print("Buttons: crystal / gas / smooth / one FRI fold.")
    print("Watch: D>q → dark; D≤q → Bragg leak.")
    print("Also: python3 experiments/dsp_prize_lpf_comb_fold.py --plot")
    print("      python3 experiments/dsp_prize_lpf_comb_fold.py --meters --D 4 --q 5")
    if not args.no_open:
        webbrowser.open(uri)


if __name__ == "__main__":
    main()
