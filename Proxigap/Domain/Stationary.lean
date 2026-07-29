/-
# Proxigap.Domain.Stationary — the crystal is the set of stationary states

The syndrome map is *equivariant* for the rotation action of `μ_n` on itself:
translating exponents by `s` (equivalently, multiplying the point set by `g^s`)
multiplies the `r`-th power sum by `g^{rs}`,

```text
        p_r(g^s · M)  =  g^{rs} · p_r(M) ,                       (psumExp_shift)
```

which is `Rigidity.Ew_image_smul` in exponent coordinates.  So the rotation acts
on syndrome space by a diagonal character, and one may ask which `M` are
**stationary**: fixed by the rotation up to a single global phase.

**The phase is forced to be trivial.**  With the *full* syndrome vector — orders
`r = 0, …, n−1`, and `r = 0` included — the order-`0` component is `|M|`, which
is nonzero for nonempty `M`; so `λ = g^{0·s} = 1`.  There is no room for a
nontrivial phase, and "stationary up to a phase" collapses to "stationary".

**And stationary means crystalline.**  The full syndrome determines the set
(`syndrome_injOn`, by Fourier inversion — `Isodual.dft_dft`, `F² = n·refl`), so

```text
   (∀ r < n, p_r(g^s·M) = p_r(M))  ↔  g^s·M = M  ↔  M is a union of ⟨g^s⟩-orbits
```

(`stationary_iff_shift_eq`, `shift_eq_iff_orbit`).  That is the crystal
classification of `Proxigap.Domain.Crystal` re-derived *dynamically*: there the
coset-union structure came from PTE rigidity in char 0, here it is exactly the
fixed-point set of the rotation action on syndrome space.  `crystal_eq_stationary`
is the statement in one line.

The Fourier reading: `p_r(M) = 1̂_M(r)`, and the condition `g^{rs} = 1` on the
Fourier support of `1_M` says the support lies in the annihilator of `⟨s⟩`, which
by duality is exactly invariance of `1_M` under translation by `⟨s⟩`.  The
"stationary states" costume and the finite-abelian support/translation duality
are the same statement; this module proves it in the form the rest of the corpus
consumes.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `PAIRSEP.CERTIFICATE.THM` (sibling), the crystal classification.*
-/
import Proxigap.Domain.Isodual

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- The indicator of a set of exponents, as a coefficient vector. -/
def expInd (M : Finset ℕ) : ℕ → F := fun i => if i ∈ M then 1 else 0

variable (D : Smooth F)

namespace Smooth

/-! ## 1. Indicators, syndromes, and the rotation -/

/-- The `r`-th power sum of the point set `{g^a : a ∈ M}`. -/
def psumExp (M : Finset ℕ) (r : ℕ) : F := ∑ a ∈ M, D.g ^ (a * r)

omit [DecidableEq F] in
/-- `g^x` only sees `x` mod `n`, also through a product. -/
theorem pow_mul_mod (a r : ℕ) : D.g ^ (a % D.n * r) = D.g ^ (a * r) := by
  have h : a * r = D.n * (a / D.n * r) + a % D.n * r := by
    conv_lhs => rw [← Nat.div_add_mod a D.n]
    ring
  rw [h, pow_add, pow_mul D.g D.n (a / D.n * r), D.pow_n, one_pow, one_mul]

omit [DecidableEq F] in
/-- The syndrome vector is the DFT of the indicator: `p_r(M) = 1̂_M(r)`. -/
theorem dft_ind {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (r : ℕ) :
    D.dft (expInd M) r = D.psumExp M r := by
  rw [Smooth.dft, Smooth.psumExp, ← Finset.sum_filter_add_sum_filter_not
    (Finset.range D.n) (fun i => i ∈ M) (fun i => expInd M i * D.g ^ (i * r))]
  have h1 : ∑ i ∈ (Finset.range D.n).filter (fun i => i ∈ M),
      expInd M i * D.g ^ (i * r) = ∑ a ∈ M, D.g ^ (a * r) := by
    rw [Finset.filter_mem_eq_inter, Finset.inter_eq_right.mpr hM]
    exact Finset.sum_congr rfl fun a ha => by simp [expInd, ha]
  have h2 : ∑ i ∈ (Finset.range D.n).filter (fun i => ¬ i ∈ M),
      expInd M i * D.g ^ (i * r) = 0 :=
    Finset.sum_eq_zero fun i hi => by
      simp [expInd, (Finset.mem_filter.mp hi).2]
  rw [h1, h2, add_zero]

/-- **Rotation of the exponent set**: `shift s M` is the exponent set of
`g^s · {g^a : a ∈ M}`. -/
def shift (s : ℕ) (M : Finset ℕ) : Finset ℕ := M.image (fun a => (a + s) % D.n)

omit [DecidableEq F] in
theorem shift_subset (s : ℕ) (M : Finset ℕ) : D.shift s M ⊆ Finset.range D.n := by
  intro x hx
  obtain ⟨a, -, rfl⟩ := Finset.mem_image.mp hx
  exact Finset.mem_range.mpr (Nat.mod_lt _ D.n_pos)

omit [DecidableEq F] in
/-- Rotation is injective on exponents below `n`. -/
theorem shift_injOn (s : ℕ) {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) :
    Set.InjOn (fun a => (a + s) % D.n) (M : Set ℕ) := by
  intro a ha b hb hab
  have hab' : (a + s) % D.n = (b + s) % D.n := hab
  have hA : a < D.n := Finset.mem_range.mp (hM ha)
  have hB : b < D.n := Finset.mem_range.mp (hM hb)
  have hga : D.g ^ ((a + s) % D.n) = D.g ^ (a + s) := D.pow_mod _
  have hgb : D.g ^ ((b + s) % D.n) = D.g ^ (b + s) := D.pow_mod _
  have : D.g ^ (a + s) = D.g ^ (b + s) := by rw [← hga, ← hgb, hab']
  rw [pow_add, pow_add] at this
  have hgs : D.g ^ s ≠ 0 := pow_ne_zero _ D.g_ne_zero
  exact D.isRoot'.pow_inj hA hB (mul_right_cancel₀ hgs this)

omit [DecidableEq F] in
@[simp] theorem card_shift (s : ℕ) {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) :
    (D.shift s M).card = M.card :=
  Finset.card_image_of_injOn (D.shift_injOn s hM)

omit [DecidableEq F] in
/-- **THE EQUIVARIANCE.**  `p_r(g^s·M) = g^{rs}·p_r(M)` — the exponent-coordinate
form of `Rigidity.Ew_image_smul`.  The rotation acts on syndrome space by the
diagonal character `r ↦ g^{rs}`. -/
theorem psumExp_shift {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (s r : ℕ) :
    D.psumExp (D.shift s M) r = D.g ^ (s * r) * D.psumExp M r := by
  rw [Smooth.psumExp, Smooth.shift, Finset.sum_image (D.shift_injOn s hM),
    Smooth.psumExp, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [D.pow_mul_mod, add_mul, pow_add]
  ring

/-! ## 2. The full syndrome determines the set -/

/-- Fourier inversion: two coefficient vectors with equal transforms agree below
`n`.  This is `Isodual.dft_dft` (`F² = n·refl`) plus `(n : F) ≠ 0`. -/
theorem dft_injOn {c c' : ℕ → F} (h : ∀ r < D.n, D.dft c r = D.dft c' r) :
    ∀ i < D.n, c i = c' i := by
  intro i hi
  have hl : D.refl i < D.n := D.refl_lt
  have hstep : D.dft (D.dft c) (D.refl i) = D.dft (D.dft c') (D.refl i) := by
    rw [Smooth.dft, Smooth.dft]
    exact Finset.sum_congr rfl fun j hj => by
      rw [h j (Finset.mem_range.mp hj)]
  rw [D.dft_dft c hl, D.dft_dft c' hl, D.refl_refl hi] at hstep
  exact mul_left_cancel₀ D.natCast_n_ne_zero hstep

/-- **The full syndrome is a complete invariant.**  Two exponent sets inside
`range n` with the same power sums at every order `r < n` are equal. -/
theorem syndrome_injOn {M M' : Finset ℕ} (hM : M ⊆ Finset.range D.n)
    (hM' : M' ⊆ Finset.range D.n) (h : ∀ r < D.n, D.psumExp M r = D.psumExp M' r) :
    M = M' := by
  have hdft : ∀ r < D.n, D.dft (expInd M) r = D.dft (expInd M') r := by
    intro r hr
    rw [D.dft_ind hM, D.dft_ind hM', h r hr]
  have hind := D.dft_injOn hdft
  refine Finset.ext fun a => ?_
  by_cases ha : a < D.n
  · have := hind a ha
    by_cases h1 : a ∈ M <;> by_cases h2 : a ∈ M' <;>
      simp_all [expInd, one_ne_zero]
  · constructor
    · intro h1; exact absurd (Finset.mem_range.mp (hM h1)) ha
    · intro h1; exact absurd (Finset.mem_range.mp (hM' h1)) ha

/-! ## 3. Stationary = crystalline -/

/-- **THE STATIONARITY IDENTITY.**  A set is stationary for the rotation by `g^s`
— its full syndrome vector is fixed — exactly when the set itself is fixed.

There is no room for a global phase: the order-`0` component of the syndrome is
`|M|`, so the phase would have to be `g^0 = 1`. -/
theorem stationary_iff_shift_eq {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (s : ℕ) :
    (∀ r < D.n, D.psumExp (D.shift s M) r = D.psumExp M r) ↔ D.shift s M = M := by
  constructor
  · intro h
    exact D.syndrome_injOn (D.shift_subset s M) hM h
  · intro h r _
    rw [h]

omit [DecidableEq F] in
/-- **Stationary sets are unions of `⟨g^s⟩`-orbits.**  Invariance under one step
of the rotation propagates to the whole cyclic orbit. -/
theorem shift_eq_iff_orbit {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (s : ℕ) :
    D.shift s M = M ↔ ∀ a ∈ M, ∀ k : ℕ, (a + k * s) % D.n ∈ M := by
  constructor
  · intro h a ha k
    induction k with
    | zero =>
        have hlt : a < D.n := Finset.mem_range.mp (hM ha)
        simpa [Nat.mod_eq_of_lt hlt] using ha
    | succ k IH =>
        have hstep : ((a + k * s) % D.n + s) % D.n ∈ D.shift s M :=
          Finset.mem_image.mpr ⟨(a + k * s) % D.n, IH, rfl⟩
        rw [h] at hstep
        have : ((a + k * s) % D.n + s) % D.n = (a + (k + 1) * s) % D.n := by
          conv_rhs => rw [show a + (k + 1) * s = (a + k * s) + s by ring]
          rw [Nat.add_mod, Nat.mod_mod_of_dvd _ dvd_rfl, ← Nat.add_mod]
        rwa [this] at hstep
  · intro h
    refine Finset.eq_of_subset_of_card_le ?_ (le_of_eq (D.card_shift s hM).symm)
    intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
    simpa using h a ha 1

/-- **THE CRYSTAL IS THE SET OF STATIONARY STATES.**  Combining the two: the
syndrome vector of `M` is fixed by the rotation `g^s` iff `M` is a union of
`⟨g^s⟩`-orbits — i.e. iff `M` is crystalline for the subgroup generated by `g^s`.

This re-derives the classification of `Proxigap.Domain.Crystal` dynamically:
there the coset-union structure fell out of PTE rigidity in characteristic zero,
here it *is* the fixed-point set of the rotation action on syndrome space. -/
theorem crystal_eq_stationary {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (s : ℕ) :
    (∀ r < D.n, D.psumExp (D.shift s M) r = D.psumExp M r)
      ↔ ∀ a ∈ M, ∀ k : ℕ, (a + k * s) % D.n ∈ M :=
  (D.stationary_iff_shift_eq hM s).trans (D.shift_eq_iff_orbit hM s)

omit [DecidableEq F] in
/-- The global phase is trivial for nonempty `M`: the order-`0` syndrome is `|M|`,
and the rotation fixes it. -/
theorem psumExp_zero (M : Finset ℕ) : D.psumExp M 0 = (M.card : F) := by
  simp [Smooth.psumExp]

end Smooth

end Proxigap.Domain
