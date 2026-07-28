/-
# Proxigap.Domain.Rescale — from the subgroup `μ_n` to every smooth domain

[ABF26] Definition 2.12 says a smooth domain is a multiplicative **coset**
`a·H` of a 2-power subgroup.  The `Smooth` structure of `Proxigap/Domain/Basic.lean`
is the subgroup itself — `pts = {g^i : i < n}`, i.e. the case `a = 1` — so every
theorem in this directory carried a silent restriction to that one coset.  This
module removes it.

## The mechanism

Scaling by `a ≠ 0` is a bijection `L → a·L` of evaluation domains, and it is an
isomorphism of the whole situation:

* Hamming distance is a relabelling invariant (`relDist_comp_equiv`);
* `RS[F, a·L, k]` pulls back to `RS[F, L, k]`, because `p(aX)` has the degree of
  `p` (`mem_RSCode_comp`, `pullback_RSCode`);
* interleaving commutes with the pullback (`pullback_interleave`).

Hence the list sizes agree word for word (`listSize_scale`), and therefore so do
the challenge predicates:

```text
        ListBoundHoldsFor F (a·L) k m δ ε   ↔   ListBoundHoldsFor F L k m δ ε
        IsDeltaStarGrid  F (a·L) k m j      ↔   IsDeltaStarGrid  F L k m j
```

So **every result proved for `D.pts` holds verbatim on any coset of it**, which
is what `G-SMOOTH` asked for on the list side.  Nothing is lost and nothing new
has to be proved: the answer to the grand challenge is a function of the
subgroup, not of the coset representative.

## What this does not do

It does not show that every `Proxigap.IsSmoothDomain` arises this way from a
`Smooth` structure — that needs a generator of the subgroup, i.e. cyclicity of
finite subgroups of `Fˣ`, and is the remaining half of `G-SMOOTH`
(`Bridge.isSmoothDomain` proves the easy direction).  What is closed here is the
part that was actually restricting the theorems: they now apply to every coset of
a domain we can build, rather than to one.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.PerCode

namespace Proxigap.Domain

open Finset

/-! ## 1. Relabelling the evaluation domain -/

section Relabel

variable {ι ι' : Type*} [Fintype ι] [DecidableEq ι] [Fintype ι'] [DecidableEq ι']
variable {α : Type*} [DecidableEq α]

omit [DecidableEq ι] [DecidableEq ι'] in
/-- **Hamming distance does not see a relabelling of the domain.** -/
theorem relDist_comp_equiv (e : ι ≃ ι') (f g : ι' → α) :
    Proxigap.relDist (f ∘ e) (g ∘ e) = Proxigap.relDist f g := by
  classical
  have hcard : ((univ : Finset ι).filter fun i : ι => (f ∘ e) i ≠ (g ∘ e) i).card
      = ((univ : Finset ι').filter fun i' : ι' => f i' ≠ g i').card :=
    Finset.card_equiv e (by simp)
  have hn : Fintype.card ι = Fintype.card ι' := Fintype.card_congr e
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, hcard, hn]

/-- The pullback of a code along a relabelling. -/
def pullback (e : ι ≃ ι') (C : Set (ι' → α)) : Set (ι → α) :=
  (fun c : ι' → α => c ∘ e) '' C

omit [Fintype ι] [DecidableEq ι] [Fintype ι'] [DecidableEq ι'] [DecidableEq α] in
theorem mem_pullback {e : ι ≃ ι'} {C : Set (ι' → α)} {d : ι → α} :
    d ∈ pullback e C ↔ d ∘ e.symm ∈ C := by
  constructor
  · rintro ⟨c, hc, rfl⟩
    have : (c ∘ e) ∘ e.symm = c := by funext i'; simp
    rwa [this]
  · intro h
    exact ⟨d ∘ e.symm, h, by funext i; simp⟩

omit [DecidableEq ι] [DecidableEq ι'] in
/-- **The list is a relabelling invariant.** -/
theorem listSize_pullback (e : ι ≃ ι') (C : Set (ι' → α)) (δ : ℚ) (f : ι' → α) :
    Proxigap.listSize (pullback e C) δ (f ∘ e) = Proxigap.listSize C δ f := by
  classical
  have himg : {d ∈ pullback e C | Proxigap.relDist (f ∘ e) d ≤ δ}
      = (fun c : ι' → α => c ∘ e) '' {c ∈ C | Proxigap.relDist f c ≤ δ} := by
    ext d
    constructor
    · rintro ⟨hd, hdd⟩
      refine ⟨d ∘ e.symm, ⟨mem_pullback.mp hd, ?_⟩, by funext i; simp⟩
      have hde : (d ∘ e.symm) ∘ e = d := by funext i; simp
      rw [← relDist_comp_equiv e f (d ∘ e.symm), hde]
      exact hdd
    · rintro ⟨c, ⟨hc, hcd⟩, rfl⟩
      exact ⟨⟨c, hc, rfl⟩, by rwa [relDist_comp_equiv]⟩
  rw [Proxigap.listSize, Proxigap.listSize, himg,
    Set.ncard_image_of_injective _ (fun c c' h => funext fun i' => by
      simpa using congrFun h (e.symm i'))]

omit [Fintype ι] [DecidableEq ι] [Fintype ι'] [DecidableEq ι'] [DecidableEq α] in
/-- **Interleaving commutes with relabelling.** -/
theorem pullback_interleave (e : ι ≃ ι') (C : Set (ι' → α)) (m : ℕ) :
    pullback e (Proxigap.interleave C m)
      = Proxigap.interleave (pullback e C) m := by
  ext u
  rw [mem_pullback]
  constructor
  · intro h j
    exact ⟨fun i' => u (e.symm i') j, h j, by funext i; simp⟩
  · intro h j
    obtain ⟨c, hc, hce⟩ := h j
    have hthis : (fun i => (u ∘ (e.symm : ι' → ι)) i j) = c := by
      funext i'
      have := congrFun hce (e.symm i')
      simpa using this.symm
    rw [hthis]
    exact hc

end Relabel

/-! ## 2. Scaling the evaluation domain -/

section Scale

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The scaled domain `a·L`. -/
def scale (a : F) (L : Finset F) : Finset F := L.image (fun x => a * x)

omit [Fintype F] in
@[simp] theorem mem_scale {a : F} {L : Finset F} {y : F} :
    y ∈ scale a L ↔ ∃ x ∈ L, a * x = y := by
  simp [scale]

omit [Fintype F] in
theorem card_scale {a : F} (ha : a ≠ 0) (L : Finset F) :
    (scale a L).card = L.card :=
  Finset.card_image_of_injective _ (fun _ _ h => mul_left_cancel₀ ha h)

/-- Scaling as a bijection of domains. -/
noncomputable def scaleEquiv (L : Finset F) {a : F} (ha : a ≠ 0) :
    ↥L ≃ ↥(scale a L) :=
  Equiv.ofBijective (fun x => ⟨a * (x : F), mem_scale.mpr ⟨x, x.2, rfl⟩⟩)
    ⟨fun x y h => Subtype.ext (mul_left_cancel₀ ha (Subtype.ext_iff.mp h)),
     fun y => by
       obtain ⟨x, hx, hxy⟩ := mem_scale.mp y.2
       exact ⟨⟨x, hx⟩, Subtype.ext hxy⟩⟩

omit [Fintype F] in
@[simp] theorem scaleEquiv_apply (L : Finset F) {a : F} (ha : a ≠ 0) (x : ↥L) :
    ((scaleEquiv L ha x : ↥(scale a L)) : F) = a * (x : F) := rfl

omit [Fintype F] in
theorem scaleEquiv_symm_apply (L : Finset F) {a : F} (ha : a ≠ 0)
    (y : ↥(scale a L)) :
    (((scaleEquiv L ha).symm y : ↥L) : F) = a⁻¹ * (y : F) := by
  have h := congrArg (fun z : ↥(scale a L) => (z : F))
    ((scaleEquiv L ha).apply_symm_apply y)
  rw [scaleEquiv_apply] at h
  rw [← h, ← mul_assoc, inv_mul_cancel₀ ha, one_mul]

/-! ## 3. Reed–Solomon transfers along a dilation -/

omit [Fintype F] [DecidableEq F] in
/-- **`p(aX)` has the degree of `p`.**  If a relabelling of domains is
multiplication by `a`, it pulls Reed–Solomon codewords back to Reed–Solomon
codewords. -/
theorem mem_RSCode_comp {L M : Finset F} {a : F} (_ha : a ≠ 0)
    (e : ↥L ≃ ↥M) (he : ∀ x : ↥L, ((e x : ↥M) : F) = a * (x : F))
    {k : ℕ} {c : ↥M → F} (hc : c ∈ Proxigap.RSCode F M k) :
    c ∘ e ∈ Proxigap.RSCode F L k := by
  obtain ⟨p, hdeg, hval⟩ := hc
  refine ⟨p.comp (Polynomial.C a * Polynomial.X), ?_, fun x => ?_⟩
  · rcases eq_or_ne (p.comp (Polynomial.C a * Polynomial.X)) 0 with h | h
    · rw [h, Polynomial.degree_zero]
      exact bot_lt_iff_ne_bot.mpr (by simp)
    · have hp : p ≠ 0 := by rintro rfl; simp at h
      rw [Polynomial.degree_eq_natDegree h]
      have hq : (Polynomial.C a * Polynomial.X).natDegree ≤ 1 :=
        le_trans Polynomial.natDegree_mul_le (by simp)
      have h1 : (p.comp (Polynomial.C a * Polynomial.X)).natDegree ≤ p.natDegree :=
        le_trans Polynomial.natDegree_comp_le
          (by simpa using Nat.mul_le_mul_left p.natDegree hq)
      have h2 : p.natDegree < k := (Polynomial.natDegree_lt_iff_degree_lt hp).mpr hdeg
      exact_mod_cast lt_of_le_of_lt h1 h2
  · show c (e x) = _
    rw [hval (e x), he x]
    simp [Polynomial.eval_comp]

omit [Fintype F] in
/-- The pullback of `RS[F, a·L, k]` along the dilation **is** `RS[F, L, k]`. -/
theorem pullback_RSCode (L : Finset F) {a : F} (ha : a ≠ 0) (k : ℕ) :
    pullback (scaleEquiv L ha) (Proxigap.RSCode F (scale a L) k)
      = Proxigap.RSCode F L k := by
  ext d
  rw [mem_pullback]
  constructor
  · intro h
    have : d = (d ∘ (scaleEquiv L ha).symm) ∘ (scaleEquiv L ha) := by
      funext x; simp
    rw [this]
    exact mem_RSCode_comp ha (scaleEquiv L ha) (fun x => rfl) h
  · intro h
    exact mem_RSCode_comp (inv_ne_zero ha) (scaleEquiv L ha).symm
      (fun y => scaleEquiv_symm_apply L ha y) h

/-! ## 4. The challenge does not see the coset representative -/

/-- **List sizes agree on `L` and on `a·L`.** -/
theorem listSize_scale (L : Finset F) {a : F} (ha : a ≠ 0) (k m : ℕ) (δ : ℚ)
    (f : ↥(scale a L) → Fin m → F) :
    Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
        (f ∘ scaleEquiv L ha)
      = Proxigap.listSize
          (Proxigap.interleave (Proxigap.RSCode F (scale a L) k) m) δ f := by
  have hpb := pullback_interleave (scaleEquiv L ha)
    (Proxigap.RSCode F (scale a L) k) m
  rw [pullback_RSCode L ha k] at hpb
  have h := listSize_pullback (scaleEquiv L ha)
    (Proxigap.interleave (Proxigap.RSCode F (scale a L) k) m) δ f
  rwa [hpb] at h

/-- **The challenge predicate does not see the coset representative.** -/
theorem listBoundHoldsFor_scale_iff (L : Finset F) {a : F} (ha : a ≠ 0)
    (k m : ℕ) (δ ε : ℚ) :
    ListBoundHoldsFor F (scale a L) k m δ ε ↔ ListBoundHoldsFor F L k m δ ε := by
  constructor
  · intro h g
    have hg : (g ∘ (scaleEquiv L ha).symm) ∘ scaleEquiv L ha = g := by
      funext i; simp
    have := listSize_scale L ha k m δ (g ∘ (scaleEquiv L ha).symm)
    rw [hg] at this
    rw [this]
    exact h _
  · intro h f
    rw [← listSize_scale L ha k m δ f]
    exact h _

/-- **And neither does the answer.**  Whatever `δ*_C` is for `RS[F, L, k]`, it is
the same for `RS[F, a·L, k]` — so every theorem in this directory, all of which
are stated for the subgroup `D.pts`, holds verbatim on every coset of it. -/
theorem isDeltaStarGrid_scale_iff (L : Finset F) {a : F} (ha : a ≠ 0)
    (k m j : ℕ) :
    IsDeltaStarGrid F (scale a L) k m j ↔ IsDeltaStarGrid F L k m j := by
  unfold IsDeltaStarGrid
  rw [card_scale ha L]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨(listBoundHoldsFor_scale_iff L ha k m _ _).mp h1,
      fun i hi hcon => h2 i hi ((listBoundHoldsFor_scale_iff L ha k m _ _).mpr hcon)⟩
  · rintro ⟨h1, h2⟩
    exact ⟨(listBoundHoldsFor_scale_iff L ha k m _ _).mpr h1,
      fun i hi hcon => h2 i hi ((listBoundHoldsFor_scale_iff L ha k m _ _).mp hcon)⟩

end Scale

end Proxigap.Domain
