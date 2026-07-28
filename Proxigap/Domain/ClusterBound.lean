/-
# Proxigap.Domain.ClusterBound — the cluster class is zero or astronomical

`ROUTES.md` R3 asks for the first *unconditional* piece of
`Proxigap.LineKernel`: a `poly(n)` bound on the **cluster class**

```text
        N(f₁,f₂,t)  =  { c ∈ C : ∃ γ, t + 1 ≤ sporAgr f₁ f₂ γ c } ,
```

the codewords that, at some challenge `γ`, meet the line `f₁ + γ·f₂` in at least
`t+1` coordinates *off* the generator's zero set `Z(f₂)`.  If `|N| ≤ poly(n)` the
first term of `mcaBadFrac_le_of_line_classBounds` costs nothing and the entire
prize budget `ε*·|F| = 2^128` is left to the persistent class (`Lb ≤ 2^108`).

**There is no such bound, and the reason is sharp rather than quantitative.**
Write `u := |univ \ Z(f₂)|` (the weight of the generator).  This module proves
the complete dichotomy, unconditionally, for `t + 1 ≤ k`:

| regime | cluster class |
|---|---|
| `u ≤ t`  | `N = ∅` — `Nb = 0`, the best possible (`clusterClass_eq_empty`) |
| `t + 1 ≤ u` | `\|F\| ≤ \|N\| · ⌊u/(t+1)⌋`, so `\|N\| ≥ \|F\|/u` (`card_clusterClass_ge`) |

The two regimes **partition** the range of `t`, so the cluster class is never in
between: it is either empty or at least `|F|/n`.  At the prize parameters
`|F| = 2^256`, `n = 2^20` the lower branch gives `|N| ≥ 2^236`, missing the whole
budget `2^128` by **108 bits** — for *every* line with a nonzero generator and
*every* threshold `t < u`.

## Why the lower bound is unavoidable

Reed–Solomon interpolates: any `t+1 ≤ k` prescribed values are met by a codeword
(`Coset.interpWord`).  So for **every** challenge `γ` there is a codeword meeting
the line at `t+1` points off `Z(f₂)` — the cluster class covers all `|F|`
challenges.  Each individual codeword can serve at most `⌊u/(t+1)⌋` challenges
(`Proxigap.card_sporChallenges_le`, the sharp Markov cap already in the module),
so pigeonhole forces `|N|` to be large.  The mechanism is the code's own
interpolation property; no choice of `f₁`, `f₂` or `t` evades it.

## What this settles about R3

Bounding `|N|` is **not** an independent lemma waiting to be proved — it is
equivalent to counting the challenges at which the line comes close to the code,
i.e. to the MCA statement `LineKernel` is meant to establish.  The pair-agreement
machinery cannot help: `Cocycle`'s `κ = k−1` caps overlaps *at a fixed challenge*,
and the Johnson-type consequence would need `(t+1)² > u·κ`; since `t+1 ≤ u ≤ n−k`
and `κ ≥ k−1`, at `ρ = 1/2` this needs `u > k−1` with `u ≤ n−k = k`, leaving only
the covering-radius corner — and there the *distinct-challenge* overlap cap is
`a₂ := max_{v∈C} |agree(f₂,v) ∩ U|`, which equals `u` outright whenever `u ≤ k`
(interpolate `f₂|_U`), so the Johnson condition fails identically.

**The productive reading is the upper branch.**  `clusterClass_eq_empty` says the
cluster class vanishes as soon as `t ≥ u`, so taking `t := u` at the *coset-leader*
representative of the line (legitimate: `mcaBadFrac` is invariant under
`f₂ ↦ f₂ + w`, `w ∈ C`, because `γ·w` is again a codeword — that is
`mcaBadFrac_translate` / `mcaErrorLE_of_lineKernel_upToTranslation`) reduces
`LineKernel` to its persistent half alone:

```text
        mcaBadFrac C δ f₁ f₂  ≤  n · Lb / |F| ,
        Lb = #{ c ∈ C : (1−δ)·n − t ≤ persAgr f₁ f₂ c } .
```

That is `mcaBadFrac_le_of_persistent_only` below, and it is the honest state of
R3: **the persistent class carries the entire route**, and at `t = u` it is a
list-decoding statement for `f₁` on the sub-domain `Z(f₂)` — a shortened
Reed–Solomon code of length `n − u` and dimension `k`.  So R3's MCA route reduces
to a *family* of list challenges indexed by the coset weight `u`, degrading as `u`
grows: at `u = 0` it is the grand list challenge itself, and at `u → n − k` the
shortened rate `k/(n−u) → 1` and the statement becomes vacuous.

corpus: `MCA.LINEKERNEL.ONLY.ROUTE` (this is its cluster half, resolved).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.LineDecoding
import Proxigap.Domain.Coset

namespace Proxigap.Domain

open Finset

/-! ## 1. The trivial cap on sporadic agreement, and the vanishing regime -/

section Vanishing

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Fintype F] in
/-- **Sporadic agreement never exceeds the generator's weight.**  `sporAgr` filters
the complement of `Z(f₂)`, so it is capped by that set's size. -/
theorem sporAgr_le_card_sdiff (f₁ f₂ c : ι → F) (γ : F) :
    Proxigap.sporAgr f₁ f₂ γ c ≤ (univ \ Proxigap.zeroSet f₂).card :=
  Finset.card_filter_le _ _

omit [Fintype F] in
/-- **The cluster class is empty once the threshold reaches the generator's
weight.**  This is the strongest possible cluster bound — `Nb = 0` — and it costs
nothing: `t ≥ u` is the only hypothesis. -/
theorem clusterClass_eq_empty (C : Set (ι → F)) (f₁ f₂ : ι → F) {t : ℕ}
    (ht : (univ \ Proxigap.zeroSet f₂).card ≤ t) :
    {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c} = ∅ := by
  ext c
  simp only [Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false, not_and]
  rintro - ⟨γ, hγ⟩
  exact absurd (le_trans hγ (sporAgr_le_card_sdiff f₁ f₂ c γ)) (by omega)

omit [Fintype F] in
/-- The cluster class has cardinality `0` in that regime. -/
theorem ncard_clusterClass_eq_zero (C : Set (ι → F)) (f₁ f₂ : ι → F) {t : ℕ}
    (ht : (univ \ Proxigap.zeroSet f₂).card ≤ t) :
    {c | c ∈ C ∧ ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c}.ncard = 0 := by
  rw [clusterClass_eq_empty C f₁ f₂ ht, Set.ncard_empty]

/-- **`LineKernel` reduces to its persistent half.**  With `t` at least the
generator's weight the cluster term of `mcaBadFrac_le_of_line_classBounds`
disappears and only `n · Lb / |F|` survives.

Combined with `Proxigap.mcaBadFrac_translate` — `mcaBadFrac` does not see
`f₂ ↦ f₂ + w` for `w ∈ C`, since the induced shift `γ·w` of the line is again a
codeword — one may take `f₂` to be a minimal-weight representative of its coset,
which makes `u ≤ n − k` and this the sharpest available form. -/
theorem mcaBadFrac_le_of_persistent_only (C : Set (ι → F))
    (h0 : (0 : ι → F) ∈ C) (δ : ℚ) (t Lb : ℕ) (f₁ f₂ : ι → F)
    (ht : (univ \ Proxigap.zeroSet f₂).card ≤ t)
    (hL : {c | c ∈ C ∧ (1 - δ) * (Fintype.card ι : ℚ) - t
          ≤ (Proxigap.persAgr f₁ f₂ c : ℚ)}.ncard ≤ Lb) :
    Proxigap.mcaBadFrac C δ f₁ f₂
      ≤ ((Fintype.card ι * Lb : ℕ) : ℚ) / (Fintype.card F : ℚ) := by
  have key := Proxigap.mcaBadFrac_le_of_line_classBounds C h0 δ t 0 Lb f₁ f₂
    (le_of_eq (ncard_clusterClass_eq_zero C f₁ f₂ ht)) hL
  have hsimp : (0 * (Fintype.card ι / (t + 1)) + Fintype.card ι * Lb : ℕ)
      = Fintype.card ι * Lb := by
    rw [Nat.zero_mul, Nat.zero_add]
  rwa [hsimp] at key

end Vanishing

/-! ## 2. The explosion regime: below the generator's weight the cluster class
covers every challenge -/

section Explosion

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F} {k : ℕ}

omit [Fintype F] in
/-- Every challenge is served: for `t + 1 ≤ k` and `t + 1 ≤ u`, interpolation
produces a codeword meeting the line at `t+1` points off `Z(f₂)`. -/
theorem exists_mem_clusterClass (f₁ f₂ : ↥L → F) {t : ℕ}
    (hk : t + 1 ≤ k) (hu : t + 1 ≤ (univ \ Proxigap.zeroSet f₂).card) (γ : F) :
    ∃ c ∈ Proxigap.RSCode F L k, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c := by
  classical
  obtain ⟨A, hAsub, hAcard⟩ :=
    Finset.exists_subset_card_eq (s := univ \ Proxigap.zeroSet f₂) hu
  have hAk : A.card ≤ k := by rw [hAcard]; exact hk
  refine ⟨interpWord A (f₁ + γ • f₂), interpWord_mem (k := k) A hAk _, ?_⟩
  refine le_trans (le_of_eq hAcard.symm) (Finset.card_le_card ?_)
  intro i hi
  refine Finset.mem_filter.mpr ⟨hAsub hi, ?_⟩
  have hval := interpWord_eq A (f₁ + γ • f₂) hi
  simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using hval

/-- **The explosion.**  Below the generator's weight the cluster class is forced
to be large:

```text
        |𝔽|  ≤  |N| · ⌊u/(t+1)⌋ ,        u = |univ \ Z(f₂)| .
```

Every challenge has a cluster witness (`exists_mem_clusterClass`), and each
codeword serves at most `⌊u/(t+1)⌋` challenges
(`Proxigap.card_sporChallenges_le`); pigeonhole does the rest. -/
theorem card_clusterClass_ge (f₁ f₂ : ↥L → F) {t : ℕ}
    (hk : t + 1 ≤ k) (hu : t + 1 ≤ (univ \ Proxigap.zeroSet f₂).card) :
    Fintype.card F
      ≤ {c | c ∈ Proxigap.RSCode F L k ∧
            ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c}.ncard
          * ((Fintype.card ↥L - (Proxigap.zeroSet f₂).card) / (t + 1)) := by
  classical
  set N : Set (↥L → F) := {c | c ∈ Proxigap.RSCode F L k ∧
    ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c} with hN
  set M : ℕ := (Fintype.card ↥L - (Proxigap.zeroSet f₂).card) / (t + 1) with hM
  -- a witness codeword for every challenge
  have hwit : ∀ γ : F, ∃ c, c ∈ Proxigap.RSCode F L k ∧
      t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c := by
    intro γ
    obtain ⟨c, hc, hs⟩ := exists_mem_clusterClass (k := k) f₁ f₂ hk hu γ
    exact ⟨c, hc, hs⟩
  choose W hWC hWs using hwit
  set T : Finset (↥L → F) := (univ : Finset F).image W with hT
  have hTN : (↑T : Set (↥L → F)) ⊆ N := by
    intro c hc
    obtain ⟨γ, -, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨hWC γ, ⟨γ, hWs γ⟩⟩
  -- fiberwise count
  have hfib : ∀ c₀ ∈ T,
      ((univ : Finset F).filter fun γ => W γ = c₀).card ≤ M := by
    intro c₀ _
    refine le_trans (Finset.card_le_card ?_) (Proxigap.card_sporChallenges_le f₁ f₂ c₀ t)
    intro γ hγ
    obtain ⟨-, hγ0⟩ := Finset.mem_filter.mp hγ
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hγ0 ▸ hWs γ⟩
  have hcount : (univ : Finset F).card
      = ∑ c₀ ∈ T, ((univ : Finset F).filter fun γ => W γ = c₀).card :=
    Finset.card_eq_sum_card_fiberwise fun γ _ => Finset.mem_image_of_mem W (mem_univ γ)
  have hle : (univ : Finset F).card ≤ T.card * M := by
    rw [hcount]
    calc ∑ c₀ ∈ T, ((univ : Finset F).filter fun γ => W γ = c₀).card
        ≤ ∑ _c₀ ∈ T, M := Finset.sum_le_sum hfib
      _ = T.card * M := by rw [Finset.sum_const, smul_eq_mul]
  have hTcard : T.card ≤ N.ncard := by
    rw [← Set.ncard_coe_finset]
    exact Set.ncard_le_ncard hTN (Set.toFinite _)
  calc Fintype.card F = (univ : Finset F).card := (Finset.card_univ).symm
    _ ≤ T.card * M := hle
    _ ≤ N.ncard * M := Nat.mul_le_mul_right M hTcard

/-- **The dichotomy, in the form R3 needs.**  For `t + 1 ≤ k` the cluster class is
either empty or at least `|𝔽| / n`: there is no `poly(n)` regime.

At the prize parameters (`|𝔽| = 2^256`, `n = 2^20`) the second branch gives
`|N| ≥ 2^236` against a budget of `2^128`. -/
theorem clusterClass_zero_or_large (f₁ f₂ : ↥L → F) {t : ℕ} (hk : t + 1 ≤ k) :
    {c | c ∈ Proxigap.RSCode F L k ∧
        ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c}.ncard = 0 ∨
      Fintype.card F
        ≤ {c | c ∈ Proxigap.RSCode F L k ∧
              ∃ γ : F, t + 1 ≤ Proxigap.sporAgr f₁ f₂ γ c}.ncard
            * Fintype.card ↥L := by
  classical
  rcases Nat.lt_or_ge t ((univ \ Proxigap.zeroSet f₂).card) with hu | hu
  · right
    refine le_trans (card_clusterClass_ge (k := k) f₁ f₂ hk hu) ?_
    exact Nat.mul_le_mul_left _ (le_trans (Nat.div_le_self _ _) (Nat.sub_le _ _))
  · left
    exact ncard_clusterClass_eq_zero _ f₁ f₂ (by omega)

end Explosion

end Proxigap.Domain
