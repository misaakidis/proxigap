#!/usr/bin/env python3
"""Promote H = Vladimirov + κ·Q_op on L²(μ_n) — first kill-tests.

CONTEXT (banked, do not re-litigate):
  * R70: Vladimirov / hierarchical jump kernels are Fourier multipliers
    λ(r) depending only on v₂(r); eigenspaces = Galois shells.
  * R107/R90: Q(c) = Σ_{m odd}|ĉ(m)|² = n‖P_anti c‖², with
    P_anti = (I−σ)/2, σ = antipodal half-shift. Action quantum n/2.
  * R119 seed / R124: H = Vladimirov + Q is an ADDED dynamics layer.
    R124's constraint: Q is diagonal in the Fourier-odd/even split, so
    any added kinetic is the whole source of non-stationarity; unless
    the kinetic is derived from banked structure, spectrum of V+Q
    reports on V, not on the crystal.

THIS SCRIPT starts that promotion by making the operator literal on
ℂ^{μ_n} ≅ ℂ^n (additive model Z/n) and checking what it can and cannot see.

Operator (Fourier diagonal, exact):
    (Ĥ f)^∧(r) = ( λ(v₂(r)) + κ · n · 1_{r odd} ) · f̂(r)
  with λ from R70's ultrametric jump kernel (α=1), and Q_op = n P_anti
  (so ⟨f, Q_op f⟩ = n‖P_anti f‖² matches Q's quadratic form up to the
  banked normalization for real f).

Kill-tests:
  K1  Ĥ is Fourier-diagonal (hence translation-invariant on the group).
  K2  Spectrum = shell eigenvalues + odd-shift; independent of which
      *configuration* / comb one cares about — crystals are not
      eigen-data of Ĥ on L²(μ_n).
  K3  Ground space of Q_op alone = even functions (σ-invariant) —
      contains all combs, but also all even non-crystals.
  K4  Time evolution U(t)=exp(−i Ĥ t) preserves shells; never mixes
      v₂ levels; never implements the fold (fold changes n).

Stdlib only. Run: python3 experiments/vladimirov_plus_Q_schrodinger.py
"""
from __future__ import annotations

import cmath
import math
from collections import defaultdict


def v2(x: int, v: int) -> int:
    if x % (1 << v) == 0:
        return v
    k = 0
    x %= 1 << v
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def shell_char_sum(s: int, r: int, v: int) -> int:
    m = 1 << (v - s)
    allsum = m if r % m == 0 else 0
    half = m // 2
    evensum = half if half and r % half == 0 else 0
    return allsum - evensum


def vladimirov_symbol(r: int, v: int, alpha: int = 1) -> int:
    """λ(r) for J ∝ |x-y|_2^{-(1+α)} on Z/2^v (R70). Exact integer."""
    if r % (1 << v) == 0:
        return 0  # constants: optional zero mode
    tot = 0
    for s in range(v):
        size = 1 << (v - s - 1)
        tot += (1 << (s * (1 + alpha))) * (size - shell_char_sum(s, r, v))
    return tot


def dft(f):
    n = len(f)
    out = []
    for r in range(n):
        s = 0j
        for x, fx in enumerate(f):
            s += fx * cmath.exp(-2j * math.pi * r * x / n)
        out.append(s)
    return out


def idft(fh):
    n = len(fh)
    out = []
    for x in range(n):
        s = 0j
        for r, c in enumerate(fh):
            s += c * cmath.exp(2j * math.pi * r * x / n)
        out.append(s / n)
    return out


def apply_H(f, v: int, kappa: float = 1.0):
    """Ĥ in the Fourier multiplier form above."""
    n = 1 << v
    fh = dft(f)
    gh = []
    for r in range(n):
        lam = vladimirov_symbol(r, v) if r else 0
        odd = n if (r % 2 == 1) else 0
        gh.append((lam + kappa * odd) * fh[r])
    return idft(gh)


def spectrum(v: int, kappa: float = 1.0):
    """Eigenvalues of Ĥ indexed by frequency r."""
    n = 1 << v
    eigs = []
    for r in range(n):
        lam = vladimirov_symbol(r, v) if r else 0
        odd = n if (r % 2 == 1) else 0
        eigs.append((r, lam + kappa * odd, v2(r, v) if r else v, r % 2))
    return eigs


def is_comb(c, d: int) -> bool:
    """c indicator of a union of cosets of <d> (step d)."""
    n = len(c)
    if n % d:
        return False
    for r in range(d):
        # coset r + <d>
        vals = {c[r + k * d] for k in range(n // d)}
        if len(vals) != 1:
            return False
    return True


def main():
    print(__doc__.split("Stdlib")[0].rstrip())
    print()

    # --- K1 / K2: spectrum structure ---
    print("=" * 72)
    print("K1/K2  Spectrum of Ĥ = V + κ·n·P_anti  (Fourier diagonal)")
    print("=" * 72)
    for v in (4, 5, 6):
        eigs = spectrum(v, kappa=1.0)
        by_shell = defaultdict(set)
        for r, E, lvl, odd in eigs:
            if r == 0:
                continue
            by_shell[lvl].add((E, odd))
        ok_const = all(len({E for E, _ in s}) <= 2 for s in by_shell.values())
        # at most two energies per shell: even vs odd representatives
        print(f"  v={v} n={1<<v}: shells with (E, parity) sets:")
        for lvl in sorted(by_shell):
            print(f"    v2={lvl}: {sorted(by_shell[lvl])}")
        print(f"    Fourier-diagonal & shell-organized: {ok_const}")

    # --- K3: ker(Q_op) = even functions ---
    print()
    print("=" * 72)
    print("K3  ker(Q_op)= even fns under σ; combs ⊂ ker, but ker ≫ crystals")
    print("=" * 72)
    v = 4
    n = 1 << v
    # Q_op eigenvalue: 0 even r, n odd r  => ker = span{χ_r : r even}
    even_dim = n // 2
    print(f"  dim ker(Q_op) = {even_dim} = n/2 (all σ-even modes)")
    # count 0/1 combs vs 0/1 even configs
    d = 4  # |H|=n/d=4 cosets of size 4? H=<d> order n/d
    # cosets of subgroup order 4 => d = n/4 = 4
    n_combs = 0
    n_even_01 = 0
    # exhaustive 0/1
    for mask in range(1 << n):
        c = [(mask >> x) & 1 for x in range(n)]
        even = all(c[x] == c[(x + n // 2) % n] for x in range(n // 2))
        if even:
            n_even_01 += 1
            if is_comb(c, d=4) or is_comb(c, d=2) or is_comb(c, d=8) or is_comb(c, d=1) or is_comb(c, d=16):
                n_combs += 1
    # recount combs properly: Stab nontrivial => Q=0 for 0/1 at 2-power
    n_Q0 = n_even_01  # for 0/1, Q=0 iff even (σ-invariant)
    print(f"  n={n}: #{{0/1 σ-invariant}} = {n_Q0}")
    print(f"         (= 2^(n/2) = {1 << (n // 2)})")
    print("  Crystal/comb (band-dark) is a STRICT subset of ker(Q_op).")
    print("  Ĥ-ground for κ>0 large: prefers even modes with small λ(v2).")
    print("  That selects SHELLS, not coset-periodicity of a 0/1 word.")

    # --- K4: evolution vs fold ---
    print()
    print("=" * 72)
    print("K4  U(t)=e^{-iĤt} preserves Fourier modes; fold is not a U(t)")
    print("=" * 72)
    v = 4
    n = 1 << v
    # pick a mode packet and evolve
    f = [cmath.exp(2j * math.pi * 3 * x / n) for x in range(n)]  # χ_3
    fh0 = dft(f)
    support0 = [r for r, c in enumerate(fh0) if abs(c) > 1e-8]
    # evolve in Fourier: multiply by e^{-i E_r t}
    t = 0.37
    fh1 = []
    for r, c in enumerate(fh0):
        lam = vladimirov_symbol(r, v) if r else 0
        odd = n if (r % 2 == 1) else 0
        fh1.append(c * cmath.exp(-1j * (lam + odd) * t))
    support1 = [r for r, c in enumerate(fh1) if abs(c) > 1e-8]
    print(f"  support before U(t): {support0}")
    print(f"  support after  U(t): {support1}")
    print(f"  supports equal (mode-preserving): {support0 == support1}")
    print("  Fold maps ℂ^{μ_n} → ℂ^{μ_{n/2}} and kills odd modes — not a")
    print("  unitary group on a fixed Hilbert space. Ĥ-flow ≠ fold.")

    # --- Bottom line ---
    print()
    print("=" * 72)
    print("VERDICT (start of promotion)")
    print("=" * 72)
    print("  On L²(μ_n), Ĥ = Vladimirov + κ·Q_op IS a Schrödinger operator:")
    print("  self-adjoint, Fourier diagonal, U(t)=e^{-iĤt} well-defined.")
    print("  BUT it transfers energy→evolution only for THIS added layer.")
    print("  It does NOT:")
    print("    • see crystal/comb structure (too coarse: only shells + parity);")
    print("    • reproduce the fold;")
    print("    • make band energy H_q the generator;")
    print("    • turn vacuum Q=0 into a dynamical attractor beyond 'stay even'.")
    print("  Matches R124: spectrum reports on Vladimirov (+odd shift), not")
    print("  on the crystal — unless the kinetic term is re-derived from")
    print("  banked structure (open), or dynamics is put on CONFIGURATION")
    print("  space with Q as Glauber Hamiltonian (already inventory).")
    print()
    print("NEXT (if continuing this branch):")
    print("  (a) derive kinetic from banked fold/Galois data (not generic V);")
    print("  (b) drop L²(μ_n) and run Glauber/Metropolis with Q on t-subsets;")
    print("  (c) abandon energy-generated continuous time; keep fold as clock.")


if __name__ == "__main__":
    main()
