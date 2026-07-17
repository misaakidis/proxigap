/-
Proxigap: two-sided **parameter cards** — the *safe* companion to the
certified attacks.

Endgame shape: a machine-checked sound-or-broken verdict, with a concrete
soundness number, for every deployed STARK field — something a consensus
spec could cite the way it cites a hash function's security level.  This
module is the affirmative half of that card.

Same compositional style as the attack ladder (`Proxigap.Attack`,
`Proxigap.Protocol`), opposite sign.  Below the Johnson radius the
worst-case list is a **field-independent constant** (`Proxigap.Bracket`),
so for a large enough field the list-decoding grand-challenge bound
`|Λ(δ, f)| ≤ ε*·|F|` *holds*.  Paired with the certified attacks
(`Instances.F97`, where the same bound *fails* above Johnson for structured
words) this gives a machine-checked verdict per `(field, domain, rate, δ)`
tuple: **safe** below Johnson, **broken** above for smooth-domain
structured centers.

**Scope (honest).**  What is proved here is the *list-decoding* side of
the card below Johnson — including the challenge's actual `C^{≡m}` form,
for every interleaving factor `m`, with the *same* constant (min-distance
of `C^{≡m}` equals that of `C`, so `johnson_listBound` applies directly).
What is *not* proved: an unconditional protocol soundness *number* below
Johnson (needs a proximity-gap bound on `lineCloseFrac`, still open for
smooth-domain RS near capacity); the CA / production-field break (see
`Proxigap.Interface`, blocked on BCHKS admissibility); and pinning δ*
inside the Johnson–capacity bracket (open research).

* `listSize_below_johnson_le` / `listChallenge_safe_below_johnson` —
  base-code (`m = 1`) safe bound and grand-challenge satisfaction below J.
* `listChallenge_holds_below_johnson` / `listChallenge_holds_interleaved` —
  the paper's own `ListBoundHolds` predicate, for `m = 1` and every `m`.
* `BatchSoundnessLE` / `winningFrac_le_lineCloseFrac` — protocol dual of
  `BatchSoundnessGE`; honest bridge, not a fabricated constant.
* `F97.listSize_le_12_below_johnson` — concrete two-sided card on one
  field: ≤12 at `δ = 2/5` (below J) vs ≥136 at `δ = 5/8` (above J).
-/
import Proxigap.Bracket
import Proxigap.Protocol
import Proxigap.Challenges
import Proxigap.Instances.F97

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-! ### The safe side: below Johnson the list is a field-independent constant -/

/-- Below the (asymptotic) Johnson radius `ρ = k/n < (1−δ)²`, the list size
of `RS[F, L, k]` around any word obeys `|Λ| · ((1−δ)² − ρ) ≤ 1 − δ`, hence
`|Λ| ≤ (1 − δ)/((1−δ)² − ρ)`, a bound **independent of `|F|`**.  Sharpens the
`(k−1)/n` form of `johnson_RS_listBound` to the clean rate `ρ = k/n`. -/
theorem listSize_below_johnson_le (L : Finset F) (k : ℕ)
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card)
    (f : ↥L → F) (δ : ℚ) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : (k : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2) :
    (listSize (RSCode F L k) δ f : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ))
      ≤ 1 - δ := by
  have hL : 0 < L.card := lt_of_lt_of_le hk1 hkL
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  have hkk : ((k - 1 : ℕ) : ℚ) ≤ (k : ℚ) := by exact_mod_cast Nat.sub_le k 1
  have hb0 : (0 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by positivity
  have hbρ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ (k : ℚ) / (L.card : ℚ) := by
    rw [div_le_div_iff_of_pos_right hLQ]; exact hkk
  have hJfin : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2 :=
    lt_of_le_of_lt hbρ hJ
  have hcore := johnson_RS_listBound L k hk1 hkL f δ hδ0 hδ1 hJfin
  have hlist0 : (0 : ℚ) ≤ (listSize (RSCode F L k) δ f : ℚ) := by positivity
  nlinarith [hcore, mul_nonneg hlist0 (sub_nonneg.mpr hbρ), hb0, hlist0]

/-- **The list-decoding grand challenge is satisfied below Johnson.**  If the
field is large enough that the (field-independent) Johnson list constant fits
the budget — precisely `1 − δ ≤ ε*·|F|·((1−δ)² − ρ)`, i.e.
`|F| ≥ (1−δ)/(ε*·((1−δ)² − ρ))` — then `|Λ(δ, f)| ≤ ε*·|F|` for every `f`.
The positive, sub-Johnson counterpart of the certified attacks. -/
theorem listChallenge_safe_below_johnson (L : Finset F) (k : ℕ)
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card)
    (f : ↥L → F) (δ : ℚ) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : (k : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2)
    (hF : 1 - δ
        ≤ εstar * (Fintype.card F : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ))) :
    (listSize (RSCode F L k) δ f : ℚ) ≤ εstar * (Fintype.card F : ℚ) := by
  have hD : (0 : ℚ) < (1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ) := by linarith [hJ]
  have h1 := listSize_below_johnson_le L k hk1 hkL f δ hδ0 hδ1 hJ
  have h2 : (listSize (RSCode F L k) δ f : ℚ)
        * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ))
      ≤ εstar * (Fintype.card F : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ)) :=
    le_trans h1 hF
  exact le_of_mul_le_mul_right h2 hD

/-! ### Connecting the safe side to the grand-challenge predicate -/

omit [Field F] in
/-- A single-fold interleaving carries the same list: mapping `u ↦ (·, 0)`
injects the `δ`-list of `interleave C 1` into the `δ`-list of `C`. -/
theorem listSize_interleave_one_le (L : Finset F) (C : Set (↥L → F)) (δ : ℚ)
    (f : ↥L → Fin 1 → F) :
    listSize (interleave C 1) δ f ≤ listSize C δ (fun i => f i 0) := by
  classical
  set f0 : ↥L → F := fun i => f i 0 with hf0
  set Φ : (↥L → Fin 1 → F) → (↥L → F) := fun u i => u i 0 with hΦ
  have hpres : ∀ u : ↥L → Fin 1 → F, relDist f u = relDist f0 (Φ u) := by
    intro u
    have hfilt : (Finset.univ.filter fun i => f i ≠ u i)
        = (Finset.univ.filter fun i => f0 i ≠ Φ u i) := by
      refine Finset.filter_congr (fun i _ => ?_)
      simp only [hf0, hΦ, ne_eq]
      constructor
      · intro h heq0; exact h (funext fun j => by fin_cases j; exact heq0)
      · intro h heq; exact h (congrFun heq 0)
    unfold relDist relDistOn
    rw [hfilt]
  have hinj : Function.Injective Φ := by
    intro u v huv
    funext i j
    fin_cases j
    exact congrFun huv i
  have hsub : Φ '' {c | c ∈ interleave C 1 ∧ relDist f c ≤ δ}
      ⊆ {c | c ∈ C ∧ relDist f0 c ≤ δ} := by
    rintro g ⟨u, ⟨humem, huD⟩, rfl⟩
    refine ⟨by simpa [hΦ] using humem 0, ?_⟩
    rw [← hpres u]; exact huD
  calc listSize (interleave C 1) δ f
      = ({c | c ∈ interleave C 1 ∧ relDist f c ≤ δ}).ncard := rfl
    _ = (Φ '' {c | c ∈ interleave C 1 ∧ relDist f c ≤ δ}).ncard :=
        hinj.injOn.ncard_image.symm
    _ ≤ ({c | c ∈ C ∧ relDist f0 c ≤ δ}).ncard :=
        Set.ncard_le_ncard hsub (Set.toFinite _)
    _ = listSize C δ f0 := rfl

omit [Fintype F] [DecidableEq F] in
/-- A smooth evaluation domain is nonempty (it is a coset of a subgroup, which
contains the identity). -/
theorem IsSmoothDomain.card_pos {L : Finset F} (h : IsSmoothDomain F L) :
    0 < L.card := by
  obtain ⟨H, a, t, -, hL⟩ := h
  rw [Finset.card_pos]
  refine ⟨((a * 1 : Fˣ) : F), Finset.mem_coe.mp ?_⟩
  rw [hL]
  exact ⟨1, H.one_mem, rfl⟩

/-- **The list-decoding grand challenge is answered below Johnson.**  For the
base Reed–Solomon code (`m = 1`) at rate `ρ` and any `δ` below the Johnson
radius (`ρ < (1−δ)²`, i.e. `δ < 1 − √ρ`), the grand list-decoding bound holds:
over every sufficiently large field, smooth domain, and dimension realizing
rate `ρ`, `|Λ(C^{≡1}, δ)| ≤ ε*·|F|`.  A machine-checked positive answer, in
the paper's own predicate (`ListBoundHolds`), on the whole sub-Johnson regime
— the exact affirmative counterpart of the certified above-Johnson attacks. -/
theorem listChallenge_holds_below_johnson (ρ δ : ℚ)
    (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hδJ : ρ < (1 - δ) ^ 2) :
    ListBoundHolds ρ 1 δ εstar := by
  have hεpos : (0 : ℚ) < εstar := by unfold εstar; positivity
  have hD : (0 : ℚ) < (1 - δ) ^ 2 - ρ := by linarith
  have hεD : (0 : ℚ) < εstar * ((1 - δ) ^ 2 - ρ) := mul_pos hεpos hD
  refine ⟨Nat.ceil ((1 - δ) / (εstar * ((1 - δ) ^ 2 - ρ))), ?_⟩
  intro F _ _ _ hQ L hsmooth k hk f
  have hLpos : 0 < L.card := hsmooth.card_pos
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  have hkρ : (k : ℚ) / (L.card : ℚ) = ρ := by
    rw [hk, mul_div_assoc, div_self hLQ.ne', mul_one]
  have hkpos : 0 < k := by
    have : (0 : ℚ) < (k : ℚ) := by rw [hk]; exact mul_pos hρ0 hLQ
    exact_mod_cast this
  have hkL : k ≤ L.card := by
    have : (k : ℚ) ≤ (L.card : ℚ) := by rw [hk]; nlinarith [hLQ, hρ1]
    exact_mod_cast this
  -- the large-field hypothesis feeds the safe bound
  have hle : (1 - δ) / (εstar * ((1 - δ) ^ 2 - ρ)) ≤ (Fintype.card F : ℚ) :=
    le_trans (Nat.le_ceil _) (by exact_mod_cast hQ)
  rw [div_le_iff₀ hεD] at hle
  have hF : 1 - δ
      ≤ εstar * (Fintype.card F : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ)) := by
    rw [hkρ]; nlinarith [hle]
  calc (listSize (interleave (RSCode F L k) 1) δ f : ℚ)
      ≤ (listSize (RSCode F L k) δ (fun i => f i 0) : ℚ) := by
        exact_mod_cast listSize_interleave_one_le L (RSCode F L k) δ f
    _ ≤ εstar * (Fintype.card F : ℚ) :=
        listChallenge_safe_below_johnson L k hkpos hkL (fun i => f i 0) δ hδ0 hδ1
          (by rw [hkρ]; exact hδJ) hF

/-! ### The `m`-way interleaved lift

The interleaved code `C^{≡m}` has the *same* minimum distance as `C` (two
interleaved codewords can differ in a single row), so the alphabet-agnostic
Johnson bound applies to it directly and yields the **same constant** — the
list bound is independent of the interleaving factor `m`.  This lifts the
safe verdict to the grand challenge's actual `C^{≡m}` form for every `m`. -/

omit [Field F] [Fintype F] in
/-- A single row of an interleaved word is at most as far apart as the whole:
`Δ(u_j, u'_j) ≤ Δ(u, u')`. -/
theorem relDist_row_le {m : ℕ} (L : Finset F) (u u' : ↥L → Fin m → F) (j : Fin m) :
    relDist (fun i => u i j) (fun i => u' i j) ≤ relDist u u' := by
  classical
  rw [relDist_eq_div, relDist_eq_div]
  have hcard : (univ.filter fun i => u i j ≠ u' i j).card
      ≤ (univ.filter fun i => u i ≠ u' i).card := by
    refine Finset.card_le_card fun i hi => ?_
    rw [Finset.mem_filter] at hi ⊢
    exact ⟨hi.1, fun h => hi.2 (by rw [h])⟩
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (by positivity)

omit [Fintype F] in
/-- **MDS distance of the interleaved code.**  Distinct codewords of
`(RS[F, L, k])^{≡m}` are at relative distance `≥ 1 − (k−1)/n`: they differ in
some row, and that row is a pair of distinct Reed–Solomon codewords. -/
theorem interleave_RSCode_relDist_ge (L : Finset F) (k m : ℕ) (hL : 0 < L.card)
    (u u' : ↥L → Fin m → F)
    (hu : u ∈ interleave (RSCode F L k) m) (hu' : u' ∈ interleave (RSCode F L k) m)
    (hne : u ≠ u') :
    1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist u u' := by
  obtain ⟨j, hj⟩ : ∃ j : Fin m, (fun i => u i j) ≠ (fun i => u' i j) := by
    by_contra h
    push Not at h
    exact hne (funext fun i => funext fun j => congrFun (h j) i)
  exact le_trans
    (RSCode_relDist_ge L k hL (fun i => u i j) (fun i => u' i j) (hu j) (hu' j) hj)
    (relDist_row_le L u u' j)

/-- The Johnson bound for the interleaved Reed–Solomon code, in the clean rate
`ρ = k/n`: below Johnson the list of `(RS[F,L,k])^{≡m}` around any word is a
constant, the *same* `(1−δ)/((1−δ)²−ρ)` as the base code. -/
theorem listSize_interleave_below_johnson_le (L : Finset F) (k m : ℕ)
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card)
    (f : ↥L → Fin m → F) (δ : ℚ) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : (k : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2) :
    (listSize (interleave (RSCode F L k) m) δ f : ℚ)
        * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ)) ≤ 1 - δ := by
  classical
  have hL : 0 < L.card := lt_of_lt_of_le hk1 hkL
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hn : 0 < Fintype.card ↥L := by rw [hcardι]; exact hL
  set dm : ℚ := 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) with hdm
  set Sset : Set (↥L → Fin m → F) :=
    {c | c ∈ interleave (RSCode F L k) m ∧ relDist f c ≤ δ} with hSset
  have hfin : Sset.Finite := Set.toFinite _
  set S : Finset (↥L → Fin m → F) := hfin.toFinset with hSdef
  have hmemS : ∀ c, c ∈ S ↔ c ∈ interleave (RSCode F L k) m ∧ relDist f c ≤ δ := by
    intro c; rw [hSdef, hfin.mem_toFinset, hSset, Set.mem_setOf_eq]
  have hkk : ((k - 1 : ℕ) : ℚ) ≤ (k : ℚ) := by exact_mod_cast Nat.sub_le k 1
  have hb0 : (0 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by positivity
  have hbρ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ (k : ℚ) / (L.card : ℚ) := by
    rw [div_le_div_iff_of_pos_right hLQ]; exact hkk
  have hJfin : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2 :=
    lt_of_le_of_lt hbρ hJ
  have hsq_le : (1 - δ) ^ 2 ≤ 1 - δ := by
    nlinarith [mul_nonneg hδ0 (by linarith : (0 : ℚ) ≤ 1 - δ)]
  have hδdm : δ ≤ dm := by
    rw [hdm]; linarith [lt_of_lt_of_le hJfin hsq_le]
  have hdm1 : dm ≤ 1 := by rw [hdm]; linarith [hb0]
  have hJ' : 1 - dm < (1 - δ) ^ 2 := by rw [hdm]; simpa using hJfin
  have hcore := johnson_listBound f S δ dm hn hδ0 hδdm hdm1
    (fun c hc => ((hmemS c).mp hc).2)
    (fun c hc c' hc' hne =>
      interleave_RSCode_relDist_ge L k m hL c c' ((hmemS c).mp hc).1
        ((hmemS c').mp hc').1 hne)
    hJ'
  have hlistcard : (listSize (interleave (RSCode F L k) m) δ f : ℚ) = (S.card : ℚ) := by
    rw [listSize, hSdef]; norm_cast; exact Set.ncard_eq_toFinset_card _ hfin
  rw [hlistcard]
  have hlist0 : (0 : ℚ) ≤ (S.card : ℚ) := by positivity
  rw [hdm] at hcore
  nlinarith [hcore, mul_nonneg hlist0 (sub_nonneg.mpr hbρ), hb0, hlist0]

/-- **The list-decoding grand challenge is answered below Johnson, for every
interleaving `m`.**  `ListBoundHolds ρ m δ ε*` for all `δ` below the Johnson
radius — the affirmative sub-Johnson answer now in the challenge's actual
`C^{≡m}` form, with the *same* field threshold for every `m` (the interleaved
list bound is independent of `m`). -/
theorem listChallenge_holds_interleaved (m : ℕ) (ρ δ : ℚ)
    (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hδJ : ρ < (1 - δ) ^ 2) :
    ListBoundHolds ρ m δ εstar := by
  have hεpos : (0 : ℚ) < εstar := by unfold εstar; positivity
  have hD : (0 : ℚ) < (1 - δ) ^ 2 - ρ := by linarith
  have hεD : (0 : ℚ) < εstar * ((1 - δ) ^ 2 - ρ) := mul_pos hεpos hD
  refine ⟨Nat.ceil ((1 - δ) / (εstar * ((1 - δ) ^ 2 - ρ))), ?_⟩
  intro F _ _ _ hQ L hsmooth k hk f
  have hLpos : 0 < L.card := hsmooth.card_pos
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  have hkρ : (k : ℚ) / (L.card : ℚ) = ρ := by
    rw [hk, mul_div_assoc, div_self hLQ.ne', mul_one]
  have hkpos : 0 < k := by
    have : (0 : ℚ) < (k : ℚ) := by rw [hk]; exact mul_pos hρ0 hLQ
    exact_mod_cast this
  have hkL : k ≤ L.card := by
    have : (k : ℚ) ≤ (L.card : ℚ) := by rw [hk]; nlinarith [hLQ, hρ1]
    exact_mod_cast this
  have hle : (1 - δ) / (εstar * ((1 - δ) ^ 2 - ρ)) ≤ (Fintype.card F : ℚ) :=
    le_trans (Nat.le_ceil _) (by exact_mod_cast hQ)
  rw [div_le_iff₀ hεD] at hle
  have hDk : (0 : ℚ) < (1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ) := by rw [hkρ]; linarith
  have hF : 1 - δ
      ≤ εstar * (Fintype.card F : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ)) := by
    rw [hkρ]; nlinarith [hle]
  have hbound := listSize_interleave_below_johnson_le L k m hkpos hkL f δ hδ0 hδ1
    (by rw [hkρ]; exact hδJ)
  exact le_of_mul_le_mul_right (le_trans hbound hF) hDk

/-! ### The protocol-level dual of `BatchSoundnessGE` -/

/-- Dual of `BatchSoundnessGE`: the batching protocol of Construction 6.9 has
soundness error *at most* `ε` — every invalid instance is accepted on at most
an `ε`-fraction of the challenges. -/
def BatchSoundnessLE (enc : (κ → F) →ₗ[F] (ι → F)) (δ ε : ℚ) : Prop :=
  ∀ (f₁ f₂ : ι → F) (v : κ → F) (μ₁ μ₂ : F),
    ¬ PairValid enc δ v μ₁ μ₂ f₁ f₂ →
    winningFrac enc δ f₁ f₂ v μ₁ μ₂ ≤ ε

omit [DecidableEq ι] [DecidableEq κ] in
/-- The honest protocol bridge: the winning fraction of *any* instance is at
most `lineCloseFrac` — the fraction of the line `{f₁ + γ·f₂}` that is
`δ`-close to the code `range enc` at all (a winning challenge is in
particular a close one). -/
theorem winningFrac_le_lineCloseFrac (enc : (κ → F) →ₗ[F] (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (v : κ → F) (μ₁ μ₂ : F) :
    winningFrac enc δ f₁ f₂ v μ₁ μ₂
      ≤ lineCloseFrac (Set.range enc) δ f₁ f₂ := by
  classical
  unfold winningFrac lineCloseFrac
  rw [div_eq_mul_inv, div_eq_mul_inv]
  refine mul_le_mul_of_nonneg_right ?_ (by positivity)
  refine Nat.cast_le.mpr (Finset.card_le_card ?_)
  intro γ hγ
  rw [Finset.mem_filter] at hγ ⊢
  obtain ⟨m, hm, -⟩ := hγ.2
  exact ⟨Finset.mem_univ _, enc m, Set.mem_range_self m, hm⟩

omit [DecidableEq ι] [DecidableEq κ] in
/-- **Composition: CA + unique decoding ⇒ protocol soundness number.**
Given injective `enc`, `ε_ca(range enc, δ) ≤ ε`, and list size `≤ 1` at
radius `δ`, Construction 6.9 has soundness error at most `ε + 1/|F|`.

* far (`¬PairCloseTo`): winning challenges are CA-bad ⇒ `winningFrac ≤ ε`;
* close: unique nearby `(m₁, m₂)`; fold decoded as `enc(m₁+γ·m₂)`; claim is
  linear in `γ` with ≤1 root under `¬PairValid`. -/
theorem batchSoundnessLE_of_ca_unique
    (enc : (κ → F) →ₗ[F] (ι → F)) (δ ε : ℚ) (hδ0 : 0 ≤ δ)
    (hinj : Function.Injective enc)
    (hca : CAErrorLE (Set.range enc) δ δ ε)
    (huniq : ∀ f : ι → F, listSize (Set.range enc) δ f ≤ 1) :
    BatchSoundnessLE enc δ (ε + 1 / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂ v μ₁ μ₂ hinv
  have hFpos : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  have hε0 : (0 : ℚ) ≤ ε :=
    le_trans (by unfold caBadFrac; positivity) (hca f₁ f₂)
  have h1F : (0 : ℚ) ≤ 1 / (Fintype.card F : ℚ) := by positivity
  by_cases hp : PairCloseTo (Set.range enc) δ f₁ f₂
  · obtain ⟨c₁, hc₁, c₂, hc₂, hd⟩ := hp
    obtain ⟨m₁, rfl⟩ := Set.mem_range.mp hc₁
    obtain ⟨m₂, rfl⟩ := Set.mem_range.mp hc₂
    have hfold : ∀ γ : F,
        relDist (f₁ + γ • f₂) (enc (m₁ + γ • m₂)) ≤ δ := by
      intro γ
      obtain ⟨S, hScard, hSag⟩ := exists_agreeSet_of_relDist_le hd
      refine relDist_le_of_eqOn hδ0 hScard fun i hi => ?_
      have h12 := hSag i hi
      have h1 : f₁ i = enc m₁ i := congrArg Prod.fst h12
      have h2 : f₂ i = enc m₂ i := congrArg Prod.snd h12
      simp [h1, h2, map_add, map_smul]
    have hclaim : ¬(dotProduct v m₁ = μ₁ ∧ dotProduct v m₂ = μ₂) := fun h =>
      hinv ⟨m₁, m₂, hd, h.1, h.2⟩
    have hwin_msg : ∀ γ : F, ∀ m : κ → F,
        relDist (f₁ + γ • f₂) (enc m) ≤ δ → m = m₁ + γ • m₂ := by
      intro γ m hm
      refine hinj ?_
      by_contra hne
      set Lset : Set (ι → F) :=
        {c ∈ Set.range enc | relDist (f₁ + γ • f₂) c ≤ δ}
      have hcard : Lset.ncard ≤ 1 := huniq _
      have h2 : ({enc m, enc (m₁ + γ • m₂)} : Set (ι → F)).ncard = 2 :=
        Set.ncard_pair hne
      have hsub : ({enc m, enc (m₁ + γ • m₂)} : Set (ι → F)) ⊆ Lset := by
        intro c hc
        simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hc
        rcases hc with rfl | rfl
        · exact ⟨Set.mem_range_self m, hm⟩
        · exact ⟨Set.mem_range_self _, hfold γ⟩
      have : (2 : ℕ) ≤ 1 :=
        le_trans (le_of_eq h2.symm)
          (le_trans (Set.ncard_le_ncard hsub (Set.toFinite _)) hcard)
      exact (by omega : False)
    have hlin : ∀ γ : F,
        Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂) →
          (dotProduct v m₂ - μ₂) * γ = μ₁ - dotProduct v m₁ := by
      intro γ ⟨m, hm, hdot⟩
      have hm' : m = m₁ + γ • m₂ := hwin_msg γ m hm
      subst hm'
      have hexp : dotProduct v m₁ + γ * dotProduct v m₂ = μ₁ + γ * μ₂ := by
        rw [← hdot]
        simp only [dotProduct, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ => by ring
      calc (dotProduct v m₂ - μ₂) * γ
          = γ * dotProduct v m₂ - μ₂ * γ := by ring
        _ = (μ₁ + γ * μ₂ - dotProduct v m₁) - μ₂ * γ := by rw [← hexp]; ring
        _ = μ₁ - dotProduct v m₁ := by ring
    by_cases hμ2 : dotProduct v m₂ = μ₂
    · by_cases hμ1 : dotProduct v m₁ = μ₁
      · exact absurd ⟨hμ1, hμ2⟩ hclaim
      · have hempty : (univ.filter fun γ : F =>
            Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)) = ∅ := by
          refine Finset.filter_eq_empty_iff.mpr fun γ _ hw => ?_
          have hEq := hlin γ hw
          simp only [hμ2, sub_self, zero_mul] at hEq
          have hμ : μ₁ = dotProduct v m₁ := sub_eq_zero.mp hEq.symm
          exact hμ1 hμ.symm
        have hz : winningFrac enc δ f₁ f₂ v μ₁ μ₂ = 0 := by
          unfold winningFrac; simp [hempty]
        linarith [hz, hε0, h1F]
    · set a := dotProduct v m₂ - μ₂
      set b := μ₁ - dotProduct v m₁
      have ha0 : a ≠ 0 := sub_ne_zero.mpr hμ2
      have hsub : (univ.filter fun γ : F =>
          Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂))
          ⊆ ({b / a} : Finset F) := by
        intro γ hγ
        have hEq : a * γ = b := hlin γ (Finset.mem_filter.mp hγ).2
        have hγeq : γ = b / a := by
          refine Eq.symm ((div_eq_iff ha0).mpr ?_)
          rw [mul_comm]
          exact hEq.symm
        rw [hγeq]
        exact Finset.mem_singleton_self _
      have hcard : ((univ.filter fun γ : F =>
          Rel1Mem enc δ v (μ₁ + γ * μ₂) (f₁ + γ • f₂)).card : ℚ) ≤ 1 :=
        by exact_mod_cast le_trans (Finset.card_le_card hsub) (by simp)
      have hle : winningFrac enc δ f₁ f₂ v μ₁ μ₂ ≤ 1 / (Fintype.card F : ℚ) := by
        unfold winningFrac
        rw [div_le_div_iff_of_pos_right hFpos]
        simpa using hcard
      exact le_trans hle (le_add_of_nonneg_left hε0)
  · have hwin_le : winningFrac enc δ f₁ f₂ v μ₁ μ₂
        ≤ caBadFrac (Set.range enc) δ δ f₁ f₂ := by
      unfold winningFrac caBadFrac
      rw [div_eq_mul_inv, div_eq_mul_inv]
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      refine Nat.cast_le.mpr (Finset.card_le_card ?_)
      intro γ hγ
      rw [Finset.mem_filter] at hγ ⊢
      obtain ⟨m, hm, -⟩ := hγ.2
      exact ⟨hγ.1, ⟨enc m, Set.mem_range_self m, hm⟩, hp⟩
    exact le_trans hwin_le
      (le_trans (hca f₁ f₂) (le_add_of_nonneg_right (by positivity)))

/-! ### A concrete two-sided card on 𝔽₉₇ -/

namespace F97

/-- **Safe side of the card.**  At `δ = 2/5`, which is below the Johnson
radius of `RS[𝔽₉₇, L, 10]` (`J(δ_min) ≈ 0.441`), *every* received word has a
list of at most `12` codewords — a field-independent constant (the exact
bound is `240/19 ≈ 12.6`), in stark contrast to the `≥ 136` codewords
`listSize_ge_136` exhibits at `δ = 5/8` above Johnson.  Together: one
machine-checked card, safe below Johnson and broken above. -/
theorem listSize_le_12_below_johnson (f : ↥L → F97.F) :
    listSize (RSCode F97.F L 10) (2 / 5) f ≤ 12 := by
  have hc := listSize_below_johnson_le (F := F97.F) L 10 (by norm_num)
    (by rw [L_card]; norm_num) f (2 / 5) (by norm_num) (by norm_num)
    (by rw [L_card]; norm_num)
  rw [L_card] at hc
  norm_num at hc
  -- hc : (listSize … : ℚ) * (19/400) ≤ 3/5, so listSize ≤ 240/19 < 13
  by_contra h
  push Not at h
  have h13 : (13 : ℚ) ≤ (listSize (RSCode F97.F L 10) (2 / 5) f : ℚ) := by
    have h13n : 13 ≤ listSize (RSCode F97.F L 10) (2 / 5) f := by omega
    exact_mod_cast h13n
  linarith [hc, h13]

end F97

end Proxigap
