# THE PRIZE — ROUND 651 (2026-08-28): THE RIGIDITY ARCHIPELAGO — the (G, τ) table at order 32: two rigid islands (the prize corner and the GAUSSIAN corner), a failing middle, a failing split face; rigidity is not convex

**Script:** `experiments/r651_gtau.py`. Continues R650's (G, τ) refinement; harness
validated at both known ends (the `ℤ/32` row reproduces B166 — 40 collisions, all killed,
zero exact zeros; the flat row reproduces R650's independent run).

---

## 1. THE TABLE (order 32, deep antipodes)

| `(G′, τ)` | components of `R = ℤ[G′]/(x_τ+1)` | verdict |
|---|---|---|
| `ℤ/32, τ=16` (the prize) | `1 × ℤ[ζ₃₂]` | **RIGID** (0 exact zeros) |
| `ℤ/16×ℤ/2, τ=(8,0)` | `2 × ℤ[ζ₁₆]` | fails (8 exact zeros) |
| `ℤ/8×ℤ/4, τ=(4,0)` | `4 × ℤ[ζ₈]` | fails (16) |
| `ℤ/8×ℤ/4, τ=(0,2)` | mixed | fails (16) |
| `ℤ/8×ℤ/2², τ=(4,0,0)` | `4 × ℤ[ζ₈]` | fails (64) |
| `ℤ/4²×ℤ/2, τ=(2,0,0)` | `ℤ[i]`-mixed | fails (32) |
| `ℤ/4×ℤ/2³, τ=(2,0,0,0)` | `8 × ℤ[i]` | **RIGID** (0 exact zeros over all 840 survivors' complete word spaces; CONFIRMED by an independent ℤ[i]-character implementation: 906,752 random (support, word) pairs, zero exact zeros) |

Every split-antipode model fails (R650). Every model has the same total `ℤ`-rank 16 —
the sixteen integer conditions are the same in number; only their DISTRIBUTION across
components differs: rigid at `(1×16)` and `(8×2)`, failing at `(2×8)`, `(4×4)`, `(16×1)`.

## 2. THE SHAPE: an archipelago, not a triangle

In the `(partition-dominance, antipode-depth)` plane: the split edge fails entirely; the
deep edge is a dominance chain `(32) ≻ (16,2) ≻ (8,4) ≻ (8,2,2) ≻ (4,4,2) ≻ (4,2,2,2)`
whose **two endpoints are rigid and whose interior fails**. The rigid locus is
**disconnected — two islands in a collision sea — and in particular not convex**: the
segment between the rigid corners passes through failing models. The second island is the
**Gaussian corner**: `R = ℤ[i][(ℤ/2)^{κ−1}]`, configurations = `ℤ/4`-signed hypercube
points — the `ℤ₄`-linear world of Kerdock/Preparata codes. If it persists at higher order,
the prize has a sibling conjecture in `ℤ₄`-coding theory; if it fails at higher order, the
prize corner is genuinely unique and the mechanism must use full depth.

## 3. What this does to the mechanism

The "faithful component" explanation of R650 is REFUTED as the full story (the Gaussian
corner has no faithful character). The discriminator is finer than depth or component
count; the surviving candidates: (a) extremality in the dominance order (rigid = the two
extremes of the `ℤ/4`-admitting chain), (b) the component fields' ramification degree vs
multiplicity balance (`deg × mult = 16` with rigidity at `deg ∈ {16, 2}`), (c) a
small-order accident at the Gaussian end. Discriminating test, cheap with the existing
Rust pattern: the Gaussian corner at order 64 (`ℤ/4×ℤ/2⁴`, quotient census `2^{32}`).

## 4. Open, in order

1. The Gaussian corner at order 64 (Rust census + kill + exact search) — island or
   accident.
2. ~~The independent validation run~~ — completed: 906,752 random (support, word) pairs
   through a fully independent `ℤ[i]`-character representation, zero exact zeros. The
   Gaussian island stands at order 32.
3. If the island persists: the `ℤ₄`/Kerdock formalization and what carries over
   (Galois ring `GR(4, m)` machinery is the ready-made toolkit).
4. The failing middles' exact zeros as objects: what code-like structures kill `e₃` in
   `2 × ζ₁₆` and `4 × ζ₈` — they interpolate between Krawtchouk zeros and the (nonexistent)
   deep zeros, and their shape should show what the deep corner forbids.
