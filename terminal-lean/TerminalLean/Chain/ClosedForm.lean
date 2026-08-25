/-
# TerminalLean.Chain.ClosedForm — B9: the signless closed form

**What this file says, in plain mathematics.**  `CHAIN_PAPER` item 22 (CHAIN
B9) writes every symmetric function of a configuration in terms of the
*displacements* `φ_c = α_c − 1` — how far each domain point is from `1`:

```text
    e_j(T) = Σ_ν C(m − ν, j − ν)·h_ν,     h_ν = e_ν({φ_c}),   m = |T|,
```

**signless**, with the binomial row `C(m−ν, j−ν)` as the only coefficient.  The
mechanism is one line: writing `1 + α_c z = (1 + z) + φ_c z` and distributing,

```text
    E_T(z) = Σ_{V ⊆ T} (∏_{c∈V} φ_c)·z^{|V|}·(1+z)^{m−|V|},
```

so the `z^j`-coefficient is the sum over `V` of `∏_V φ` times `C(m−|V|, j−|V|)`.
— *Mechanism: a **move**, the subtraction lemma applied to the base point `1`.*

**Why the chain wants it.**

* **It is the digital theorem, exactly.**  The `ν = 0` term is `C(m,j)`; every
  other term carries at least one factor `φ_c = α_c − 1`, which is `0` at the
  `𝔽₂`-point of a totally ramified domain.  So `Chain/Digital`'s B10 congruence
  `e_j(T) ≡ C(m,j)` is the *leading term* of this identity, and the corrections
  are explicit.  The final `example` re-derives `digital_congruence` from it —
  a cross-check of two independent proofs, not a second copy.
* **It is the first level of the collision cascade** (item 68a): expanding
  `α_c = (1+u)^{a_c}` in the uniformizer turns `φ_c` into `u`-adic data and the
  binomial rows `C(m−t, j−t)` into that item's *gate*.
* With `Chain/Lucas` it gives item 22's **Kummer subcube**: the live indices are
  those `ν` with `C(m−ν, j−ν)` odd, a set cut out by the bits of `(m, j)` alone.
  (The bit criterion for that row is Kummer's theorem, one step past Lucas, and
  is *not* formalized here.)

**Scope.**  Any commutative ring; no domain, no prime, no characteristic
hypothesis.  The base point is `1` because that is where a smooth domain
degenerates mod `𝔮` (`Chain/Digital`: every domain point is `1` there); the
identity itself holds for any base point after a translation.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Digital

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-- The generating function, expanded about the base point `1`:
`E_T(z) = Σ_{V ⊆ T} (∏_V φ)·z^{|V|}·(1+z)^{m−|V|}`. -/
theorem gen_shift (α : ι → R) (T : Finset ι) :
    gen α T = ∑ V ∈ T.powerset,
      C (∏ c ∈ V, (α c - 1)) * X ^ V.card * (1 + X) ^ (T.card - V.card) := by
  classical
  have h : gen α T = ∏ c ∈ T, (C (α c - 1) * X + (1 + X)) := by
    rw [gen]
    refine Finset.prod_congr rfl fun c _ => ?_
    rw [map_sub, map_one]
    ring
  rw [h, Finset.prod_add]
  refine Finset.sum_congr rfl fun V hV => ?_
  have hVT : V ⊆ T := Finset.mem_powerset.1 hV
  rw [Finset.prod_mul_distrib, Finset.prod_const, ← map_prod, Finset.prod_const,
    Finset.card_sdiff_of_subset hVT]

/-- The coefficient form, before grouping: each subset `V` contributes
`C(m−|V|, j−|V|)·∏_V φ`, and only for `|V| ≤ j`. -/
theorem esymmOn_shift_powerset (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn α T j
      = ∑ V ∈ T.powerset,
          (if V.card ≤ j then ((T.card - V.card).choose (j - V.card) : R) else 0)
            * ∏ c ∈ V, (α c - 1) := by
  classical
  rw [← coeff_gen, gen_shift, Polynomial.finsetSum_coeff]
  refine Finset.sum_congr rfl fun V _ => ?_
  have hre : C (∏ c ∈ V, (α c - 1)) * X ^ V.card * (1 + X) ^ (T.card - V.card)
      = C (∏ c ∈ V, (α c - 1)) * ((1 + X) ^ (T.card - V.card) * X ^ V.card) := by ring
  rw [hre, Polynomial.coeff_C_mul, Polynomial.coeff_mul_X_pow']
  split_ifs with h
  · rw [Polynomial.coeff_one_add_X_pow]
    ring
  · ring

/-- **B9 · the closed form** (paper 22).  `e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν`, with
`h_ν = e_ν(φ)` the elementary symmetric functions of the displacements
`φ_c = α_c − 1` — **signless**, in any commutative ring.

*Mechanism: the move `1 + α_c z = (1+z) + φ_c z`, distributed.* -/
theorem esymmOn_shift (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn α T j
      = ∑ ν ∈ Finset.range (j + 1),
          ((T.card - ν).choose (j - ν) : R) * esymmOn (fun c => α c - 1) T ν := by
  classical
  -- group the subsets by size
  have hgroup : esymmOn α T j
      = ∑ ν ∈ Finset.range (T.card + 1),
          (if ν ≤ j then ((T.card - ν).choose (j - ν) : R) else 0)
            * esymmOn (fun c => α c - 1) T ν := by
    rw [esymmOn_shift_powerset, Finset.powerset_card_disjiUnion, Finset.sum_disjiUnion]
    refine Finset.sum_congr rfl fun ν _ => ?_
    rw [esymmOn, Finset.mul_sum]
    refine Finset.sum_congr rfl fun V hV => ?_
    rw [(Finset.mem_powersetCard.1 hV).2]
  -- and trim the range: past `j` the binomial row is absent, past `m` the family is
  rcases le_total j T.card with hjm | hmj
  · have hsub : Finset.range (j + 1) ⊆ Finset.range (T.card + 1) := by
      intro x hx
      simp only [Finset.mem_range] at hx ⊢
      omega
    rw [hgroup, ← Finset.sum_subset hsub]
    · refine Finset.sum_congr rfl fun ν hν => ?_
      rw [Finset.mem_range] at hν
      rw [if_pos (by omega)]
    · intro ν _ hν
      rw [Finset.mem_range] at hν
      rw [if_neg (by omega), zero_mul]
  · have hsub : Finset.range (T.card + 1) ⊆ Finset.range (j + 1) := by
      intro x hx
      simp only [Finset.mem_range] at hx ⊢
      omega
    rw [hgroup, Finset.sum_subset hsub]
    · refine Finset.sum_congr rfl fun ν hν => ?_
      rw [Finset.mem_range] at hν
      rw [if_pos (by omega)]
    · intro ν _ hν
      rw [Finset.mem_range] at hν
      rw [esymmOn_eq_zero_of_card_lt _ (by omega), mul_zero]

/-- **The digital theorem's leading term, made explicit.**  Splitting off
`ν = 0` (where `h_0 = 1`):

`e_j(T) − C(m,j) = Σ_{ν ≥ 1} C(m−ν, j−ν)·h_ν`,

every term of which carries at least one displacement `φ_c = α_c − 1`.  That is
why `e_j(T) ≡ C(m,j)` mod any ideal containing the displacements — CHAIN B10,
with its error term named. -/
theorem esymmOn_sub_choose (α : ι → R) (T : Finset ι) (j : ℕ) :
    esymmOn α T j - ((T.card.choose j : ℕ) : R)
      = ∑ ν ∈ Finset.Ico 1 (j + 1),
          ((T.card - ν).choose (j - ν) : R) * esymmOn (fun c => α c - 1) T ν := by
  classical
  rw [esymmOn_shift α T j, Finset.range_eq_Ico,
    Finset.sum_eq_sum_Ico_succ_bot (by omega : 0 < j + 1)]
  simp

/-! ### Cross-check: the digital congruence, re-derived

`Chain/Digital.digital_congruence` proves `φ(e_j(T)) = C(m,j)` for a ring hom
`φ` sending every domain point to `1`, by induction on the configuration.  The
closed form gives it in two lines instead — every `ν ≥ 1` term dies because
`φ(α_c − 1) = 0`.  Two independent proofs of one statement: a check, not a
duplicate (the named theorem stays `Chain/Digital`'s). -/

example {S : Type*} [CommRing S] (ψ : R →+* S) {α : ι → R} {T : Finset ι}
    (hψ : ∀ c ∈ T, ψ (α c) = 1) (j : ℕ) :
    ψ (esymmOn α T j) = ((T.card.choose j : ℕ) : S) := by
  classical
  have hsub : ψ (esymmOn α T j - ((T.card.choose j : ℕ) : R)) = 0 := by
    rw [esymmOn_shift α T j, ← esymmOn_shift α T j, esymmOn_sub_choose, map_sum]
    refine Finset.sum_eq_zero fun ν hν => ?_
    rw [Finset.mem_Ico] at hν
    -- every `ν ≥ 1` term contains a displacement, which `ψ` kills
    have hzero : ψ (esymmOn (fun c => α c - 1) T ν) = 0 := by
      rw [esymmOn_map ψ]
      refine Finset.sum_eq_zero fun V hV => ?_
      obtain ⟨hVT, hcard⟩ := Finset.mem_powersetCard.1 hV
      obtain ⟨c, hc⟩ : ∃ c, c ∈ V := Finset.card_pos.1 (by omega)
      refine Finset.prod_eq_zero hc ?_
      rw [map_sub, map_one, hψ c (hVT hc), sub_self]
    rw [map_mul, hzero, mul_zero]
  rw [map_sub] at hsub
  have := sub_eq_zero.1 hsub
  rw [this]
  simp

end TerminalLean.Chain
