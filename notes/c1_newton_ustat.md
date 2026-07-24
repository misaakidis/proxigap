# Newton π₁-phase + U-stat Hoeffding — Soft mechanism

*2026-07-24. Scripts: `experiments/c1_newton_phase_quad.py`,
`experiments/c1_ustat_hoeffding.py`. Parents: `c1_angular_m_wick.md`,
`c1_gowers_wick.md`. C1 [OPEN].*

---

## 1. Structured Newton predictor  [EMP — sharp]

On M-band, predict `θ̂_ξ = m · arg(π₁(ξ))` with
`π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²))`. Compare actual `B` to `|B|e^{iθ̂}`:

| cell | `E₄ᴹ` | `E₄^π` (mass×θ̂) | `E₄ᴹ/E₄^π` | circ(`arg B`,`θ̂`) | resid `E₄` (δ=argB−θ̂) |
|---|---|---|---|---|---|
| liquid `(24,8,73)` | 0.31 | **2.65** | 0.12 | **0.010** | −0.22 |
| **SOFT `(24,7,73)`** | **3.82** | **4.34** | **1.13** | **0.198** | −0.19 |
| ★ `(32,8,97)` | −0.31 | 0.15 | — | 0.007 | −0.11 |
| hiC `(22,11,89)` | 11.63 | −0.09 | — | 0.109 | −0.01 |

**Read:**

- Soft kurtosis is essentially the **mass × π₁-phase** 4-linear form
  (`E₄^π ≈ E₄ᴹ`); residual after removing `θ̂` is liquid-like (`≈−0.2`).
- Liquids: the same π₁ predictor would be **bad** (`E₄^π≈2.65`), but
  actual `arg B` is **nearly orthogonal** to `θ̂` (circ≈0.01) and
  restores Wick cancellation.
- Soft is **stuck near the π₁ phase**, not a random-phase failure and
  not a residual-δ lock.
- hiC / ★ are different diseases (not π₁-captured).

Angular scramble (`c1_angular_m_wick.md`) said Soft ≈ null floor;
Newton refines: Soft ≈ **Gauss-sum leading-phase lock**, liquids =
**anti-aligned to π₁**.

---

## 2. U-stat intersection kernels η_k  [EMP — framework]

```text
η_k = P(φ(A)=φ(B) | A,B disjoint (m−k)-subsets of μ_n\I, |I|=k).
```

Reconstruction `Σ_{S≠T} 1_{φS=φT} ≈ Σ_k N_k η_k` matches exact
`(ΣG²−C)` to ~2–10% under MC (disjoint constraint required; independent
A,B was wrong).

Soft vs liquid `η_k · p²` at high MC is **not** a clean single-k
spike at low k (both near-uniform for k≤2). Pair collisions alone do not
isolate Soft the way `E₄ᴹ` / π₁-phase does — expect the Soft signal in
**4-wise** U-stat kernels, consistent with Wick being a 4-linear form.

---

## 3. Refined P0

Prove for dens≥6, `F<0.9`, off `(24,7,73)`:

```text
arg B_ξ   is sufficiently anti-aligned with   m arg π₁(ξ)
```
on M (dual-orbit fold) that

```text
S₄(|B| e^{i m arg π₁})   does not control S₄(B);
```
equivalently, the residual phase field cancels the π₁ majorant’s Wick
excess down to `E₄ ≤ 3 S₂²`.

Soft exception = cells where `arg B ≈ m arg π₁` on the M mass
(certificate predicate candidate: `circ_corr(arg B, m arg π₁) ≰ ε`
or `|E₄ᴹ − E₄^π|` small **and** `E₄^π > 3`).

Parallel U-stat path: degree-4 Hoeffding kernel of the collision
U-statistic — still open; order-2 `η_k` is insufficient as Soft detector.

---

## 4. Status

| claim | status |
|---|---|
| Soft ≈ mass×π₁-phase Wick | **[EMP]** |
| liquids anti-align to π₁ | **[EMP]** |
| η_k order-2 Soft separator | **[WEAK]** / inconclusive |
| prove anti-alignment / residual cancel | **[OPEN] P0** |

C1 [OPEN].
