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

## 3. Census: lock predicate isolates Soft  [EMP]

F<0.9 dens≥6, ops≤2e8: **161** cells; mid `F≥0.15`: **114**.

Define

```text
close = |E₄ᴹ − E₄^π| / max(|E₄ᴹ|,|E₄^π|,ε)
lock  = (close < 0.35) ∧ (E₄ᴹ > 3)
```

| cut | # mid cells | Soft? |
|---|---|---|
| **`lock`** | **1** | **only `(24,7,73)`** |
| `κ₄/σ⁴ > 3` | **1** | only Soft |
| `circ > 0.15` | 27 | Soft in, but many liquids higher |
| `circ > 0.20` | 16 | Soft **out** (Soft circ=0.198) |

So **circ alone is not a Soft detector** (top circ `(32,15,193)` at 0.399 has
`E₄ᴹ=−0.23`). Soft = **π₁ form explains a supercritical Wick excess**.

Near-miss: `(22,10,89)` has `E₄ᴹ=3.74` but `close=0.96` (not π₁-explained)
and `κ₄/σ⁴=1.28` (HC₂ OK) — site kurtosis still safe.

---

## 4. Refined P0

Prove for dens≥6, `F<0.9`, off `(24,7,73)`:

```text
either E₄ᴹ ≤ 3,
or  |E₄ᴹ − E₄^π| / max(|E₄ᴹ|,|E₄^π|) ≥ 0.35
   (residual phases kill the π₁ majorant).
```

Analytic content: on M, `arg B` is not locked to `m arg π₁` whenever the
mass×π₁ 4-linear form would exceed Wick×3 — except Soft.

Parallel U-stat path: degree-4 Hoeffding kernel — still open; order-2 `η_k`
insufficient as Soft detector.

---

## 5. Status

| claim | status |
|---|---|
| Soft ≈ mass×π₁-phase Wick | **[EMP]** |
| liquids cancel away from π₁ majorant | **[EMP]** |
| `lock` isolates Soft on mid-band | **[EMP]** unique |
| circ alone Soft detector | **[REFUTE]** |
| η_k order-2 Soft separator | **[WEAK]** |
| prove lock fails off Soft | **[OPEN] P0** |

C1 [OPEN].
