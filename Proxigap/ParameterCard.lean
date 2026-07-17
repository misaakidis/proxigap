/-
Proxigap: two-sided parameter verdicts — the *safe* companion to the
certified attacks.

Same compositional style as the attack ladder (`Proxigap.Attack`,
`Proxigap.Protocol`), opposite sign.  Below the Johnson radius the
worst-case list is a **field-independent constant** (`Proxigap.Bracket`),
so for a large enough field the list-decoding grand-challenge bound
`|Λ(δ, f)| ≤ ε*·|F|` *holds*.  Paired with the certified attacks
(`Instances.F97`, where the same bound *fails* above Johnson for structured
words) this gives a machine-checked verdict per `(field, domain, rate, δ)`
tuple: **safe** below Johnson, **broken** above for smooth-domain
structured centers.

* `listSize_below_johnson_le` — below Johnson (`ρ = k/n < (1−δ)²`) the list
  obeys `|Λ(δ, f)| · ((1−δ)² − ρ) ≤ 1 − δ`, i.e.
  `|Λ| ≤ (1 − δ)/((1−δ)² − ρ)`, a constant independent of `|F|`.
* `listChallenge_safe_below_johnson` — hence for `|F|` large enough,
  `|Λ| ≤ ε*·|F|`: the list-decoding grand challenge is *satisfied* at
  `δ < J`.  This is a positive answer in the sub-Johnson regime, the exact
  dual of `F97.listSize_ge_136` (a failure above Johnson).
* `BatchSoundnessLE` / `winningFrac_le_lineCloseFrac` — the protocol-level
  dual of `BatchSoundnessGE`.  The winning fraction of *any* instance is at
  most the fraction of the line that is `δ`-close to the code.  Turning this
  into an unconditional soundness *number* additionally needs a
  proximity-gap bound on `lineCloseFrac` (the open term for smooth-domain RS
  near capacity), so the protocol-soundness verdict is stated as this honest
  bridge rather than a fabricated constant.
* `F97.card_two_sided` — a concrete two-sided card on one field: at `δ = 2/5`
  (below Johnson) every list of `RS[𝔽₉₇, L, 10]` has `≤ 12` codewords, while
  at `δ = 5/8` (above Johnson) some list has `≥ 136` (`F97.listSize_ge_136`).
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
particular a close one).  A soundness *number* below Johnson would follow by
bounding `lineCloseFrac` via a proximity gap — the open term for
smooth-domain RS, so we stop at this unconditional inequality. -/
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
