#!/usr/bin/env python3
r"""Menu §2: Iwaniec–Sarnak / structured weights on F_p^* dilations of P.

Flat baseline (c_k=1): L2 ratio =1, peak cancels, but implied max|P| proxy stays at
√(n log p) EV scale.  This script tests whether structured c_k beat flat on the
log-removal proxy metrics.

Weights (k = 0..L-1, dilate by g^k):
  flat     c_k = 1
  fejer    c_k = (1 - k/L)_+
  fejer2   c_k = (1 - k/L)_+^2
  char_r   c_k = exp(2πi r k / (p-1))   (non-principal; r chosen ≠ 0 mod n-block)

Metrics (exclude principal (0,0)):
  l2_ratio  = 𝔼|A|² / (‖c‖₂² 𝔼|P|²)
  peak      = max|A| / (‖c‖₁ max|P|)
  proxy     = max|A| / (‖c‖₁ √(n log p))   — implied max|P| if peak doesn't cancel
  amp_ev    = max|A| / √(‖c‖₂² n log p)    — amplified EV scale

See notes/c1_amplifier_maxP.md §5.
"""
from __future__ import annotations

import math
import sys
import time
from dataclasses import dataclass

import numpy as np
import sympy


def gmat(p: int, n: int):
    g = int(sympy.primitive_root(p))
    zeta = pow(g, (p - 1) // n, p)
    mu = np.array([pow(zeta, k, p) for k in range(n)], dtype=np.int64)
    t = np.arange(p)
    M = np.exp(2j * np.pi * (np.outer(t, mu) % p) / p)
    a2 = (mu * mu) % p
    Ph = np.exp(2j * np.pi * (np.outer(a2, t) % p) / p)
    return M @ Ph, g


def dilate(P: np.ndarray, p: int, lam: int) -> np.ndarray:
    lam2 = (lam * lam) % p
    ts = (lam * np.arange(p)) % p
    us = (lam2 * np.arange(p)) % p
    return P[np.ix_(ts, us)]


@dataclass(frozen=True)
class Weights:
    name: str
    c: np.ndarray  # complex, length L

    @property
    def L(self) -> int:
        return len(self.c)

    @property
    def l1(self) -> float:
        return float(np.sum(np.abs(self.c)))

    @property
    def l2sq(self) -> float:
        return float(np.sum(np.abs(self.c) ** 2))


def make_weights(name: str, L: int, p: int, n: int) -> Weights:
    k = np.arange(L, dtype=np.float64)
    if name == "flat":
        c = np.ones(L, dtype=np.complex128)
    elif name == "fejer":
        c = np.maximum(1.0 - k / L, 0.0).astype(np.complex128)
    elif name == "fejer2":
        w = np.maximum(1.0 - k / L, 0.0)
        c = (w * w).astype(np.complex128)
    elif name.startswith("char_"):
        r = int(name.split("_")[1])
        c = np.exp(2j * np.pi * r * k / (p - 1))
    else:
        raise ValueError(name)
    return Weights(name, c)


def amplify(P: np.ndarray, p: int, g: int, w: Weights) -> np.ndarray:
    A = np.zeros_like(P)
    for k, ck in enumerate(w.c):
        if ck == 0:
            continue
        A += ck * dilate(P, p, pow(g, k, p))
    return A


def cell_metrics(n: int, p: int, L: int, schemes: list[str]) -> list[dict]:
    P, g = gmat(p, n)
    absP = np.abs(P)
    absP0 = absP.copy()
    absP0[0, 0] = 0
    mP = float(absP0.max())
    meanP2 = float((absP ** 2).mean())
    ev = mP / math.sqrt(n * math.log(p))

    rows = []
    for scheme in schemes:
        w = make_weights(scheme, L, p, n)
        A = amplify(P, p, g, w)
        absA = np.abs(A)
        absA0 = absA.copy()
        absA0[0, 0] = 0
        meanA2 = float((absA ** 2).mean())
        mA = float(absA0.max())
        l2_ratio = meanA2 / (w.l2sq * meanP2) if meanP2 else float("nan")
        peak = mA / (w.l1 * mP) if mP else float("nan")
        proxy = mA / (w.l1 * math.sqrt(n * math.log(p)))
        amp_ev = mA / math.sqrt(w.l2sq * n * math.log(p))
        rows.append(
            dict(
                n=n,
                p=p,
                L=L,
                scheme=scheme,
                ev=ev,
                l2_ratio=l2_ratio,
                peak=peak,
                proxy=proxy,
                amp_ev=amp_ev,
                l1=w.l1,
                l2sq=w.l2sq,
            )
        )
    return rows


def main() -> None:
    # n²-neighbourhood + Conj-window cells (p ≍ 4^v, n = 2^v)
    cells = [
        (16, 257),   # p = n²+1
        (16, 337),   # p ≍ n²
        (16, 577),   # larger in window
        (32, 1153),  # p ≍ n²
        (32, 1217),  # p ≍ n²
    ]
    L_vals = [8, 16]
    base_schemes = ["flat", "fejer", "fejer2"]

    print("=== IS / structured F_p^* amplifier for max|P| ===")
    hdr = (
        f"{'n':>4} {'p':>6} {'L':>4} {'scheme':>8} {'ev':>6} "
        f"{'l2':>6} {'peak':>7} {'proxy':>7} {'amp_ev':>7} {'Δproxy':>7}"
    )
    print(hdr)
    print("-" * len(hdr))

    t0 = time.time()
    all_rows: list[dict] = []
    for n, p in cells:
        # non-principal character: r=1 (generic); also r = (p-1)//(2n) ~ half-period mod n-block
        index = (p - 1) // n
        r_alt = max(1, index // 2)
        schemes = base_schemes + ["char_1", f"char_{r_alt}"]
        for L in L_vals:
            if L > p - 1:
                continue
            rows = cell_metrics(n, p, L, schemes)
            flat_proxy = next(r["proxy"] for r in rows if r["scheme"] == "flat")
            for r in rows:
                r["dproxy"] = r["proxy"] - flat_proxy
                all_rows.append(r)
                print(
                    f"{r['n']:4d} {r['p']:6d} {r['L']:4d} {r['scheme']:>8} "
                    f"{r['ev']:6.3f} {r['l2_ratio']:6.3f} {r['peak']:7.3f} "
                    f"{r['proxy']:7.3f} {r['amp_ev']:7.3f} {r['dproxy']:+7.3f}"
                )
            print()

    elapsed = time.time() - t0
    print(f"elapsed {elapsed:.1f}s")
    print("\nInterpretation:")
    print("  ev = max|P|/√(n log p)  (~1.3 emp EV scale)")
    print("  l2 ≈ 1: Parseval / incoherent dilates (structured weights may dip below)")
    print("  peak = max|A|/(‖c‖₁ max|P|);  proxy = max|A|/(‖c‖₁√(n log p))")
    print("  Δproxy < 0 means structured weight beats flat on log-removal proxy")
    print("  amp_ev = max|A|/√(‖c‖₂² n log p) — amplified EV benchmark")

    # summary: best scheme per cell vs flat
    print("\n=== Summary: best proxy per (n,p,L) vs flat ===")
    for n, p in cells:
        for L in L_vals:
            sub = [r for r in all_rows if r["n"] == n and r["p"] == p and r["L"] == L]
            if not sub:
                continue
            flat = next(r for r in sub if r["scheme"] == "flat")
            best = min(sub, key=lambda r: r["proxy"])
            win = best["proxy"] < flat["proxy"] - 1e-6
            print(
                f"n={n} p={p} L={L}: flat proxy={flat['proxy']:.3f}, "
                f"best={best['scheme']} proxy={best['proxy']:.3f} "
                f"({'WIN' if win else 'no win'})"
            )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
