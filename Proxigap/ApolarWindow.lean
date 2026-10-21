/-
Proxigap: the apolar window — Sylvester's key equation, the rank-one criterion, the one-point lemma
and the padding lemma (`notes/APOLAR_FORM_20261020.md` §1–§2; round note §183(a); direction note
`notes/DIRECTION_FIVE_STATEMENTS_20261020.md`, Statements 3 and 3½).

General first.  `C` is any `F`-linear code `C ≤ (ι → F)` over any field; an *error set* is
`T : Finset ι`, its agreement set is `Tᶜ`; Def. 4.3 at a fixed error set is `BadAt`.

1. **Key equation, coordinate-free** (`agreesOn_iff_mem_sup`, `agreesOn_iff_syndrome`): a word agrees
   with `C` off `T` iff it lies in `C ⊔ (words vanishing off T)`, i.e. iff its syndrome (for any parity
   check `H` with kernel `C`) lies in the span of the parity-check columns of `T`.
   **Bad ⟺ rank exactly one** (`exists_badAt_iff`): some `γ` is bad with error set `T` iff, in the quotient
   `(ι → F) ⧸ (C ⊔ vanishOn Tᶜ)`, the class of `w` is nonzero and the class of `u` is a multiple of it;
   the bad `γ` is then unique (`badAt_unique`).
   **Hankel form** (`hankel_key`): for a sequence `s` and distinct points `T ⊆ F`, the window relations
   `Σ_i [X^i]σ_T · s_{i+j} = 0` (`j + |T| < r`) hold iff `s` is, on `[0, r)`, a combination of the geometric
   sequences `τ^j`, `τ ∈ T` (Sylvester / the Peterson–Berlekamp key equation; no hypothesis on `|T|` vs
   `r`, any field).  For the GRS code with parity checks `Σ_x v(x) f(x) x^j = 0`, `j < r`
   (`grs_key_equation`, `grs_badAt_iff`, `exists_grs_badAt_iff`): agreement off `T` ⟺ the `σ_T`-window of
   the syndrome vanishes, and a bad challenge exists ⟺ the `2 × (r − |T|)` window has a nonzero `w`-row and
   all `2 × 2` minors zero.
2. **One-point lemma** (`one_point`, `card_rankLeOne_extensions_le_two`, `one_point_dichotomy`): if every
   nonzero codeword has weight `> |T₀| + 3` (`d(C) ≥ t + 3`, `t = |T₀| + 1`), a core `T₀` with window rank
   `≥ 2` has at most two one-point extensions of window rank `≤ 1`; otherwise `T₀` is bad one margin up, or
   the pair agrees off `T₀`, or `w` alone does.
3. **Padding lemma** (`padding`): if `T₀` is bad with challenge `γ` and `d(C) > |T₀| + 2`, then
   `T₀ ∪ {x}` is bad with the same `γ` for every `x ∉ T₀` except at most one.

Standard axioms, no `sorry`.
-/
import Proxigap.Locator

namespace Proxigap.Apolar

open Finset Polynomial

/-! ## 1. The key equation for any linear code -/

section General

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [DecidableEq F]

/-- The words vanishing on `S`. -/
def vanishOn (S : Finset ι) : Submodule F (ι → F) where
  carrier := {e | ∀ i ∈ S, e i = 0}
  add_mem' := by
    intro a b ha hb i hi
    simp [ha i hi, hb i hi]
  zero_mem' := by
    intro i _
    rfl
  smul_mem' := by
    intro c e he i hi
    simp [he i hi]

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
theorem mem_vanishOn {S : Finset ι} {e : ι → F} : e ∈ vanishOn S ↔ ∀ i ∈ S, e i = 0 :=
  Iff.rfl

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- **Key equation, coordinate-free.**  `f` agrees with `C` on `S` iff `f ∈ C ⊔ vanishOn S`. -/
theorem agreesOn_iff_mem_sup (C : Submodule F (ι → F)) (S : Finset ι) (f : ι → F) :
    AgreesOn (C : Set (ι → F)) S f ↔ f ∈ C ⊔ vanishOn S := by
  rw [Submodule.mem_sup]
  constructor
  · rintro ⟨c, hc, hfc⟩
    refine ⟨c, hc, f - c, mem_vanishOn.mpr fun i hi => ?_, by abel⟩
    simp [hfc i hi]
  · rintro ⟨c, hc, e, he, rfl⟩
    exact ⟨c, hc, fun i hi => by simp [mem_vanishOn.mp he i hi]⟩

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- **Key equation, parity-check form.**  For any linear map `H` with kernel `C`, `f` agrees with `C`
on `S` iff its syndrome `H f` lies in the image of the words vanishing on `S` (the span of the
parity-check columns `H e_i`, `i ∉ S`). -/
theorem agreesOn_iff_syndrome (C : Submodule F (ι → F)) {V : Type*} [AddCommGroup V]
    [Module F V] (H : (ι → F) →ₗ[F] V) (hC : LinearMap.ker H = C) (S : Finset ι) (f : ι → F) :
    AgreesOn (C : Set (ι → F)) S f ↔ H f ∈ (vanishOn S).map H := by
  rw [agreesOn_iff_mem_sup, ← hC]
  constructor
  · intro h
    obtain ⟨c, hc, e, he, rfl⟩ := Submodule.mem_sup.mp h
    exact ⟨e, he, by rw [map_add, LinearMap.mem_ker.mp hc, zero_add]⟩
  · rintro ⟨e, he, hHe⟩
    refine Submodule.mem_sup.mpr ⟨f - e, ?_, e, he, by abel⟩
    rw [LinearMap.mem_ker, map_sub, hHe, sub_self]

omit [Fintype ι] [DecidableEq ι] [Field F] [DecidableEq F] in
/-- Pair agreement is agreement of both words (any set of words). -/
theorem pairAgreesOn_iff (C : Set (ι → F)) (S : Finset ι) (u w : ι → F) :
    PairAgreesOn C S u w ↔ AgreesOn C S u ∧ AgreesOn C S w := by
  constructor
  · rintro ⟨c₁, h₁, c₂, h₂, h⟩
    exact ⟨⟨c₁, h₁, fun i hi => (h i hi).1⟩, ⟨c₂, h₂, fun i hi => (h i hi).2⟩⟩
  · rintro ⟨⟨c₁, h₁, h₁'⟩, ⟨c₂, h₂, h₂'⟩⟩
    exact ⟨c₁, h₁, c₂, h₂, fun i hi => ⟨h₁' i hi, h₂' i hi⟩⟩

omit [Fintype ι] [DecidableEq ι] [Field F] [DecidableEq F] in
/-- Agreement on a set implies agreement on every subset. -/
theorem AgreesOn.mono {C : Set (ι → F)} {S S' : Finset ι} {f : ι → F} (h : AgreesOn C S f)
    (hS : S' ⊆ S) : AgreesOn C S' f := by
  obtain ⟨c, hc, hfc⟩ := h
  exact ⟨c, hc, fun i hi => hfc i (hS hi)⟩

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- Agreement is invariant under scaling (linear codes). -/
theorem AgreesOn.smul {C : Submodule F (ι → F)} {S : Finset ι} {f : ι → F}
    (h : AgreesOn (C : Set (ι → F)) S f) (a : F) : AgreesOn (C : Set (ι → F)) S (a • f) := by
  obtain ⟨c, hc, hfc⟩ := h
  exact ⟨a • c, C.smul_mem a hc, fun i hi => by simp [hfc i hi]⟩

/-- **Def. 4.3 at a fixed error set** `T` (agreement set `Tᶜ`): `γ` is a bad challenge of the line
`u + γ w` with error set `T`. -/
def BadAt (C : Submodule F (ι → F)) (T : Finset ι) (u w : ι → F) (γ : F) : Prop :=
  AgreesOn (C : Set (ι → F)) Tᶜ (u + γ • w) ∧ ¬ PairAgreesOn (C : Set (ι → F)) Tᶜ u w

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- Agreement as vanishing in the quotient by `C ⊔ vanishOn S` (the coordinate-free window). -/
theorem agreesOn_iff_mkQ (C : Submodule F (ι → F)) (S : Finset ι) (f : ι → F) :
    AgreesOn (C : Set (ι → F)) S f ↔ (C ⊔ vanishOn S).mkQ f = 0 := by
  rw [agreesOn_iff_mem_sup, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]

omit [DecidableEq F] in
/-- **Rank exactly one, abstractly.**  In any vector space, some `γ` has `U + γ W = 0` with
`(U, W) ≠ (0, 0)` iff `W ≠ 0` and `U` is a multiple of `W`. -/
theorem exists_bad_iff_rankOne {V : Type*} [AddCommGroup V] [Module F V] (U W : V) :
    (∃ γ : F, U + γ • W = 0 ∧ ¬ (U = 0 ∧ W = 0)) ↔ (W ≠ 0 ∧ ∃ l : F, U = l • W) := by
  constructor
  · rintro ⟨γ, h, hn⟩
    have hW : W ≠ 0 := by
      intro hW
      apply hn
      refine ⟨?_, hW⟩
      simpa [hW] using h
    exact ⟨hW, -γ, by rw [neg_smul, eq_neg_iff_add_eq_zero]; exact h⟩
  · rintro ⟨hW, l, rfl⟩
    exact ⟨-l, by rw [neg_smul, add_neg_cancel], fun h => hW h.2⟩

omit [DecidableEq F] in
/-- The bad challenge is unique once the `w`-column is nonzero. -/
theorem bad_unique {V : Type*} [AddCommGroup V] [Module F V] {U W : V} (hW : W ≠ 0) {γ γ' : F}
    (h : U + γ • W = 0) (h' : U + γ' • W = 0) : γ = γ' := by
  have : (γ - γ') • W = 0 := by
    rw [sub_smul, show γ • W - γ' • W = (U + γ • W) - (U + γ' • W) by abel, h, h', sub_zero]
  rcases smul_eq_zero.mp this with h0 | h0
  · exact sub_eq_zero.mp h0
  · exact absurd h0 hW

omit [DecidableEq F] in
/-- `BadAt` in the quotient: `[u] + γ [w] = 0` and not both classes zero. -/
theorem badAt_iff_mkQ (C : Submodule F (ι → F)) (T : Finset ι) (u w : ι → F) (γ : F) :
    BadAt C T u w γ ↔
      (C ⊔ vanishOn Tᶜ).mkQ u + γ • (C ⊔ vanishOn Tᶜ).mkQ w = 0 ∧
        ¬ ((C ⊔ vanishOn Tᶜ).mkQ u = 0 ∧ (C ⊔ vanishOn Tᶜ).mkQ w = 0) := by
  rw [BadAt, pairAgreesOn_iff, agreesOn_iff_mkQ, agreesOn_iff_mkQ, agreesOn_iff_mkQ, map_add,
    map_smul]

omit [DecidableEq F] in
/-- **Bad ⟺ rank exactly one with a nonzero `w`-column** (any linear code, any field). -/
theorem exists_badAt_iff (C : Submodule F (ι → F)) (T : Finset ι) (u w : ι → F) :
    (∃ γ, BadAt C T u w γ) ↔
      ((C ⊔ vanishOn Tᶜ).mkQ w ≠ 0 ∧
        ∃ l : F, (C ⊔ vanishOn Tᶜ).mkQ u = l • (C ⊔ vanishOn Tᶜ).mkQ w) := by
  simp only [badAt_iff_mkQ]
  exact exists_bad_iff_rankOne _ _

omit [DecidableEq F] in
/-- The bad challenge of an error set is unique. -/
theorem badAt_unique {C : Submodule F (ι → F)} {T : Finset ι} {u w : ι → F} {γ γ' : F}
    (h : BadAt C T u w γ) (h' : BadAt C T u w γ') : γ = γ' := by
  rw [badAt_iff_mkQ] at h h'
  have hW : (C ⊔ vanishOn Tᶜ).mkQ w ≠ 0 :=
    ((exists_bad_iff_rankOne _ _).mp ⟨γ, h⟩).1
  exact bad_unique hW h.1 h'.1

end General

/-! ## 1'. The Hankel form of the key equation -/

section Hankel

variable {F : Type*} [Field F] [DecidableEq F]

/-- The left shift on sequences, `(S s)_j = s_{j+1}`. -/
def shiftL : Module.End F (ℕ → F) := LinearMap.funLeft F F fun j => j + 1

omit [DecidableEq F] in
theorem shiftL_pow_apply (i : ℕ) (s : ℕ → F) (j : ℕ) : ((shiftL ^ i) s) j = s (j + i) := by
  induction i generalizing s j with
  | zero => simp
  | succ i ih =>
    rw [pow_succ, Module.End.mul_apply, ih]
    simp [shiftL, LinearMap.funLeft_apply, add_assoc]

/-- The window operator `p(S)`: `(win p s)_j = Σ_i [X^i]p · s_{i+j}`.  For `p = σ_T` and `s` the
syndrome, its first `r − |T|` entries are the window of Statement 3 (the catalecticant times `σ_T`). -/
noncomputable def win (p : F[X]) : Module.End F (ℕ → F) := aeval shiftL p

omit [DecidableEq F] in
theorem win_apply (p : F[X]) (s : ℕ → F) (j : ℕ) :
    win p s j = ∑ i ∈ range (p.natDegree + 1), p.coeff i * s (j + i) := by
  rw [win, aeval_eq_sum_range]
  simp [Finset.sum_apply, shiftL_pow_apply]

omit [DecidableEq F] in
theorem win_mul (p q : F[X]) : win (p * q) = win p * win q := map_mul _ _ _

omit [DecidableEq F] in
theorem win_X_sub_C_apply (x : F) (s : ℕ → F) (j : ℕ) :
    win (X - C x) s j = s (j + 1) - x * s j := by
  simp [win, shiftL, LinearMap.funLeft_apply, Module.algebraMap_end_apply]

omit [DecidableEq F] in
theorem natDegree_locator (T : Finset F) : (locator T).natDegree = T.card := by
  rw [locator]
  exact natDegree_finsetProd_X_sub_C_eq_card T id

omit [DecidableEq F] in
/-- The window of a geometric sequence: `(win p (τ^·))_j = τ^j p(τ)`. -/
theorem win_geom (p : F[X]) (τ : F) (j : ℕ) : win p (fun m => τ ^ m) j = τ ^ j * p.eval τ := by
  rw [win_apply, eval_eq_sum_range, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  ring

/-- The forward half of the key equation, by induction on `T`: a sequence satisfying the
`σ_T`-recurrence on `[0, r)` is a combination of the geometric sequences of `T` there. -/
theorem hankel_key_mp (T : Finset F) : ∀ (s : ℕ → F) (r : ℕ),
    (∀ j, j + T.card < r → win (locator T) s j = 0) →
      ∃ a : F → F, ∀ j < r, s j = ∑ τ ∈ T, a τ * τ ^ j := by
  induction T using Finset.induction_on with
  | empty =>
    intro s r h
    refine ⟨fun _ => 0, fun j hj => ?_⟩
    have := h j (by simpa using hj)
    simpa [locator, win] using this
  | insert x T hx ih =>
    intro s r h
    set s' : ℕ → F := fun j => s (j + 1) - x * s j with hs'
    have hrec : ∀ j, j + T.card < r - 1 → win (locator T) s' j = 0 := by
      intro j hj
      have h1 := h j (by rw [card_insert_of_notMem hx]; omega)
      have hmul : locator (insert x T) = locator T * (X - C x) := by
        rw [locator, prod_insert hx, mul_comm, ← locator]
      have hlin : win (X - C x) s = s' := by
        funext m
        rw [win_X_sub_C_apply]
      rw [hmul, win_mul, Module.End.mul_apply, hlin] at h1
      exact h1
    obtain ⟨a', ha'⟩ := ih s' (r - 1) hrec
    set b : F → F := fun τ => a' τ / (τ - x) with hb
    set a0 : F := s 0 - ∑ τ ∈ T, b τ with ha0
    have key : ∀ j < r, s j = a0 * x ^ j + ∑ τ ∈ T, b τ * τ ^ j := by
      intro j
      induction j with
      | zero => intro _; simp [ha0]
      | succ j ihj =>
        intro hj
        have hs'j := ha' j (by omega)
        have hsj : s (j + 1) = x * s j + s' j := by simp [hs']
        rw [hsj, ihj (by omega), hs'j]
        have hbτ : ∀ τ ∈ T, a' τ * τ ^ j = b τ * τ ^ (j + 1) - x * (b τ * τ ^ j) := by
          intro τ hτ
          have hne : τ - x ≠ 0 := sub_ne_zero.mpr fun h => hx (h ▸ hτ)
          simp only [hb]
          field_simp
          ring
        rw [sum_congr rfl hbτ, sum_sub_distrib, ← mul_sum]
        ring
    refine ⟨fun τ => if τ = x then a0 else b τ, fun j hj => ?_⟩
    rw [key j hj, sum_insert hx]
    beta_reduce
    rw [if_pos rfl]
    congr 1
    refine sum_congr rfl fun τ hτ => ?_
    rw [if_neg (show τ ≠ x from fun h => hx (h ▸ hτ))]

/-- **Sylvester's key equation (Hankel form).**  For distinct points `T ⊆ F`, a sequence `s`
satisfies the `σ_T`-window relations `Σ_i [X^i]σ_T · s_{i+j} = 0` for all `j` with `j + |T| < r` iff on
`[0, r)` it is a linear combination of the geometric sequences `(τ^j)_j`, `τ ∈ T`. -/
theorem hankel_key (T : Finset F) (s : ℕ → F) (r : ℕ) :
    (∀ j, j + T.card < r → win (locator T) s j = 0) ↔
      ∃ a : F → F, ∀ j < r, s j = ∑ τ ∈ T, a τ * τ ^ j := by
  refine ⟨hankel_key_mp T s r, ?_⟩
  rintro ⟨a, ha⟩ j hj
  rw [win_apply, natDegree_locator]
  have hterm : ∀ i ∈ range (T.card + 1), (locator T).coeff i * s (j + i) =
      ∑ τ ∈ T, a τ * τ ^ j * ((locator T).coeff i * τ ^ i) := by
    intro i hi
    rw [ha (j + i) (by simp at hi; omega), mul_sum]
    refine sum_congr rfl fun τ _ => ?_
    ring
  rw [sum_congr rfl hterm, sum_comm]
  refine sum_eq_zero fun τ hτ => ?_
  rw [← mul_sum]
  have hev : (locator T).eval τ = ∑ i ∈ range (T.card + 1), (locator T).coeff i * τ ^ i := by
    rw [eval_eq_sum_range, natDegree_locator]
  rw [← hev, (locator_eval_eq_zero_iff T τ).mpr hτ, mul_zero]

end Hankel

/-! ## 1''. Generalized Reed–Solomon codes given by their parity checks -/

section GRS

variable {F : Type*} [Field F] [DecidableEq F]

/-- The syndrome of a word on `D` for the column weights `v`: `s_j(f) = Σ_{x ∈ D} v(x) f(x) x^j`. -/
noncomputable def synd (D : Finset F) (v : F → F) : (↥D → F) →ₗ[F] (ℕ → F) where
  toFun f j := ∑ x : ↥D, v x * f x * (x : F) ^ j
  map_add' f g := by
    funext j
    simp [mul_add, add_mul, sum_add_distrib]
  map_smul' c f := by
    funext j
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, mul_sum]
    refine sum_congr rfl fun x _ => ?_
    ring

omit [DecidableEq F] in
theorem synd_apply (D : Finset F) (v : F → F) (f : ↥D → F) (j : ℕ) :
    synd D v f j = ∑ x : ↥D, v x * f x * (x : F) ^ j := rfl

/-- The code with parity checks `s_j = 0`, `j < r` — a generalized Reed–Solomon code (for the weights
`v(x) = ∏_{y ≠ x}(x − y)⁻¹` it is `RS[D, |D| − r]`). -/
def grsCode (D : Finset F) (v : F → F) (r : ℕ) : Submodule F (↥D → F) where
  carrier := {f | ∀ j < r, synd D v f j = 0}
  add_mem' := by
    intro f g hf hg j hj
    rw [map_add, Pi.add_apply, hf j hj, hg j hj, add_zero]
  zero_mem' := by
    intro j _
    rw [map_zero, Pi.zero_apply]
  smul_mem' := by
    intro c f hf j hj
    rw [map_smul, Pi.smul_apply, hf j hj, smul_zero]

/-- An error set of `D` as a finset of field points. -/
def pts {D : Finset F} (T : Finset ↥D) : Finset F := T.map (Function.Embedding.subtype _)

omit [Field F] [DecidableEq F] in
theorem card_pts {D : Finset F} (T : Finset ↥D) : (pts T).card = T.card := card_map _

/-- Agreement off `T` ⟺ the syndrome is, on `[0, r)`, a combination of the columns of `T`. -/
theorem grs_agreesOn_iff_span (D : Finset F) (v : F → F) (r : ℕ) (hv : ∀ x ∈ D, v x ≠ 0)
    (T : Finset ↥D) (f : ↥D → F) :
    AgreesOn (grsCode D v r : Set (↥D → F)) Tᶜ f ↔
      ∃ a : F → F, ∀ j < r, synd D v f j = ∑ τ ∈ pts T, a τ * τ ^ j := by
  constructor
  · rintro ⟨c, hc, hfc⟩
    refine ⟨fun τ => if h : τ ∈ D then v τ * (f ⟨τ, h⟩ - c ⟨τ, h⟩) else 0, fun j hj => ?_⟩
    have hsplit : synd D v f j = synd D v (f - c) j := by
      rw [map_sub, Pi.sub_apply, hc j hj, sub_zero]
    rw [hsplit, synd_apply, pts, sum_map]
    rw [← sum_subset (subset_univ T)]
    · refine sum_congr rfl fun x _ => ?_
      simp [x.2]
    · intro x _ hx
      have : f x = c x := hfc x (by simpa using hx)
      simp [this]
  · rintro ⟨a, ha⟩
    set e : ↥D → F := fun x => if x ∈ T then a x / v x else 0 with he
    refine ⟨f - e, fun j hj => ?_, fun i hi => ?_⟩
    · rw [map_sub, Pi.sub_apply, ha j hj, synd_apply, pts, sum_map, sub_eq_zero]
      rw [← sum_subset (subset_univ T)]
      · refine sum_congr rfl fun x hx => ?_
        have hvx : v x ≠ 0 := hv x x.2
        simp only [he, if_pos hx, Function.Embedding.coe_subtype]
        field_simp
      · intro x _ hx
        simp [he, hx]
    · have : i ∉ T := by simpa using hi
      simp [he, this]

/-- **Sylvester's key equation for GRS codes.**  `f` agrees with the code off `T` iff the `σ_T`-window
of its syndrome vanishes: `Σ_i [X^i]σ_T · s_{i+j}(f) = 0` for all `j` with `j + |T| < r`. -/
theorem grs_key_equation (D : Finset F) (v : F → F) (r : ℕ) (hv : ∀ x ∈ D, v x ≠ 0)
    (T : Finset ↥D) (f : ↥D → F) :
    AgreesOn (grsCode D v r : Set (↥D → F)) Tᶜ f ↔
      ∀ j, j + T.card < r → win (locator (pts T)) (synd D v f) j = 0 := by
  rw [grs_agreesOn_iff_span D v r hv, ← hankel_key, card_pts]

omit [DecidableEq F] in
/-- The window is linear in the word. -/
theorem win_synd_add_smul (D : Finset F) (v : F → F) (p : F[X]) (u w : ↥D → F) (γ : F)
    (j : ℕ) : win p (synd D v (u + γ • w)) j =
      win p (synd D v u) j + γ * win p (synd D v w) j := by
  rw [map_add, map_smul, map_add, map_smul]
  rfl

/-- **Bad in window form (GRS).**  `γ` is bad with error set `T` iff the window rows satisfy
`U_j + γ W_j = 0` for all `j + |T| < r`, and `U`, `W` are not both zero there. -/
theorem grs_badAt_iff (D : Finset F) (v : F → F) (r : ℕ) (hv : ∀ x ∈ D, v x ≠ 0)
    (T : Finset ↥D) (u w : ↥D → F) (γ : F) :
    BadAt (grsCode D v r) T u w γ ↔
      (∀ j, j + T.card < r →
          win (locator (pts T)) (synd D v u) j + γ * win (locator (pts T)) (synd D v w) j = 0) ∧
        ¬ ((∀ j, j + T.card < r → win (locator (pts T)) (synd D v u) j = 0) ∧
            (∀ j, j + T.card < r → win (locator (pts T)) (synd D v w) j = 0)) := by
  rw [BadAt, pairAgreesOn_iff, grs_key_equation D v r hv, grs_key_equation D v r hv,
    grs_key_equation D v r hv]
  simp only [win_synd_add_smul]

omit [DecidableEq F] in
/-- Rank exactly one, in coordinates: some `γ` kills `U + γ W` on the index set `P` with `(U, W)` not
identically zero there iff `W` is somewhere nonzero on `P` and every `2 × 2` minor vanishes. -/
theorem exists_bad_iff_minors (P : ℕ → Prop) (U W : ℕ → F) :
    (∃ γ : F, (∀ j, P j → U j + γ * W j = 0) ∧ ¬ ((∀ j, P j → U j = 0) ∧ (∀ j, P j → W j = 0))) ↔
      ((∃ j, P j ∧ W j ≠ 0) ∧ ∀ i j, P i → P j → U i * W j = U j * W i) := by
  constructor
  · rintro ⟨γ, h, hn⟩
    have hW : ∃ j, P j ∧ W j ≠ 0 := by
      by_contra hc
      push Not at hc
      exact hn ⟨fun j hj => by simpa [hc j hj] using h j hj, hc⟩
    refine ⟨hW, fun i j hi hj => ?_⟩
    have h1 := h i hi
    have h2 := h j hj
    linear_combination W j * h1 - W i * h2
  · rintro ⟨⟨j₀, hj₀, hW₀⟩, hm⟩
    refine ⟨-(U j₀ / W j₀), fun j hj => ?_, fun h => hW₀ (h.2 j₀ hj₀)⟩
    have := hm j j₀ hj hj₀
    field_simp
    linear_combination this

/-- **Bad ⟺ rank exactly one (GRS, minors form).**  Some challenge is bad with error set `T` iff the
`2 × (r − |T|)` window `[U; W]` of `σ_T` has a nonzero `w`-row and all its `2 × 2` minors vanish. -/
theorem exists_grs_badAt_iff (D : Finset F) (v : F → F) (r : ℕ) (hv : ∀ x ∈ D, v x ≠ 0)
    (T : Finset ↥D) (u w : ↥D → F) :
    (∃ γ, BadAt (grsCode D v r) T u w γ) ↔
      ((∃ j, j + T.card < r ∧ win (locator (pts T)) (synd D v w) j ≠ 0) ∧
        ∀ i j, i + T.card < r → j + T.card < r →
          win (locator (pts T)) (synd D v u) i * win (locator (pts T)) (synd D v w) j =
            win (locator (pts T)) (synd D v u) j * win (locator (pts T)) (synd D v w) i) := by
  simp only [grs_badAt_iff D v r hv]
  exact exists_bad_iff_minors (fun j => j + T.card < r) _ _

end GRS

/-! ## 2–3. The one-point lemma and the padding lemma (any linear code) -/

section OnePoint

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [DecidableEq F]

/-- `d(C) > m`: every nonzero codeword has more than `m` nonzero coordinates. -/
def DistGT (C : Submodule F (ι → F)) (m : ℕ) : Prop :=
  ∀ c ∈ C, (univ.filter fun i => c i ≠ 0).card ≤ m → c = 0

/-- The pencil `(u, w)` has window rank `≤ 1` at the error set `T`: a nontrivial combination of `u`
and `w` agrees with `C` off `T`. -/
def RankLeOne (C : Submodule F (ι → F)) (T : Finset ι) (u w : ι → F) : Prop :=
  ∃ α β : F, (α ≠ 0 ∨ β ≠ 0) ∧ AgreesOn (C : Set (ι → F)) Tᶜ (α • u + β • w)

omit [DecidableEq F] in
theorem rankLeOne_of_badAt {C : Submodule F (ι → F)} {T : Finset ι} {u w : ι → F} {γ : F}
    (h : BadAt C T u w γ) : RankLeOne C T u w :=
  ⟨1, γ, Or.inl one_ne_zero, by simpa using h.1⟩

omit [DecidableEq F] in
/-- Window rank `≤ 1` passes to every larger error set. -/
theorem RankLeOne.mono {C : Submodule F (ι → F)} {T T' : Finset ι} {u w : ι → F}
    (h : RankLeOne C T u w) (hT : T ⊆ T') : RankLeOne C T' u w := by
  obtain ⟨α, β, hne, hag⟩ := h
  exact ⟨α, β, hne, AgreesOn.mono hag (compl_subset_compl.mpr hT)⟩

/-- Window rank `≤ 1` read in Def. 4.3: some challenge makes `u + γ w` agree off `T`, or `w` alone does. -/
theorem rankLeOne_iff (C : Submodule F (ι → F)) (T : Finset ι) (u w : ι → F) :
    RankLeOne C T u w ↔
      (∃ γ : F, AgreesOn (C : Set (ι → F)) Tᶜ (u + γ • w)) ∨ AgreesOn (C : Set (ι → F)) Tᶜ w := by
  constructor
  · rintro ⟨α, β, hne, hag⟩
    by_cases hα : α = 0
    · right
      have hβ : β ≠ 0 := hne.resolve_left (not_not.mpr hα)
      have := AgreesOn.smul hag β⁻¹
      simpa [hα, smul_smul, inv_mul_cancel₀ hβ] using this
    · left
      refine ⟨α⁻¹ * β, ?_⟩
      have := AgreesOn.smul hag α⁻¹
      simpa [smul_add, smul_smul, inv_mul_cancel₀ hα] using this
  · rintro (⟨γ, h⟩ | h)
    · exact ⟨1, γ, Or.inl one_ne_zero, by simpa using h⟩
    · exact ⟨0, 1, Or.inr one_ne_zero, by simpa using h⟩

/-- Among three vectors of `F²`, the first nonzero, there is a nontrivial linear relation. -/
theorem exists_rel3 (a₁ b₁ a₂ b₂ a₃ b₃ : F) (h1 : a₁ ≠ 0 ∨ b₁ ≠ 0) :
    ∃ l₁ l₂ l₃ : F, (l₁ ≠ 0 ∨ l₂ ≠ 0 ∨ l₃ ≠ 0) ∧
      l₁ * a₁ + l₂ * a₂ + l₃ * a₃ = 0 ∧ l₁ * b₁ + l₂ * b₂ + l₃ * b₃ = 0 := by
  by_cases hd : a₁ * b₂ - a₂ * b₁ = 0
  · by_cases ha : a₁ = 0
    · have hb : b₁ ≠ 0 := h1.resolve_left (not_not.mpr ha)
      refine ⟨b₂, -b₁, 0, Or.inr (Or.inl (neg_ne_zero.mpr hb)), ?_, by ring⟩
      linear_combination hd
    · refine ⟨a₂, -a₁, 0, Or.inr (Or.inl (neg_ne_zero.mpr ha)), by ring, ?_⟩
      linear_combination -hd
  · exact ⟨a₂ * b₃ - a₃ * b₂, a₃ * b₁ - a₁ * b₃, a₁ * b₂ - a₂ * b₁, Or.inr (Or.inr hd),
      by ring, by ring⟩

/-- **The one-point lemma** (round note §183(a), any linear code).  If `d(C) > |T₀| + 3` and three
distinct points `x₁, x₂, x₃ ∉ T₀` each give an error set `T₀ ∪ {xᵢ}` of window rank `≤ 1`, then `T₀`
itself has window rank `≤ 1`. -/
theorem one_point (C : Submodule F (ι → F)) (T₀ : Finset ι) (hd : DistGT C (T₀.card + 3))
    {u w : ι → F} {x₁ x₂ x₃ : ι} (h12 : x₁ ≠ x₂) (h13 : x₁ ≠ x₃) (h23 : x₂ ≠ x₃)
    (h1 : x₁ ∉ T₀) (h2 : x₂ ∉ T₀) (h3 : x₃ ∉ T₀)
    (r1 : RankLeOne C (insert x₁ T₀) u w) (r2 : RankLeOne C (insert x₂ T₀) u w)
    (r3 : RankLeOne C (insert x₃ T₀) u w) : RankLeOne C T₀ u w := by
  obtain ⟨α₁, β₁, hn₁, c₁, hc₁, e₁⟩ := r1
  obtain ⟨α₂, β₂, hn₂, c₂, hc₂, e₂⟩ := r2
  obtain ⟨α₃, β₃, hn₃, c₃, hc₃, e₃⟩ := r3
  obtain ⟨l₁, l₂, l₃, hl, ha, hb⟩ := exists_rel3 α₁ β₁ α₂ β₂ α₃ β₃ hn₁
  -- the residuals `εᵢ = αᵢ u + βᵢ w − cᵢ` vanish off `T₀ ∪ {xᵢ}`
  set ε : (ι → F) → F → F → ι → F := fun c α β i => (α • u + β • w) i - c i with hε
  have van : ∀ {c : ι → F} {α β : F} {x : ι},
      (∀ i ∈ (insert x T₀)ᶜ, (α • u + β • w) i = c i) → ∀ i, i ∉ insert x T₀ → ε c α β i = 0 := by
    intro c α β x hc i hi
    simp only [hε, hc i (mem_compl.mpr hi), sub_self]
  -- `E = −Σ lᵢ cᵢ` is a codeword equal to `Σ lᵢ εᵢ`
  set E : ι → F := -(l₁ • c₁ + l₂ • c₂ + l₃ • c₃) with hE
  have hEC : E ∈ C := C.neg_mem (C.add_mem (C.add_mem (C.smul_mem _ hc₁) (C.smul_mem _ hc₂))
    (C.smul_mem _ hc₃))
  have hEε : ∀ i, E i = l₁ * ε c₁ α₁ β₁ i + l₂ * ε c₂ α₂ β₂ i + l₃ * ε c₃ α₃ β₃ i := by
    intro i
    simp only [hE, hε, Pi.neg_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination (-(u i)) * ha - (w i) * hb
  -- its support lies in `T₀ ∪ {x₁, x₂, x₃}`, so it is zero
  have hsupp : (univ.filter fun i => E i ≠ 0) ⊆ insert x₁ (insert x₂ (insert x₃ T₀)) := by
    intro i hi
    by_contra hni
    have hi' : E i ≠ 0 := (mem_filter.mp hi).2
    apply hi'
    rw [hEε i, van e₁ i (by simp at hni ⊢; tauto), van e₂ i (by simp at hni ⊢; tauto),
      van e₃ i (by simp at hni ⊢; tauto)]
    ring
  have hcard : (univ.filter fun i => E i ≠ 0).card ≤ T₀.card + 3 := by
    refine (card_le_card hsupp).trans ?_
    refine (card_insert_le _ _).trans ?_
    have := (card_insert_le x₂ (insert x₃ T₀)).trans (Nat.succ_le_succ (card_insert_le x₃ T₀))
    omega
  have hE0 : E = 0 := hd E hEC hcard
  -- evaluate at the three points
  have at1 : l₁ * ε c₁ α₁ β₁ x₁ = 0 := by
    have := hEε x₁
    rw [hE0, Pi.zero_apply, van e₂ x₁ (by simp [h12, h1]), van e₃ x₁ (by simp [h13, h1])] at this
    linear_combination -this
  have at2 : l₂ * ε c₂ α₂ β₂ x₂ = 0 := by
    have := hEε x₂
    rw [hE0, Pi.zero_apply, van e₁ x₂ (by simp [h12.symm, h2]), van e₃ x₂ (by simp [h23, h2])]
      at this
    linear_combination -this
  have at3 : l₃ * ε c₃ α₃ β₃ x₃ = 0 := by
    have := hEε x₃
    rw [hE0, Pi.zero_apply, van e₁ x₃ (by simp [h13.symm, h3]), van e₂ x₃ (by simp [h23.symm, h3])]
      at this
    linear_combination -this
  -- the point whose coefficient is nonzero has a residual vanishing off `T₀`
  have finish : ∀ {c : ι → F} {α β : F} {x : ι}, c ∈ C → (α ≠ 0 ∨ β ≠ 0) →
      (∀ i ∈ (insert x T₀)ᶜ, (α • u + β • w) i = c i) → ε c α β x = 0 → RankLeOne C T₀ u w := by
    intro c α β x hc hne hag hx
    refine ⟨α, β, hne, c, hc, fun i hi => ?_⟩
    by_cases hix : i = x
    · subst hix
      simpa [hε, sub_eq_zero] using hx
    · exact hag i (by simpa [hix] using hi)
  rcases hl with hl | hl | hl
  · exact finish hc₁ hn₁ e₁ ((mul_eq_zero.mp at1).resolve_left hl)
  · exact finish hc₂ hn₂ e₂ ((mul_eq_zero.mp at2).resolve_left hl)
  · exact finish hc₃ hn₃ e₃ ((mul_eq_zero.mp at3).resolve_left hl)

open scoped Classical in
/-- **At most two one-point extensions.**  If `d(C) > |T₀| + 3` and `T₀` has window rank `≥ 2`, at most
two points `x ∉ T₀` give an error set `T₀ ∪ {x}` of window rank `≤ 1`. -/
theorem card_rankLeOne_extensions_le_two (C : Submodule F (ι → F)) (T₀ : Finset ι)
    (hd : DistGT C (T₀.card + 3)) {u w : ι → F} (h : ¬ RankLeOne C T₀ u w) :
    (T₀ᶜ.filter fun x => RankLeOne C (insert x T₀) u w).card ≤ 2 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨x₁, hx₁, x₂, hx₂, x₃, hx₃, h12, h13, h23⟩ := two_lt_card.mp hlt
  simp only [mem_filter, mem_compl] at hx₁ hx₂ hx₃
  exact h (one_point C T₀ hd h12 h13 h23 hx₁.1 hx₂.1 hx₃.1 hx₁.2 hx₂.2 hx₃.2)

open scoped Classical in
/-- **The one-point dichotomy in Def. 4.3 terms.**  If `d(C) > |T₀| + 3`, then either at most two
one-point extensions of the core `T₀` are bad error sets, or `T₀` is itself bad (one margin up), or the
pair `(u, w)` agrees with `C` off `T₀` (correlated agreement), or `w` alone does. -/
theorem one_point_dichotomy (C : Submodule F (ι → F)) (T₀ : Finset ι)
    (hd : DistGT C (T₀.card + 3)) (u w : ι → F) :
    (T₀ᶜ.filter fun x => ∃ γ, BadAt C (insert x T₀) u w γ).card ≤ 2 ∨
      (∃ γ, BadAt C T₀ u w γ) ∨ PairAgreesOn (C : Set (ι → F)) T₀ᶜ u w ∨
        AgreesOn (C : Set (ι → F)) T₀ᶜ w := by
  by_cases h : RankLeOne C T₀ u w
  · right
    rcases (rankLeOne_iff C T₀ u w).mp h with ⟨γ, hγ⟩ | hw
    · by_cases hp : PairAgreesOn (C : Set (ι → F)) T₀ᶜ u w
      · exact Or.inr (Or.inl hp)
      · exact Or.inl ⟨γ, hγ, hp⟩
    · exact Or.inr (Or.inr hw)
  · left
    refine (card_le_card fun x hx => ?_).trans (card_rankLeOne_extensions_le_two C T₀ hd h)
    simp only [mem_filter] at hx ⊢
    obtain ⟨γ, hγ⟩ := hx.2
    exact ⟨hx.1, rankLeOne_of_badAt hγ⟩

/-- Agreement off `T₀ ∪ {x}` and off `T₀ ∪ {x'}` (`x ≠ x'`) gives agreement off `T₀` when
`d(C) > |T₀| + 2`. -/
theorem agreesOn_of_two (C : Submodule F (ι → F)) (T₀ : Finset ι) (hd : DistGT C (T₀.card + 2))
    {x x' : ι} (hxx : x ≠ x') {f : ι → F}
    (h : AgreesOn (C : Set (ι → F)) (insert x T₀)ᶜ f)
    (h' : AgreesOn (C : Set (ι → F)) (insert x' T₀)ᶜ f) : AgreesOn (C : Set (ι → F)) T₀ᶜ f := by
  obtain ⟨c, hc, hfc⟩ := h
  obtain ⟨c', hc', hfc'⟩ := h'
  have hD : c - c' ∈ C := C.sub_mem hc hc'
  have hsupp : (univ.filter fun i => (c - c') i ≠ 0) ⊆ insert x (insert x' T₀) := by
    intro i hi
    by_contra hni
    have hi' : (c - c') i ≠ 0 := (mem_filter.mp hi).2
    apply hi'
    have hx1 : i ∉ insert x T₀ := by simp at hni ⊢; tauto
    have hx2 : i ∉ insert x' T₀ := by simp at hni ⊢; tauto
    rw [Pi.sub_apply, ← hfc i (by simpa using hx1), ← hfc' i (by simpa using hx2), sub_self]
  have hcard : (univ.filter fun i => (c - c') i ≠ 0).card ≤ T₀.card + 2 := by
    refine (card_le_card hsupp).trans ?_
    refine (card_insert_le _ _).trans ?_
    have := card_insert_le x' T₀
    omega
  have hcc : c = c' := sub_eq_zero.mp (hd _ hD hcard)
  refine ⟨c, hc, fun i hi => ?_⟩
  have hiT : i ∉ T₀ := by simpa using hi
  by_cases hix : i = x
  · subst hix
    rw [hcc]
    exact hfc' i (by simp [hxx, hiT])
  · exact hfc i (by simp [hix, hiT])

open scoped Classical in
/-- **The padding lemma.**  If `T₀` is a bad error set with challenge `γ` and `d(C) > |T₀| + 2`, then
`T₀ ∪ {x}` is a bad error set with the same challenge `γ` for every `x ∉ T₀` except at most one. -/
theorem padding (C : Submodule F (ι → F)) (T₀ : Finset ι) (hd : DistGT C (T₀.card + 2))
    {u w : ι → F} {γ : F} (hbad : BadAt C T₀ u w γ) :
    (T₀ᶜ.filter fun x => ¬ BadAt C (insert x T₀) u w γ).card ≤ 1 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨x, hx, x', hx', hxx⟩ := one_lt_card.mp hlt
  simp only [mem_filter, mem_compl] at hx hx'
  -- the agreement of `u + γ w` passes to the smaller agreement sets, so the pair agrees there
  have hpair : ∀ y, ¬ BadAt C (insert y T₀) u w γ →
      PairAgreesOn (C : Set (ι → F)) (insert y T₀)ᶜ u w := by
    intro y hy
    by_contra hp
    exact hy ⟨AgreesOn.mono hbad.1 (compl_subset_compl.mpr (subset_insert y T₀)), hp⟩
  obtain ⟨hu, hw⟩ := (pairAgreesOn_iff _ _ _ _).mp (hpair x hx.2)
  obtain ⟨hu', hw'⟩ := (pairAgreesOn_iff _ _ _ _).mp (hpair x' hx'.2)
  exact hbad.2 ((pairAgreesOn_iff _ _ _ _).mpr
    ⟨agreesOn_of_two C T₀ hd hxx hu hu', agreesOn_of_two C T₀ hd hxx hw hw'⟩)

open scoped Classical in
/-- Padding, positive form: every `x ∉ T₀` outside an exceptional set of size `≤ 1` gives a bad error
set `T₀ ∪ {x}` with the challenge of `T₀`. -/
theorem padding_card (C : Submodule F (ι → F)) (T₀ : Finset ι) (hd : DistGT C (T₀.card + 2))
    {u w : ι → F} {γ : F} (hbad : BadAt C T₀ u w γ) :
    T₀ᶜ.card ≤ (T₀ᶜ.filter fun x => BadAt C (insert x T₀) u w γ).card + 1 := by
  have h := card_filter_add_card_filter_not (s := T₀ᶜ)
    (fun x => BadAt C (insert x T₀) u w γ)
  have := padding C T₀ hd hbad
  omega

end OnePoint

end Proxigap.Apolar
