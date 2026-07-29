/-
# Proxigap.Domain.FoldRecursion — the R10 keepers

Three results from `ROUTES.md` §R10, in one module.

## 1. The transfer recursion (R10.1) — the working machine

`μ_{2^{v+1}} = μ_{2^v} ⊔ ζ·μ_{2^v}`.  For `M ⊆ μ_{2^{v+1}}` put `A = M ∩ μ_{2^v}`
and `B = ζ⁻¹·(M ∖ μ_{2^v})`.  Power sums split as

```text
        p_r(M)  =  p_r(A) + ζ^r · p_r(B) ,     i.e.
        E_w M   =  E_w A + ζ⋆(E_w B)                                    (†)
```

with `⋆ = Rigidity.twist` — **the operator already in the repo**, introduced for
the `X_z = X_{ζ⋆z}` symmetry, and the same map, not a coincidence of notation.
Counting the fibre of `E_w` through the bijection `M ↦ (A,B)` gives the exact
transfer identity

```text
   N_{v+1}(m, z) = ∑_{a+b=m} ∑_{z₂ ∈ F^w} N_v(a, z − ζ⋆z₂) · N_v(b, z₂)     (T)
```

`card_fiber_coset_split`.  Every quantity is a nonnegative integer; no
characters, no analysis, no characteristic-zero embedding.  The two halves are
separated: `card_fiber_eq_card_splitPairs` is the bijection (†), and
`card_splitPairs_eq` is the regrouping by `(|A|,|B|, E_w B)`.

**This is not the FRI fold.**  `Domain/Fold.lean` quotients the domain by
`x ↦ x²` (fibres `{x,−x}`, target `powImage 2`).  This splits the domain into
subgroup and coset.  The two are the kernel and cokernel halves of the same
squaring sequence; R10.1 uses the coset side.

The `Smooth` instantiation is `Smooth.pts_split` (`μ_n = μ_{n/2} ⊔ g·μ_{n/2}`)
and `Smooth.card_fiber_fold_recursion`.

## 2. The occupancy-1 threshold (R10.2)

At the prize instance `n = 2^20`, `m = 520192`, over a field of size `2^256`, the
number of `m`-subsets is compared against `|F|^q`:

```text
        C(2^20, 520192)  <  2^{256·4096}  =  2^{2^20}            (choose_prize_lt)
        2^{256·4095}     <  C(2^20, 520192)                      (choose_prize_gt)
```

so the occupancy-1 count `C(n,m)/|F|^q` crosses `1` **between `q = 4095` and
`q = 4096`** (`occupancy_one_window`) — the sign flip is real and one grid step
wide.  The upper bound is `Nat.choose_lt_two_pow` and is an exact fit:
`256·4096 = 2^20 = n`.  The lower bound needs Stirling-grade precision
(`log₂ C ≈ 2^20 − 56.5`, while `256·4095` is only `256` below `2^20`), and is
obtained without ever evaluating a binomial:

* `choose_ratio_le` — if `s·u ≤ v·(m+1)` then `C(m+s, m+t)·u^t ≤ C(m+s, m)·v^t`,
  by induction from `Nat.choose_succ_right_eq`.  Instantiated at `u/v = 63/64`
  (`528384·63 ≤ 64·520193`) it walks the `4096` steps from the centre down to
  `m = 520192` in one application (`choose_prize_ratio`);
* `four_pow_le_choose` — the centre from below, mathlib's
  `four_pow_le_two_mul_self_mul_centralBinom` at `N = 2^19`;
* `two_pow_lt_sixtythree_pow` — the only arithmetic fact, `2^24340 < 63^4096`,
  routed through the 58-digit `2^191 ≤ 63^32` because `norm_num` will not
  evaluate powers at exponent `4096`.

**Three elaboration traps, recorded because they cost a day.**  (i) `norm_num`
on any goal containing a concrete `Nat.choose 1048576 524288` tries to *evaluate*
it — unbounded memory.  (ii) So does `ring`, which is why the numeric core is
factored out as `prize_core` with the two binomials **abstract**.  (iii) A
mismatched `exact`/`Nat.mul_le_mul_left` against these terms falls back to a
defeq check that unfolds `528384 ^ 4096`, again unbounded.  The rule that came
out of it: at these parameters, never let a numeral-normalising tactic see a
`Nat.choose` application, and never let unification bridge two syntactically
different huge-power expressions.

## 3. No crystal at the prize radius (R10.2(c))

`v₂(520192) = 12` — `520192 = 2^12 · 127`.  Any union of `μ_d`-blocks with
`2^13 ∣ d` has cardinality divisible by `2^13`, so **no such union has
cardinality `520192`**: the prize radius is crystal-incompatible for every block
size above the occupancy threshold `q = 4096 = 2^12`.  `Smooth.no_crystal_of_dvd`
is the general statement, `Smooth.no_crystal_prize_radius` the instance.

This is what max-at-zero leaves behind.  The narrow form of claim A is false;
the form that survived the sweep is *"the argmax of `N_v(m,·)` is a crystal
orbit"*.  That form has **no witness to offer at the prize radius**, because
there is no crystal there at all — the obstruction is **support**, not
cancellation, and that is a failure mode no `√`-cancellation argument produces.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `R10`, `DEEP.BIRTHDAY.PREFACTOR`.*
-/
import Proxigap.Domain.Basic
import Proxigap.Domain.Vanishing
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Choose.Bounds

namespace Proxigap.Domain

open Finset

/-! ## 1. The transfer recursion -/

section Transfer

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The pair set of the coset split: `(A,B)` with `A, B ⊆ D₁`, `|A| + |B| = m`,
and `E_w A + ζ⋆(E_w B) = z`. -/
def splitPairs (D₁ : Finset F) (ζ : F) (m w : ℕ) (z : Fin w → F) :
    Finset (Finset F × Finset F) :=
  (D₁.powerset ×ˢ D₁.powerset).filter
    (fun p => p.1.card + p.2.card = m ∧
      Rigidity.Ew w p.1 + Rigidity.twist ζ (Rigidity.Ew w p.2) = z)

omit [Fintype F] in
/-- **The coset split is a bijection.**  `M ↦ (M ∩ D₁, ζ⁻¹·(M ∖ D₁))` matches the
`m`-subsets of `D₁ ⊔ ζ·D₁` with syndrome `z` against the split pairs.  The
content is `(†)`: `E_w M = E_w A + ζ⋆(E_w B)`. -/
theorem card_fiber_eq_card_splitPairs {D₁ : Finset F} {ζ : F} (hζ : ζ ≠ 0)
    (hdisj : Disjoint D₁ (D₁.image (fun a => ζ * a))) (m w : ℕ) (z : Fin w → F) :
    (Rigidity.fiber (D₁ ∪ D₁.image (fun a => ζ * a)) m w z).card
      = (splitPairs D₁ ζ m w z).card := by
  classical
  have hinj : ∀ S : Finset F, (S.image (fun a => ζ * a)).card = S.card := fun S =>
    Finset.card_image_of_injOn fun x _ y _ h => mul_left_cancel₀ hζ h
  have hinj' : ∀ S : Finset F, (S.image (fun a => ζ⁻¹ * a)).card = S.card := fun S =>
    Finset.card_image_of_injOn fun x _ y _ h => mul_left_cancel₀ (inv_ne_zero hζ) h
  have hround : ∀ S : Finset F, (S.image (fun a => ζ⁻¹ * a)).image (fun a => ζ * a) = S := by
    intro S
    rw [Finset.image_image]
    have h : (fun a => ζ * a) ∘ (fun a => ζ⁻¹ * a) = (id : F → F) := by
      funext a; simp [Function.comp, ← mul_assoc, mul_inv_cancel₀ hζ]
    rw [h, Finset.image_id]
  refine Finset.card_bij'
    (fun M _ => (M ∩ D₁, (M \ D₁).image (fun a => ζ⁻¹ * a)))
    (fun p _ => p.1 ∪ p.2.image (fun a => ζ * a)) ?_ ?_ ?_ ?_
  · -- the split pair is a split pair
    intro M hM
    rw [Rigidity.fiber, mem_filter, mem_powersetCard] at hM
    obtain ⟨⟨hMD, hMcard⟩, hMEw⟩ := hM
    have hsub : M \ D₁ ⊆ D₁.image (fun a => ζ * a) := by
      intro x hx
      rcases Finset.mem_union.mp (hMD (Finset.mem_sdiff.mp hx).1) with h | h
      · exact absurd h (Finset.mem_sdiff.mp hx).2
      · exact h
    have hBsub : (M \ D₁).image (fun a => ζ⁻¹ * a) ⊆ D₁ := by
      intro x hx
      obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp (hsub hy)
      simpa [← mul_assoc, inv_mul_cancel₀ hζ] using ht
    have hsplit : M ∩ D₁ ∪ M \ D₁ = M := by
      ext x
      simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff]
      tauto
    have hdis : Disjoint (M ∩ D₁) (M \ D₁) :=
      Finset.disjoint_left.mpr fun x hx hx' =>
        (Finset.mem_sdiff.mp hx').2 (Finset.mem_inter.mp hx).2
    rw [splitPairs, mem_filter, Finset.mem_product, Finset.mem_powerset,
      Finset.mem_powerset]
    refine ⟨⟨Finset.inter_subset_right, hBsub⟩, ?_, ?_⟩
    · show (M ∩ D₁).card + ((M \ D₁).image (fun a => ζ⁻¹ * a)).card = m
      rw [hinj' (M \ D₁), ← Finset.card_union_of_disjoint hdis, hsplit, hMcard]
    · show Rigidity.Ew w (M ∩ D₁)
          + Rigidity.twist ζ (Rigidity.Ew w ((M \ D₁).image (fun a => ζ⁻¹ * a))) = z
      rw [← Rigidity.Ew_image_smul hζ, hround, ← Ew_union hdis, hsplit, hMEw]
  · -- and conversely
    intro p hp
    rw [splitPairs, mem_filter, Finset.mem_product, Finset.mem_powerset,
      Finset.mem_powerset] at hp
    obtain ⟨⟨h1, h2⟩, hcard, hEw⟩ := hp
    have hd : Disjoint p.1 (p.2.image (fun a => ζ * a)) :=
      Finset.disjoint_of_subset_left h1
        (Finset.disjoint_of_subset_right (Finset.image_subset_image h2) hdisj)
    rw [Rigidity.fiber, mem_filter, mem_powersetCard]
    refine ⟨⟨Finset.union_subset (h1.trans Finset.subset_union_left)
        ((Finset.image_subset_image h2).trans Finset.subset_union_right), ?_⟩, ?_⟩
    · rw [Finset.card_union_of_disjoint hd, hinj, hcard]
    · rw [Ew_union hd, Rigidity.Ew_image_smul hζ, hEw]
  · -- left inverse
    intro M hM
    simp only [hround]
    ext x
    simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff]
    tauto
  · -- right inverse
    intro p hp
    rw [splitPairs, mem_filter, Finset.mem_product, Finset.mem_powerset,
      Finset.mem_powerset] at hp
    obtain ⟨⟨h1, h2⟩, -, -⟩ := hp
    have hd : Disjoint p.1 (p.2.image (fun a => ζ * a)) :=
      Finset.disjoint_of_subset_left h1
        (Finset.disjoint_of_subset_right (Finset.image_subset_image h2) hdisj)
    have hZ : Disjoint (p.2.image (fun a => ζ * a)) D₁ :=
      (Finset.disjoint_of_subset_right (Finset.image_subset_image h2) hdisj).symm
    have e1 : (p.1 ∪ p.2.image (fun a => ζ * a)) ∩ D₁ = p.1 := by
      rw [Finset.union_inter_distrib_right, Finset.inter_eq_left.mpr h1,
        Finset.disjoint_iff_inter_eq_empty.mp hZ, Finset.union_empty]
    have e2 : (p.1 ∪ p.2.image (fun a => ζ * a)) \ D₁ = p.2.image (fun a => ζ * a) := by
      rw [Finset.union_sdiff_distrib, Finset.sdiff_eq_empty_iff_subset.mpr h1,
        Finset.empty_union, Finset.sdiff_eq_self_iff_disjoint.mpr hZ]
    have e3 : (p.2.image (fun a => ζ * a)).image (fun a => ζ⁻¹ * a) = p.2 := by
      rw [Finset.image_image]
      have h : (fun a => ζ⁻¹ * a) ∘ (fun a => ζ * a) = (id : F → F) := by
        funext a; simp [Function.comp, ← mul_assoc, inv_mul_cancel₀ hζ]
      rw [h, Finset.image_id]
    rw [Prod.ext_iff]
    exact ⟨e1, by rw [e2, e3]⟩

/-- **The regrouping.**  Sorting the split pairs by `(|A|, |B|, E_w B)` turns the
pair count into the transfer sum. -/
theorem card_splitPairs_eq {D₁ : Finset F} (ζ : F) (m w : ℕ) (z : Fin w → F) :
    (splitPairs D₁ ζ m w z).card
      = ∑ p ∈ Finset.antidiagonal m, ∑ z₂ : Fin w → F,
          (Rigidity.fiber D₁ p.1 w (z - Rigidity.twist ζ z₂)).card
            * (Rigidity.fiber D₁ p.2 w z₂).card := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise
      (f := fun q : Finset F × Finset F => ((q.1.card, q.2.card), Rigidity.Ew w q.2))
      (t := (Finset.antidiagonal m) ×ˢ (Finset.univ : Finset (Fin w → F)))
      (fun q hq => Finset.mem_product.mpr
        ⟨Finset.mem_antidiagonal.mpr (Finset.mem_filter.mp hq).2.1, Finset.mem_univ _⟩),
    Finset.sum_product]
  refine Finset.sum_congr rfl fun p hp => Finset.sum_congr rfl fun z₂ _ => ?_
  obtain ⟨a, b⟩ := p
  have hab : a + b = m := Finset.mem_antidiagonal.mp hp
  have hset : (splitPairs D₁ ζ m w z).filter
        (fun q => ((q.1.card, q.2.card), Rigidity.Ew w q.2) = ((a, b), z₂))
      = (Rigidity.fiber D₁ a w (z - Rigidity.twist ζ z₂))
          ×ˢ (Rigidity.fiber D₁ b w z₂) := by
    ext q
    simp only [splitPairs, Finset.mem_filter, Finset.mem_product, Finset.mem_powerset,
      Rigidity.fiber, Finset.mem_powersetCard, Prod.mk.injEq]
    constructor
    · rintro ⟨⟨⟨hq1, hq2⟩, -, hEw⟩, ⟨hc1, hc2⟩, hz2⟩
      have hEw1 : Rigidity.Ew w q.1 = z - Rigidity.twist ζ z₂ := by
        rw [eq_sub_iff_add_eq, ← hz2]; exact hEw
      exact ⟨⟨⟨hq1, hc1⟩, hEw1⟩, ⟨hq2, hc2⟩, hz2⟩
    · rintro ⟨⟨⟨hq1, hc1⟩, hEw1⟩, ⟨hq2, hc2⟩, hz2⟩
      exact ⟨⟨⟨hq1, hq2⟩, by omega, by rw [hEw1, hz2, sub_add_cancel]⟩, ⟨hc1, hc2⟩, hz2⟩
  rw [hset, Finset.card_product]

/-- **THE TRANSFER RECURSION (R10.1, `(T)`).**

```text
   N_{v+1}(m, z) = ∑_{a+b=m} ∑_{z₂}  N_v(a, z − ζ⋆z₂) · N_v(b, z₂) .
```

Exact, elementary, and entirely inside `ℤ_{≥0}`: the syndrome fibre count of the
doubled domain is a positive bilinear expression in the fibre counts of the
half. -/
theorem card_fiber_coset_split {D₁ : Finset F} {ζ : F} (hζ : ζ ≠ 0)
    (hdisj : Disjoint D₁ (D₁.image (fun a => ζ * a))) (m w : ℕ) (z : Fin w → F) :
    (Rigidity.fiber (D₁ ∪ D₁.image (fun a => ζ * a)) m w z).card
      = ∑ p ∈ Finset.antidiagonal m, ∑ z₂ : Fin w → F,
          (Rigidity.fiber D₁ p.1 w (z - Rigidity.twist ζ z₂)).card
            * (Rigidity.fiber D₁ p.2 w z₂).card := by
  rw [card_fiber_eq_card_splitPairs hζ hdisj, card_splitPairs_eq]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- The half-domain `μ_{n/2}` is the `0`-th block of size `n/2`, and the coset is
its translate by `g`. -/
theorem block_one_eq_image (_hv : 1 ≤ D.v) :
    D.block (D.blockCount 2) 1 = (D.block (D.blockCount 2) 0).image (fun a => D.g * a) := by
  rw [Smooth.block, Smooth.block, Finset.image_image]
  refine Finset.image_congr fun i _ => ?_
  rw [Function.comp_apply, ← pow_succ']
  congr 1
  omega

omit [Fintype F] in
/-- **The coset split** `μ_n = μ_{n/2} ⊔ g·μ_{n/2}`. -/
theorem pts_split (hv : 1 ≤ D.v) :
    D.pts = D.block (D.blockCount 2) 0 ∪ (D.block (D.blockCount 2) 0).image (fun a => D.g * a) := by
  have h2 : (2 : ℕ) ∣ D.n := by rw [Smooth.n]; exact dvd_pow_self 2 (by omega)
  have hh : D.blockCount (D.blockCount 2) = 2 := by
    rw [Smooth.blockCount, Smooth.blockCount, Nat.div_div_self h2 D.n_ne_zero]
  have hhdvd : D.blockCount 2 ∣ D.n := ⟨2, (D.blockCount_mul h2).symm⟩
  have hmul : D.blockCount 2 * 2 = D.n := D.blockCount_mul h2
  rw [← D.block_one_eq_image hv]
  refine Finset.Subset.antisymm ?_ ?_
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    have hin : i < D.n := Finset.mem_range.mp hi
    rcases Nat.even_or_odd i with ⟨c, hc⟩ | ⟨c, hc⟩
    · refine Finset.mem_union_left _ (Finset.mem_image.mpr ⟨c, Finset.mem_range.mpr ?_, ?_⟩)
      · omega
      · congr 1; rw [hh]; omega
    · refine Finset.mem_union_right _ (Finset.mem_image.mpr ⟨c, Finset.mem_range.mpr ?_, ?_⟩)
      · omega
      · congr 1; rw [hh]; omega
  · exact Finset.union_subset (D.block_subset_pts _ _) (D.block_subset_pts _ _)

/-- **THE FOLD RECURSION on a smooth domain.**  The syndrome fibre count of
`μ_n` is the transfer of the fibre counts of `μ_{n/2}`. -/
theorem card_fiber_fold_recursion (hv : 1 ≤ D.v) (m w : ℕ) (z : Fin w → F) :
    (Rigidity.fiber D.pts m w z).card
      = ∑ p ∈ Finset.antidiagonal m, ∑ z₂ : Fin w → F,
          (Rigidity.fiber (D.block (D.blockCount 2) 0) p.1 w
              (z - Rigidity.twist D.g z₂)).card
            * (Rigidity.fiber (D.block (D.blockCount 2) 0) p.2 w z₂).card := by
  have h2 : (2 : ℕ) ∣ D.n := by rw [Smooth.n]; exact dvd_pow_self 2 (by omega)
  have hh : D.blockCount (D.blockCount 2) = 2 := by
    rw [Smooth.blockCount, Smooth.blockCount, Nat.div_div_self h2 D.n_ne_zero]
  have hhdvd : D.blockCount 2 ∣ D.n := ⟨2, (D.blockCount_mul h2).symm⟩
  have hdisj : Disjoint (D.block (D.blockCount 2) 0)
      ((D.block (D.blockCount 2) 0).image (fun a => D.g * a)) := by
    rw [← D.block_one_eq_image hv]
    exact D.block_disjoint hhdvd (by omega) (by omega) (by omega)
  rw [D.pts_split hv]
  exact card_fiber_coset_split D.g_ne_zero hdisj m w z

end Smooth

end Transfer

/-! ## 2. The occupancy-1 threshold -/

section Occupancy

/-- **The monotone ratio bound.**  If `s·u ≤ v·(m+1)` then walking `t` steps from
`m` towards the centre costs at most `(v/u)^t`:
`C(m+s, m+t) · u^t ≤ C(m+s, m) · v^t`. -/
theorem choose_ratio_le (m s u v : ℕ) (hr : s * u ≤ v * (m + 1)) : ∀ t : ℕ,
    Nat.choose (m + s) (m + t) * u ^ t ≤ Nat.choose (m + s) m * v ^ t
  | 0 => by simp
  | (t + 1) => by
    have IH := choose_ratio_le m s u v hr t
    have hrec : Nat.choose (m + s) (m + t + 1) * (m + t + 1)
        = Nat.choose (m + s) (m + t) * (m + s - (m + t)) :=
      Nat.choose_succ_right_eq (m + s) (m + t)
    have hstep : (m + s - (m + t)) * u ≤ v * (m + t + 1) :=
      le_trans (Nat.mul_le_mul_right u (by omega)) (le_trans hr (Nat.mul_le_mul_left v (by omega)))
    have key : (Nat.choose (m + s) (m + t + 1) * u ^ (t + 1)) * (m + t + 1)
        ≤ (Nat.choose (m + s) m * v ^ (t + 1)) * (m + t + 1) := by
      calc (Nat.choose (m + s) (m + t + 1) * u ^ (t + 1)) * (m + t + 1)
          = (Nat.choose (m + s) (m + t + 1) * (m + t + 1)) * u ^ (t + 1) := by ring
        _ = (Nat.choose (m + s) (m + t) * (m + s - (m + t))) * u ^ (t + 1) := by rw [hrec]
        _ = (Nat.choose (m + s) (m + t) * u ^ t) * ((m + s - (m + t)) * u) := by ring
        _ ≤ (Nat.choose (m + s) m * v ^ t) * ((m + s - (m + t)) * u) :=
            Nat.mul_le_mul_right _ IH
        _ ≤ (Nat.choose (m + s) m * v ^ t) * (v * (m + t + 1)) :=
            Nat.mul_le_mul_left _ hstep
        _ = (Nat.choose (m + s) m * v ^ (t + 1)) * (m + t + 1) := by ring
    exact Nat.le_of_mul_le_mul_right key (by omega)

/-- The prize-instance walk at ratio `64/63` (`528384·63 ≤ 64·520193`). -/
theorem choose_prize_ratio :
    Nat.choose 1048576 524288 * 63 ^ 4096 ≤ Nat.choose 1048576 520192 * 64 ^ 4096 := by
  have e1 : (520192 + 528384 : ℕ) = 1048576 := by norm_num
  have e2 : (520192 + 4096 : ℕ) = 524288 := by norm_num
  have h := choose_ratio_le 520192 528384 63 64 (by norm_num) 4096
  rw [e1, e2] at h
  exact h

/-- **Occupancy 1, upper end.**  `C(2^20, 520192) < 2^{2^20} = |F|^{4096}` for
`|F| = 2^256`, since `256 · 4096 = 2^20` on the nose. -/
theorem choose_prize_lt : Nat.choose 1048576 520192 < 2 ^ 1048576 :=
  Nat.choose_lt_two_pow _ _ (by norm_num)

/-- The central coefficient from below: `4^N ≤ 2N · C(2N,N)` at `N = 2^19`. -/
theorem four_pow_le_choose : (4 : ℕ) ^ 524288 ≤ 2 ^ 20 * Nat.choose 1048576 524288 := by
  have hcb : Nat.centralBinom 524288 = Nat.choose 1048576 524288 := by
    rw [Nat.centralBinom, show (2 * 524288 : ℕ) = 1048576 from by norm_num]
  have h : (4 : ℕ) ^ 524288 ≤ 2 * 524288 * Nat.centralBinom 524288 :=
    Nat.four_pow_le_two_mul_self_mul_centralBinom 524288 (by norm_num)
  rw [hcb] at h
  calc (4 : ℕ) ^ 524288 ≤ 2 * 524288 * Nat.choose 1048576 524288 := h
    _ = 2 ^ 20 * Nat.choose 1048576 524288 := by congr 1

/-- `63^32 ≥ 2^191`, hence `63^4096 ≥ 2^24448 > 2^24340`.  Stated through a
58-digit comparison: `norm_num` refuses to evaluate powers at exponent 4096. -/
theorem two_pow_lt_sixtythree_pow : (2 : ℕ) ^ 24340 < 63 ^ 4096 := by
  have h1 : (2 : ℕ) ^ 191 ≤ 63 ^ 32 := by norm_num
  calc (2 : ℕ) ^ 24340 < 2 ^ 24448 := Nat.pow_lt_pow_right (by norm_num) (by norm_num)
    _ = (2 ^ 191) ^ 128 := by rw [← pow_mul]
    _ ≤ (63 ^ 32) ^ 128 := Nat.pow_le_pow_left h1 128
    _ = 63 ^ 4096 := by rw [← pow_mul]

/-- **The numeric core of the lower bound**, with the two binomials kept
**abstract**: `ring` evaluates a concrete `Nat.choose` numeral if it can see one,
which at these parameters is fatal. -/
theorem prize_core {A B : ℕ} (hA : (4 : ℕ) ^ 524288 ≤ 2 ^ 20 * A)
    (hR : A * 63 ^ 4096 ≤ B * 64 ^ 4096) : ¬ (B ≤ 2 ^ 1048320) := by
  intro hle
  have h4 : (4 : ℕ) ^ 524288 = 2 ^ 1048576 := by
    rw [show (4 : ℕ) = 2 ^ 2 from by norm_num, ← pow_mul]
  have hsplit : (2 : ℕ) ^ 20 * (2 ^ 1048320 * 64 ^ 4096) = 2 ^ 1048576 * 2 ^ 24340 := by
    rw [show (64 : ℕ) = 2 ^ 6 from by norm_num, ← pow_mul, ← pow_add, ← pow_add, ← pow_add]
  have hbig : (2 : ℕ) ^ 1048576 * 63 ^ 4096 ≤ 2 ^ 1048576 * 2 ^ 24340 := by
    calc (2 : ℕ) ^ 1048576 * 63 ^ 4096
        = 4 ^ 524288 * 63 ^ 4096 := by rw [h4]
      _ ≤ (2 ^ 20 * A) * 63 ^ 4096 := Nat.mul_le_mul_right _ hA
      _ = 2 ^ 20 * (A * 63 ^ 4096) := by ring
      _ ≤ 2 ^ 20 * (B * 64 ^ 4096) := Nat.mul_le_mul_left _ hR
      _ ≤ 2 ^ 20 * (2 ^ 1048320 * 64 ^ 4096) :=
          Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hle)
      _ = 2 ^ 1048576 * 2 ^ 24340 := hsplit
  have hfin : (63 : ℕ) ^ 4096 ≤ 2 ^ 24340 :=
    Nat.le_of_mul_le_mul_left hbig (pow_pos (by norm_num) 1048576)
  exact absurd hfin (Nat.not_le.mpr two_pow_lt_sixtythree_pow)

/-- **Occupancy 1, lower end.**  `2^{2^20 − 256} < C(2^20, 520192)`. -/
theorem choose_prize_gt : 2 ^ 1048320 < Nat.choose 1048576 520192 :=
  Nat.not_le.mp (prize_core four_pow_le_choose choose_prize_ratio)

/-- **The sign flip is one grid step wide.** -/
theorem occupancy_one_window :
    2 ^ (256 * 4095) < Nat.choose 1048576 520192 ∧
      Nat.choose 1048576 520192 < 2 ^ (256 * 4096) := by
  rw [show (256 * 4095 : ℕ) = 1048320 from by norm_num,
    show (256 * 4096 : ℕ) = 1048576 from by norm_num]
  exact ⟨choose_prize_gt, choose_prize_lt⟩

end Occupancy

/-! ## 3. No crystal at the prize radius -/

section NoCrystal

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-- A union of `μ_d`-blocks has cardinality `|J|·d`. -/
theorem card_biUnion_block {d : ℕ} (hd : d ∣ D.n) {J : Finset ℕ}
    (hJ : ∀ j ∈ J, j < D.blockCount d) :
    (J.biUnion (D.block d)).card = J.card * d := by
  rw [Finset.card_biUnion fun a ha b hb hab =>
    D.block_disjoint hd (hJ a ha) (hJ b hb) hab]
  rw [Finset.sum_congr rfl fun j hj => D.card_block hd (hJ j hj), Finset.sum_const,
    smul_eq_mul]

/-- **No crystal at a radius whose 2-adic valuation is too small.**  If `e ∣ d`
and `e ∤ r`, then no union of `μ_d`-blocks has cardinality `r`. -/
theorem no_crystal_of_dvd {d e r : ℕ} (hd : d ∣ D.n) (hed : e ∣ d) (her : ¬ e ∣ r)
    {J : Finset ℕ} (hJ : ∀ j ∈ J, j < D.blockCount d) :
    (J.biUnion (D.block d)).card ≠ r := by
  intro hcard
  rw [D.card_biUnion_block hd hJ] at hcard
  exact her (hcard ▸ Dvd.dvd.mul_left hed J.card)

/-- `520192 = 2^12 · 127`, so `2^13 ∤ 520192`. -/
theorem two_pow_thirteen_not_dvd : ¬ (2 : ℕ) ^ 13 ∣ 520192 := by
  norm_num

/-- **THE PRIZE RADIUS IS CRYSTAL-INCOMPATIBLE.**  `v₂(520192) = 12`, so for
every block size `d` divisible by `2^13` — i.e. every `d` strictly above the
occupancy threshold `q = 4096 = 2^12` — no union of `μ_d`-blocks has cardinality
`520192`.  `N(0)` therefore carries no crystalline witness at the prize radius:
the obstruction is **support**, not cancellation. -/
theorem no_crystal_prize_radius {d : ℕ} (hd : d ∣ D.n) (h13 : (2 : ℕ) ^ 13 ∣ d)
    {J : Finset ℕ} (hJ : ∀ j ∈ J, j < D.blockCount d) :
    (J.biUnion (D.block d)).card ≠ 520192 :=
  D.no_crystal_of_dvd hd h13 two_pow_thirteen_not_dvd hJ

end Smooth

end NoCrystal

/-! ## The crystal fraction is never integral

`no_crystal_prize_radius` is an instance of a *universal* arithmetic fact about
the rate-½ band, and it is worth having in that form: the pure-block branch of
`Anchored`'s two-branch law is empty at **every** radius, not only the prize's. -/

section CrystalFraction

/-- **PERFECT CRYSTALLINITY IS ARITHMETICALLY IMPOSSIBLE AT EVERY RATE-½ RADIUS.**

At rate `½` on the `2`-power domain `n = 2^{v+1}`, the band width at radius `j`
is `q = n/2 − j = 2^v − j`.  For **every** `j ≥ 1` the block scale `d0 q` fails
to divide `j`:

```text
        1 ≤ j < 2^v   ⟹   d0 (2^v − j) ∤ j
```

so `no_crystal_of_dvd` fires at every radius.  The proof is the trapped
inequality `q < d0 q ≤ 2^v`: `d0 q = 2^{⌊log₂q⌋+1}` is a power of two, and
`q < 2^v` pins its exponent at `≤ v`, so it divides `2^v`; were it also to divide
`j` it would divide the difference `2^v − j = q`, and a *positive* `q` strictly
below `d0 q` is not divisible by it.

`no_crystal_prize_radius` is the case `v = 19`, `j = 520192` (`q = 4096`,
`d0 q = 2^13`); `two_pow_thirteen_not_dvd_of_crystal_fraction` re-derives its
arithmetic core from here. -/
theorem crystal_fraction_never_integral {v j : ℕ} (hj : 0 < j) (hjv : j < 2 ^ v) :
    ¬ d0 (2 ^ v - j) ∣ j := by
  intro hdvd
  have hqpos : 0 < 2 ^ v - j := by omega
  have hqlt : 2 ^ v - j < 2 ^ v := by omega
  have hlow : 2 ^ Nat.log 2 (2 ^ v - j) ≤ 2 ^ v - j := Nat.pow_log_le_self 2 hqpos.ne'
  have hsv : Nat.log 2 (2 ^ v - j) + 1 ≤ v := by
    by_contra hcon
    have hle : (2 : ℕ) ^ v ≤ 2 ^ Nat.log 2 (2 ^ v - j) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hdn : d0 (2 ^ v - j) ∣ 2 ^ v := by rw [d0]; exact pow_dvd_pow 2 hsv
  have hdq : d0 (2 ^ v - j) ∣ 2 ^ v - j := Nat.dvd_sub hdn hdvd
  have h1 := Nat.le_of_dvd hqpos hdq
  have h2 := lt_d0 (2 ^ v - j)
  omega

/-- The prize radius as the instance `v = 19`, `j = 520192`: `d0 4096 = 2^13`,
so `Smooth.two_pow_thirteen_not_dvd` is not a numerical accident but the
universal law evaluated. -/
theorem two_pow_thirteen_not_dvd_of_crystal_fraction : ¬ (2 : ℕ) ^ 13 ∣ 520192 := by
  have hlog : Nat.log 2 4096 = 12 :=
    Nat.log_eq_of_pow_le_of_lt_pow (by norm_num) (by norm_num)
  have hd : d0 (2 ^ 19 - 520192) = 2 ^ 13 := by norm_num [d0, hlog]
  have h := crystal_fraction_never_integral (v := 19) (j := 520192) (by norm_num) (by norm_num)
  rwa [hd] at h

end CrystalFraction

end Proxigap.Domain
