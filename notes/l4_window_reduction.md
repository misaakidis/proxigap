# Windowed L4 — sheaf-side reduction (headroom vs remainder)

*2026-07-24. Scripts: `experiments/l4_window_reduction.py`, prior
`l4_saddle_cgf.py`. Reduces the banked windowed L4 to two concrete bounds.
C1 [OPEN].*

---

## 1. Exact equivalence

Write `K(θ) = (κ₂/2) θ² + R(θ)` with `F := κ₂/λ`. Then on `[0, θ*]`,

    K(θ) ≤ θ² λ / 2
      ⟺  R(θ) ≤ ((1 − F) λ / 2) θ²
      ⟺  remainder ≤ Fano headroom.

So windowed L4 is **exactly** a headroom inequality — not a metaphor.

## 2. Measured diagnostic

| (n,m,p) | dens | F | min slack `θ²λ/2−K` | R/headroom | \|κ₄\|/λ | Taylor/head | holds? |
|---|---|---|---|---|---|---|---|
| (16,8,17) | 7.9 | 0.06 | +0.003 | 0.01 | 0.1 | 0.01 | YES |
| (20,10,41) | 14.8 | 0.44 | +0.003 | 0.23 | 5.5 | 0.26 | YES |
| (20,10,61) | 6.0 | 0.29 | +0.004 | 0.21 | 4.3 | 0.22 | YES |
| (24,12,73) | 59 | 0.34 | +0.004 | 0.05 | 15.6 | 0.07 | YES |
| (24,12,97) | 31 | 0.38 | +0.004 | 0.39 | 35 | 0.45 | YES |
| (32,8,193) | 27 | 0.52 | +0.003 | 0.02 | 8.4 | 0.20 | YES |
| (32,8,257) | 14 | 0.47 | +0.004 | 0.14 | 0.6 | 0.17 | YES |
| (32,8,97) | 122 | 0.76 | **−1.85** | **2.54** | **745** | **4.74** | NO |
| (32,8,353) | 7.2 | **2.48** | **−11.5** | — | 23 | — | NO (not liquid) |

**7/9 dens≳6 cells hold** with R/headroom ≤0.39. Two failure modes:

1. **κ₄-eats-headroom** `(32,8,97)`: F<1 but `|κ₄|/λ~745` ⇒ Taylor remainder ≫ headroom.
2. **False liquid** `(32,8,353)`: dens≳6 but **F>1** (no headroom). Density alone is
   not the liquid predicate — need **dens≳6 and F<1**.

## 3. Sufficient sheaf-side criteria

Let `θ*² = 2 log N_z / λ`. In the dense band `dens=λ/(2log p)≳6` one has `θ*²≲1/3`.

**(A) Uniform Fano bound (liquid predicate).**
There exists `δ>0` such that for all dense non-Exc primes,

    F(p) = κ₂(G)/λ ≤ 1 − δ.

**(B) Windowed remainder bound.**
For all `θ∈[0,θ*]`,

    |R(θ)| ≤ (δ λ / 2) θ².

**Taylor surrogate for (B)** (small-θ*, often sharp in data):

    |κ₃| θ*/6 + |κ₄| θ*²/24  ≤  (δ λ / 2) θ*²
      ⇐  |κ₄|/λ  = O(λ / log p)   (since θ*² ~ log p / λ),

i.e. a **sub-quadratic growth** of the 4th cumulant vs λ — much weaker than the
false proxy `κ₄≤λ`, but strong enough for the LD window.

**(A)+(B) ⇒ windowed L4 ⇒ N̄ ≤ λ + √(2λ log N_z)` (up to lower-order) ⇒ C1 in the
dense band off Exc.**

## 4. What the sheaf must deliver

By Grothendieck–Lefschetz / §5l, `κ_j(G)` are (normalized) connected correlators =
`tr(Frob | H¹_c(…))` of the syndrome-indicator sheaf. So:

| criterion | sheaf reading |
|---|---|
| (A) F≤1−δ | 2-point function of the fibre field has a uniform spectral gap vs Poisson |
| (B) R-bound | higher connected correlators controlled for `θ≤θ*` |
| Taylor (B') | bound `|tr Frob on the 4-fold piece|` by `O(λ² / log p)` in dense band |

R1 (annealed defect ≈−10) feeds the **sign/bias** of connected moments; Deligne gives
absolute Weil bounds that are too crude alone (reproduces the C=4 wall). The missing
ingredient is **cancellation in the LD window** — the same PF4c/trace-not-dimension
theme, now localized to `θ≤θ*` rather than all moment depths.

## 5. Status

| item | status |
|---|---|
| Windowed L4 statement | banked |
| Equivalence ↔ headroom | **[DERIV]** exact |
| (A)+(B) sufficient | **[DERIV]** |
| (A) F≤1−δ uniform | **[OPEN]** measured in-range; one dens≳6 counterexample F>1 |
| (B) / (B') κ₄ window | **[OPEN]**; fails on (32,8,97) |
| Lemma X | = prove (A)+(B) off Exc |

**Do not** chase raw `κ₄≤λ`. **Do** chase uniform Fano gap + windowed remainder.

C1 [OPEN].
