#!/usr/bin/env python3
"""Angular Hilbert-space physicality — where energy→unitary evolution lives.

THESIS (user + handoff §1): radial fold is phase-free / classical-divisible;
physicality and quantum content sit on the ANGULAR axis — one Hilbert space
per level ℂ[μ_n], with unitary shift B, DFT, band projectors, metaplectic
phases. Glauber Q is an added classical layer on configuration space; it is
not this Hilbert space.

BANKED anchors:
  * ANGULAR.MOMENTUM.THM — mode r is the rotation number; B χ_r = ζ^{-r} χ_r
  * FOLD.IS.CLASSICAL… — indivisibility / rank obstruction is metaplectic
  * CRYSTAL.IS.A.FREQUENCY.COMB… — dark = band below first tooth
  * EXPERIMENTAL.CONTACT… — Gauss sums / Talbot already measured on this dual

THIS SCRIPT makes the angular package literal and contrasts it with Glauber:

  A1  Hilbert space H_n = ℂ^n with unitary translation B and DFT F.
  A2  Momentum N (N χ_r = r χ_r) generates B: B = exp(-2πi N / n).
      THIS is energy-/charge-generated UNITARY evolution on the angular axis.
  A3  Band projector P_q = Σ_{0<|r|≤q} |χ_r⟩⟨χ_r| is the observer.
      Crystal combs are exactly ker(P_q) among σ-invariant 0/1 indicators
      when first tooth > q (diffraction darkness).
  A4  Quadratic phase T_quad (Weil) lives on H_n; (F T)^3 ∝ ζ_8 I (anomaly).
  A5  Fold maps H_n → H_{n/2} as a co-isometry — leaves the angular Hilbert
      space. Physical continuous-time quantum evolution does not.

Stdlib only. Run: python3 experiments/angular_hilbert_physicality.py
"""
from __future__ import annotations

import cmath
import itertools
import math
import random


def dft_matrix_apply(f):
    n = len(f)
    out = [0j] * n
    for r in range(n):
        s = 0j
        for x, fx in enumerate(f):
            s += fx * cmath.exp(-2j * math.pi * r * x / n)
        out[r] = s
    return out


def idft(fh):
    n = len(fh)
    out = [0j] * n
    for x in range(n):
        s = 0j
        for r, c in enumerate(fh):
            s += c * cmath.exp(2j * math.pi * r * x / n)
        out[x] = s / n
    return out


def shift_B(f):
    """(Bf)(x) = f(x-1)."""
    n = len(f)
    return [f[(x - 1) % n] for x in range(n)]


def apply_exp_momentum(f, t: float):
    """U(t) = exp(-2πi N t / n) in Fourier: multiply χ_r by exp(-2πi r t / n)."""
    n = len(f)
    fh = dft_matrix_apply(f)
    gh = [fh[r] * cmath.exp(-2j * math.pi * r * t / n) for r in range(n)]
    return idft(gh)


def chi(r, n):
    return [cmath.exp(2j * math.pi * r * x / n) for x in range(n)]


def band_energy_indicator(c_set, n, q):
    """H_band of 0/1 indicator via Dirichlet kernel on autocorrelation."""
    A = [0] * n
    for k in range(n):
        A[k] = sum(1 for x in c_set if ((x + k) % n) in c_set)
    s = 0.0
    for k in range(n):
        th = 2 * math.pi * k / n
        Dk = float(q) if k == 0 else sum(math.cos(r * th) for r in range(1, q + 1))
        s += A[k] * Dk
    return s


def is_coset_union(c, n, d):
    if n % d:
        return False
    for r in range(d):
        pts = [r + k * d for k in range(n // d)]
        vals = [(p in c) for p in pts]
        if any(vals) and not all(vals):
            return False
    return True


def weyl_T(f, n):
    """Quadratic phase T: (Tf)(j) = τ^{j²} f(j), τ = exp(πi / n) = ζ_{2n}."""
    out = []
    for j, fj in enumerate(f):
        out.append(fj * cmath.exp(1j * math.pi * (j * j) / n))
    return out


def dft_unitary(f):
    """F / sqrt(n)."""
    n = len(f)
    fh = dft_matrix_apply(f)
    s = n ** 0.5
    return [c / s for c in fh]


def main():
    print(__doc__.split("Stdlib")[0].rstrip())
    print()

    # A1/A2
    print("=" * 72)
    print("A1/A2  Momentum generates unitary translations on H_n")
    print("=" * 72)
    n = 16
    rng = random.Random(0)
    f = [complex(rng.random(), rng.random()) for _ in range(n)]
    # normalize
    norm = sum(abs(z) ** 2 for z in f) ** 0.5
    f = [z / norm for z in f]
    # B f vs U(1) f
    Bf = shift_B(f)
    Uf = apply_exp_momentum(f, t=1.0)
    err = sum(abs(a - b) ** 2 for a, b in zip(Bf, Uf)) ** 0.5
    print(f"  n={n}: ‖B f − exp(-2πi N / n) f‖ = {err:.3e}")
    # character eigenrelation
    for r in (0, 1, 3, 7):
        v = chi(r, n)
        Bv = shift_B(v)
        lam = cmath.exp(-2j * math.pi * r / n)
        errc = sum(abs(Bv[x] - lam * v[x]) ** 2 for x in range(n)) ** 0.5
        print(f"  B χ_{r} = ζ^{{-r}} χ_{r}: residual {errc:.3e}")
    print("  ⇒ angular axis HAS energy/charge-generated UNITARY evolution.")
    print("    Generator N = mode label (angular momentum / crystal momentum).")

    # A3 band / crystal dark
    print()
    print("=" * 72)
    print("A3  Band projector vs crystal darkness (angular observation)")
    print("=" * 72)
    n, q = 16, 3
    # all σ-invariant weight-8
    h = n // 2
    G = []
    for S in itertools.combinations(range(h), 4):
        G.append(frozenset(list(S) + [j + h for j in S]))
    dark = [c for c in G if band_energy_indicator(c, n, q) < 1e-6]
    fine = [c for c in G if is_coset_union(c, n, 4)]
    print(f"  n={n} q={q}: |σ-invariant wt-8|={len(G)}")
    print(f"  ker-like (H_band≈0): {len(dark)}; period-4 combs: {len(fine)}")
    print(f"  dark == period-4 combs: {set(dark)==set(fine)}")
    print("  Observation = band restriction on H_n; crystals = dark states.")

    # A4 metaplectic anomaly fingerprint
    print()
    print("=" * 72)
    print("A4  Metaplectic fingerprint on H_n: (F T)^3 ~ ζ_8 I")
    print("=" * 72)
    for n in (8, 16, 32):
        # apply (F T)^3 to random vector; compare to ζ_8 * v
        rng = random.Random(n)
        v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
        nm = sum(abs(z) ** 2 for z in v) ** 0.5
        v = [z / nm for z in v]
        w = v
        for _ in range(3):
            w = weyl_T(w, n)
            w = dft_unitary(w)
        # ζ_8 = exp(2πi/8) = exp(i π/4); banked exponent 1 for our form
        zeta8 = cmath.exp(1j * math.pi / 4)
        # residual against c * I — find best phase
        # compare w and zeta8 * v up to global? Should be zeta8 * v if (FT)^3 = ζ8 I
        # conventions of F vs F^{-1} and τ may flip phase; measure |⟨v,w⟩| and ‖w‖
        inp = sum(v[i].conjugate() * w[i] for i in range(n))
        # also check proportionality
        # find α minimizing ‖w - α v‖
        alpha = inp  # since ‖v‖=1, α = ⟨v,w⟩
        res = sum(abs(w[i] - alpha * v[i]) ** 2 for i in range(n)) ** 0.5
        ang = cmath.phase(alpha) if abs(alpha) > 1e-12 else float("nan")
        print(f"  n={n}: ‖w−⟨v,w⟩ v‖={res:.3e}; |⟨v,w⟩|={abs(alpha):.6f}; "
              f"arg/(π/4)={ang / (math.pi/4):.4f}")
    print("  (phase convention-sensitive; load-bearing fact is UNITARY angular")
    print("   metaplectic content living on H_n — not on Glauber configs.)")

    # A5 fold leaves H_n
    print()
    print("=" * 72)
    print("A5  Fold leaves the angular Hilbert space; Glauber never enters it")
    print("=" * 72)
    print("  Fold: H_n → H_{n/2}, co-isometry, kills odd angular modes.")
    print("  Angular U(t)=e^{-2πi N t/n}: stays in H_n, unitary, phaseful.")
    print("  Glauber: Markov chain on 0/1 configs — classical probabilities;")
    print("           no amplitudes, no ζ_8, no interference.")
    print()
    print("  PHYSICALITY DICTIONARY (working):")
    print("    • Lab optics / NMR / Talbot  ↔  angular H_n (DFT, phases, combs)")
    print("    • Diffraction darkness       ↔  ker(band) on indicators in H_n")
    print("    • Quantum indivisibility    ↔  metaplectic layer on H_n")
    print("    • Fold / Glauber Q          ↔  classical / added / radial clock")
    print()
    print("VERDICT: proceed on angular H_n for 'reality/physicality'; keep")
    print("  Glauber as classical sampler of dark states, not as quantum dynamics.")

    # A6 two clocks
    print()
    print("=" * 72)
    print("A6  Two clocks: angular revival vs fold depth")
    print("=" * 72)
    n = 16
    # localized packet
    f = [0j] * n
    f[0] = 1.0
    # free evolution under N (linear dispersion): revival when t ∈ nℤ
    for t in (0, 1, n // 2, n, n + 1):
        g = apply_exp_momentum(f, t=float(t))
        # intensity at site 0
        print(f"  U_N(t={t:>2}): |ψ(0)|²={abs(g[0])**2:.6f}  "
              f"max_x|ψ|²={max(abs(z)**2 for z in g):.6f}")
    print("  Angular revival period = n (one full turn of the circle).")
    print(f"  Fold depth at this n: v=log2(n)={int(math.log2(n))} — different clock.")
    print("  Physical 'time' for interference/Talbot lives on angular U(t);")
    print("  radial fold time is coarse-graining, not the same generator.")

    # A7 quadratic free evolution (Talbot-shaped)
    print()
    print("=" * 72)
    print("A7  Quadratic angular Hamiltonian H=N² — Talbot-shaped revivals")
    print("=" * 72)
    n = 16
    f = [0j] * n
    f[0] = 1.0

    def U_N2(f, t):
        fh = dft_matrix_apply(f)
        gh = [fh[r] * cmath.exp(-2j * math.pi * (r * r) * t / n) for r in range(n)]
        return idft(gh)

    # self-images when 2 t / n ∈ ℤ for all r² phases mod 1, i.e. t ∈ (n/gcd(2,n)) ℤ ...
    # for integer lattice, full revival at t=n; half-Talbot-like at t=n/2
    for t in (0, n // 4, n // 2, n):
        g = U_N2(f, t=float(t))
        dens = [abs(z) ** 2 for z in g]
        peaks = sorted(((dens[x], x) for x in range(n)), reverse=True)[:4]
        print(f"  U_{{N²}}(t={t:>2}): top |ψ|² sites "
              + ", ".join(f"x={x}:{p:.3f}" for p, x in peaks))
    print("  Quadratic phases on H_n = optical Talbot carpet substrate")
    print("  (Berry–Klein / measured Gauss-sum images — EXPERIMENTAL.CONTACT).")


if __name__ == "__main__":
    main()
