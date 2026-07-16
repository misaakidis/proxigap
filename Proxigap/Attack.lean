/-
Proxigap: Lemma 6.12 of [ABF26] — a large list around a pair of words
yields a large *winning set* of challenges for the batching protocol
(Construction 6.9), i.e. a concrete soundness attack.

Setting (faithful to §6.3 of the paper, protocol machinery stripped to its
combinatorial core): the prover is committed to `f₁, f₂ : ι → F` and to
claimed linear values `μ₁, μ₂` of the encoded messages under a functional
`v`; the verifier samples `γ ← F` and checks the single word `f₁ + γ·f₂`
against the claimed value `μ₁ + γ·μ₂`.  We show: if the *pair list*

    `Λ = { (m₁, m₂) | Δ((f₁, f₂), (enc m₁, enc m₂)) ≤ δ }`

(the list of the interleaved code `C^{≡2}` around `(f₁, f₂)`, in message
space) is nonempty of size `< |F|`, then there is an instance `(v, μ₁, μ₂)`
that is **invalid** — no δ-close codeword pair matches the claimed values,
in fact `⟨m₂, v⟩ ≠ μ₂` for every close pair — while a set `Γ` of
challenges of size

    `|Γ| ≥ |F|·|Λ| / (|F| + 2·|Λ|)`

is **winning**: for each `γ ∈ Γ` the combined word `f₁ + γ·f₂` is δ-close
to a codeword whose message satisfies the combined claim `μ₁ + γ·μ₂`.

Proof architecture (as in the paper):
* `card_dotProduct_eq_zero_mul` — the kernel of a nonzero functional
  `v ↦ ⟨v, d⟩` on `F^κ` has exactly `|F|^{κ-1}` points (fiber bijection).
* `exists_large_image` — **Claim B.1**: if a family of maps `φ_v` has
  pairwise collision probability `≤ 1/q` over `v`, some `φ_v` has image of
  size `≥ q·|X|/(q + |X| − 1)` on `X`.  Proved by averaging the collision
  count and discrete Cauchy–Schwarz (`sq_sum_le_card_mul_sum_sq`), the
  same engine as `Proxigap.Johnson`.
* Two applications: first to `p ↦ (⟨p₁,v⟩, ⟨p₂,v⟩)` over random `v`
  (collisions are double kernel conditions), then — after choosing `μ₂`
  outside the second coordinates — to `a ↦ (μ₁ − a₁)/(a₂ − μ₂)` over
  random `μ₁` (collisions are single linear equations).  The images of
  the second map are exactly winning challenges.

Everything is division-free; the final bound is stated multiplied out as
`|F|·|Λ| ≤ (|F| + 2|Λ|)·|Γ|`.
-/
import Proxigap.Basic

namespace Proxigap

open Finset Matrix

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### Counting fibers of linear functionals on `F^κ` -/

section Kernel

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-- The solution set of `⟨v, d⟩ = c` for a nonzero `d` has the same size for
every `c`; multiplied by `|F|`, it fills the whole space `F^κ`. -/
theorem card_dotProduct_eq_mul (d : κ → F) (hd : d ≠ 0) (c : F) :
    ((univ : Finset (κ → F)).filter fun v => dotProduct v d = c).card
        * Fintype.card F
      = Fintype.card (κ → F) := by
  classical
  obtain ⟨j₀, hj₀⟩ : ∃ j, d j ≠ 0 := by
    by_contra h
    push_neg at h
    exact hd (funext fun j => h j)
  -- every fiber is a translate of the kernel
  have hfib : ∀ c' : F,
      ((univ : Finset (κ → F)).filter fun v => dotProduct v d = c').card
        = ((univ : Finset (κ → F)).filter fun v => dotProduct v d = 0).card := by
    intro c'
    set w : κ → F := Pi.single j₀ (c' / d j₀) with hw
    have hdw : dotProduct w d = c' := by
      rw [hw, single_dotProduct, div_mul_cancel₀ _ hj₀]
    have himg : ((univ : Finset (κ → F)).filter fun v => dotProduct v d = c')
        = (((univ : Finset (κ → F)).filter fun v => dotProduct v d = 0).image
            (· + w)) := by
      ext v
      simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
      constructor
      · intro hv
        refine ⟨v - w, ?_, sub_add_cancel v w⟩
        rw [sub_dotProduct, hv, hdw, sub_self]
      · rintro ⟨u, hu, rfl⟩
        rw [add_dotProduct, hu, hdw, zero_add]
    rw [himg, Finset.card_image_of_injective _ (add_left_injective w)]
  -- summing the fibers over all `c'` fills the space
  have htot : Fintype.card (κ → F)
      = ∑ c' : F,
          ((univ : Finset (κ → F)).filter fun v => dotProduct v d = c').card := by
    rw [← Finset.card_univ]
    exact Finset.card_eq_sum_card_fiberwise fun v _ => Finset.mem_univ _
  rw [htot, Finset.sum_congr rfl fun c' _ => hfib c', Finset.sum_const,
    Finset.card_univ, smul_eq_mul, hfib c, mul_comm]

/-- A double linear condition with not-both-zero coefficient vectors cuts
the space down by at least a factor `|F|`. -/
theorem card_double_kernel_mul_le (d₁ d₂ : κ → F) (hd : ¬(d₁ = 0 ∧ d₂ = 0)) :
    ((univ : Finset (κ → F)).filter
        fun v => dotProduct v d₁ = 0 ∧ dotProduct v d₂ = 0).card
        * Fintype.card F
      ≤ Fintype.card (κ → F) := by
  classical
  rcases not_and_or.mp hd with h | h
  · calc ((univ : Finset (κ → F)).filter
            fun v => dotProduct v d₁ = 0 ∧ dotProduct v d₂ = 0).card
            * Fintype.card F
        ≤ ((univ : Finset (κ → F)).filter fun v => dotProduct v d₁ = 0).card
            * Fintype.card F := by
          gcongr
          · exact Finset.card_le_card
              (Finset.filter_subset_filter _ fun v hv => hv.1)
      _ = Fintype.card (κ → F) := card_dotProduct_eq_mul d₁ h 0
  · calc ((univ : Finset (κ → F)).filter
            fun v => dotProduct v d₁ = 0 ∧ dotProduct v d₂ = 0).card
            * Fintype.card F
        ≤ ((univ : Finset (κ → F)).filter fun v => dotProduct v d₂ = 0).card
            * Fintype.card F := by
          gcongr
          · exact Finset.card_le_card
              (Finset.filter_subset_filter _ fun v hv => hv.2)
      _ = Fintype.card (κ → F) := card_dotProduct_eq_mul d₂ h 0

end Kernel

/-! ### Claim B.1: a low-collision family has a member with a large image -/

/-- **Claim B.1 of [ABF26]** (division-free form).  Let `φ_v : A → B` be a
family of maps indexed by `v : V`, and `X : Finset A`.  If every two
distinct elements of `X` collide under `φ_v` for at most a `1/q` fraction
of the `v`'s, then some `φ_v` satisfies
`|φ_v(X)| ≥ q·|X|/(q + |X| − 1)`.  Averaging + discrete Cauchy–Schwarz. -/
theorem exists_large_image
    {V A B : Type*} [Fintype V] [Nonempty V] [DecidableEq A] [DecidableEq B]
    (X : Finset A) (hX : X.Nonempty) (φ : V → A → B) (q : ℚ) (hq : 0 ≤ q)
    (hcol : ∀ x ∈ X, ∀ y ∈ X, x ≠ y →
      q * (((univ : Finset V).filter fun v => φ v x = φ v y).card : ℚ)
        ≤ (Fintype.card V : ℚ)) :
    ∃ v : V, q * (X.card : ℚ)
      ≤ (q + (X.card : ℚ) - 1) * ((X.image (φ v)).card : ℚ) := by
  classical
  set lam : ℚ := (X.card : ℚ) with hlam
  have hlam1 : (1 : ℚ) ≤ lam := by
    rw [hlam]; exact_mod_cast Finset.card_pos.mpr hX
  -- Step 1 (averaging): some `v` has few collisions on `X`.
  have havg : ∃ v : V,
      q * ((X.offDiag.filter fun p => φ v p.1 = φ v p.2).card : ℚ)
        ≤ lam * (lam - 1) := by
    have hswapN : ∑ v : V, (X.offDiag.filter fun p => φ v p.1 = φ v p.2).card
        = ∑ p ∈ X.offDiag,
            ((univ : Finset V).filter fun v => φ v p.1 = φ v p.2).card := by
      simp only [Finset.card_filter]
      exact Finset.sum_comm
    have hoff : (X.offDiag.card : ℚ) ≤ lam * (lam - 1) := by
      have hle : X.card ≤ X.card * X.card :=
        Nat.le_mul_of_pos_left _ (Finset.card_pos.mpr hX)
      rw [Finset.offDiag_card, Nat.cast_sub hle]
      push_cast
      rw [hlam]
      ring_nf
      exact le_refl _
    have hsum : ∑ v : V,
        (q * ((X.offDiag.filter fun p => φ v p.1 = φ v p.2).card : ℚ))
        ≤ ∑ _v : V, lam * (lam - 1) := by
      have h1 : ∑ v : V,
          (q * ((X.offDiag.filter fun p => φ v p.1 = φ v p.2).card : ℚ))
          = ∑ p ∈ X.offDiag,
              q * (((univ : Finset V).filter fun v => φ v p.1 = φ v p.2).card : ℚ) := by
        rw [← Finset.mul_sum, ← Finset.mul_sum]
        congr 1
        exact_mod_cast congrArg (fun n : ℕ => (n : ℚ)) hswapN
      have h2 : ∑ p ∈ X.offDiag,
          q * (((univ : Finset V).filter fun v => φ v p.1 = φ v p.2).card : ℚ)
          ≤ ∑ _p ∈ X.offDiag, (Fintype.card V : ℚ) :=
        Finset.sum_le_sum fun p hp => by
          obtain ⟨hp1, hp2, hpne⟩ := Finset.mem_offDiag.mp hp
          exact hcol _ hp1 _ hp2 hpne
      have h3 : ∑ _p ∈ X.offDiag, (Fintype.card V : ℚ)
          ≤ ∑ _v : V, lam * (lam - 1) := by
        rw [Finset.sum_const, Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul,
          Finset.card_univ]
        rw [mul_comm ((Fintype.card V : ℚ))]
        gcongr
        · positivity
      exact (h1.le.trans h2).trans h3
    obtain ⟨v, -, hv⟩ := Finset.exists_le_of_sum_le Finset.univ_nonempty hsum
    exact ⟨v, hv⟩
  obtain ⟨v, hvcoll⟩ := havg
  refine ⟨v, ?_⟩
  -- Step 2 (Cauchy–Schwarz on the fibers of `φ v` over `X`)
  set img : Finset B := X.image (φ v) with himg
  set fib : B → ℕ := fun b => (X.filter fun x => φ v x = b).card with hfib
  have hsum1 : X.card = ∑ b ∈ img, fib b :=
    Finset.card_eq_sum_card_fiberwise fun x hx => Finset.mem_image_of_mem _ hx
  have hsum2 : ∑ b ∈ img, fib b * fib b
      = (X.offDiag.filter fun p => φ v p.1 = φ v p.2).card + X.card := by
    set E : Finset (A × A) := (X ×ˢ X).filter fun p => φ v p.1 = φ v p.2 with hE
    have hEfib : E.card = ∑ b ∈ img, (E.filter fun p => φ v p.1 = b).card :=
      Finset.card_eq_sum_card_fiberwise fun p hp => by
        obtain ⟨hpX, -⟩ := Finset.mem_filter.mp hp
        exact Finset.mem_image_of_mem _ (Finset.mem_product.mp hpX).1
    have hfibsq : ∀ b, (E.filter fun p => φ v p.1 = b)
        = (X.filter fun x => φ v x = b) ×ˢ (X.filter fun x => φ v x = b) := by
      intro b
      ext p
      simp only [hE, Finset.mem_filter, Finset.mem_product]
      constructor
      · rintro ⟨⟨⟨h1, h2⟩, heq⟩, hb⟩
        exact ⟨⟨h1, hb⟩, h2, heq ▸ hb⟩
      · rintro ⟨⟨h1, hb1⟩, h2, hb2⟩
        exact ⟨⟨⟨h1, h2⟩, hb1.trans hb2.symm⟩, hb1⟩
    have hEsq : E.card = ∑ b ∈ img, fib b * fib b := by
      rw [hEfib]
      exact Finset.sum_congr rfl fun b _ => by
        rw [hfibsq b, Finset.card_product, hfib]
    have hdiagE : E.filter (fun p => p.1 = p.2) = X.diag := by
      ext p
      simp only [hE, Finset.mem_filter, Finset.mem_product, Finset.mem_diag]
      constructor
      · rintro ⟨⟨⟨h1, -⟩, -⟩, heq⟩
        exact ⟨h1, heq⟩
      · rintro ⟨h1, heq⟩
        exact ⟨⟨⟨h1, heq ▸ h1⟩, by rw [← heq]⟩, heq⟩
    have hoffE : E.filter (fun p => ¬ p.1 = p.2)
        = X.offDiag.filter fun p => φ v p.1 = φ v p.2 := by
      ext p
      simp only [hE, Finset.mem_filter, Finset.mem_product, Finset.mem_offDiag,
        ne_eq]
      tauto
    have hsplit := Finset.filter_card_add_filter_neg_card_eq_card
      (s := E) (p := fun p => p.1 = p.2)
    rw [hdiagE, hoffE, Finset.diag_card] at hsplit
    rw [← hEsq]
    omega
  -- discrete Cauchy–Schwarz over the fibers
  have hCS := sq_sum_le_card_mul_sum_sq (s := img) (f := fun b => (fib b : ℚ))
  rw [show ∑ b ∈ img, (fib b : ℚ) = lam by
        rw [hlam]; exact_mod_cast congrArg (fun n : ℕ => (n : ℚ)) hsum1] at hCS
  have hsumsq : ∑ b ∈ img, ((fib b : ℚ)) ^ 2
      = (((X.offDiag.filter fun p => φ v p.1 = φ v p.2).card : ℚ)) + lam := by
    rw [hlam]
    push_cast [← hsum2]
    exact Finset.sum_congr rfl fun b _ => by push_cast; ring
  rw [hsumsq] at hCS
  -- combine: q·λ² ≤ |img|·(q·coll + q·λ) ≤ |img|·λ·(q + λ − 1)
  set collQ : ℚ := ((X.offDiag.filter fun p => φ v p.1 = φ v p.2).card : ℚ)
    with hcollQ
  have hcoll0 : 0 ≤ collQ := by rw [hcollQ]; positivity
  have himg0 : (0 : ℚ) ≤ ((img.card : ℕ) : ℚ) := by positivity
  have hkey : lam * (q * lam) ≤ lam * ((q + lam - 1) * (img.card : ℚ)) := by
    have h1 : q * lam ^ 2 ≤ q * ((img.card : ℚ) * (collQ + lam)) :=
      mul_le_mul_of_nonneg_left hCS hq
    have h2 : (img.card : ℚ) * (q * collQ)
        ≤ (img.card : ℚ) * (lam * (lam - 1)) :=
      mul_le_mul_of_nonneg_left hvcoll himg0
    nlinarith [h1, h2]
  have hlam0 : (0 : ℚ) < lam := by linarith
  exact le_of_mul_le_mul_left hkey hlam0

/-! ### Distances of affine combinations -/

section Combo

variable {F : Type*} [CommRing F] [DecidableEq F]

/-- If the pair `(f₁, f₂)` agrees with `(c₁, c₂)` at a coordinate, so does
any affine combination; hence the combined distance is dominated by the
pair (interleaved) distance. -/
theorem relDist_lincomb_le_pair (γ : F) (f₁ f₂ c₁ c₂ : ι → F) :
    relDist (fun i => f₁ i + γ * f₂ i) (fun i => c₁ i + γ * c₂ i)
      ≤ relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i)) := by
  rw [relDist_eq_div, relDist_eq_div]
  have hcard : (univ.filter fun i => f₁ i + γ * f₂ i ≠ c₁ i + γ * c₂ i).card ≤
      (univ.filter fun i => (f₁ i, f₂ i) ≠ (c₁ i, c₂ i)).card := by
    refine Finset.card_le_card fun i hi => ?_
    simp only [Finset.mem_filter, mem_univ, true_and, ne_eq] at hi ⊢
    intro hpair
    have h1 : f₁ i = c₁ i := congrArg Prod.fst hpair
    have h2 : f₂ i = c₂ i := congrArg Prod.snd hpair
    exact hi (by rw [h1, h2])
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (by positivity)

end Combo

/-! ### Lemma 6.12: the winning-set lower bound -/

section Main

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-- **Lemma 6.12 of [ABF26]**, combinatorial core.  Let `enc` be a linear
encoder and `Λ` the *full* pair list of `(f₁, f₂)` at distance `δ` in
message space, with `0 < |Λ| < |F|`.  Then there is an instance
`(v, μ₁, μ₂)` such that

* **invalidity**: every message pair `(m₁, m₂)` whose encoding pair is
  `δ`-close to `(f₁, f₂)` has `⟨v, m₂⟩ ≠ μ₂` — so no close codeword pair
  matches the claim `(μ₁, μ₂)`, i.e. the instance is invalid at distance
  `δ`; yet
* **a large winning set**: there is `Γ ⊆ F` with
  `|F|·|Λ| ≤ (|F| + 2|Λ|)·|Γ|` (i.e. `|Γ|/|F| ≥ |Λ|/(|F| + 2|Λ|)`) such
  that for every `γ ∈ Γ` the combined word `f₁ + γ·f₂` is `δ`-close to a
  codeword whose message satisfies the combined claim `μ₁ + γ·μ₂`.

Instantiating `enc` with a Reed–Solomon encoder makes `Γ` a set of
challenges on which the batching verifier of Construction 6.9 accepts an
invalid instance. -/
theorem winning_set_lower_bound
    (enc : ((κ → F)) →ₗ[F] (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F)
    (Λ : Finset ((κ → F) × (κ → F)))
    (hΛ : ∀ p : (κ → F) × (κ → F),
      p ∈ Λ ↔ relDist (fun i => (f₁ i, f₂ i))
          (fun i => (enc p.1 i, enc p.2 i)) ≤ δ)
    (hne : Λ.Nonempty) (hsize : Λ.card < Fintype.card F) :
    ∃ (v : κ → F) (μ₁ μ₂ : F) (Γ : Finset F),
      (∀ m₁ m₂ : κ → F,
          relDist (fun i => (f₁ i, f₂ i))
              (fun i => (enc m₁ i, enc m₂ i)) ≤ δ →
          dotProduct v m₂ ≠ μ₂) ∧
      (∀ γ ∈ Γ, ∃ m : κ → F,
          relDist (fun i => f₁ i + γ * f₂ i) (enc m) ≤ δ ∧
          dotProduct v m = μ₁ + γ * μ₂) ∧
      (Fintype.card F : ℚ) * (Λ.card : ℚ)
        ≤ ((Fintype.card F : ℚ) + 2 * (Λ.card : ℚ)) * (Γ.card : ℚ) := by
  classical
  set q : ℚ := (Fintype.card F : ℚ) with hqdef
  have hq0 : (0 : ℚ) ≤ q := by rw [hqdef]; positivity
  -- ### Application 1 of Claim B.1: choose the functional `v`
  have hcol1 : ∀ p ∈ Λ, ∀ p' ∈ Λ, p ≠ p' →
      q * (((univ : Finset (κ → F)).filter fun v =>
          (fun (v : κ → F) (p : (κ → F) × (κ → F)) =>
            (dotProduct v p.1, dotProduct v p.2)) v p
        = (fun (v : κ → F) (p : (κ → F) × (κ → F)) =>
            (dotProduct v p.1, dotProduct v p.2)) v p').card : ℚ)
        ≤ (Fintype.card (κ → F) : ℚ) := by
    intro p hp p' hp' hne'
    have hfeq : ((univ : Finset (κ → F)).filter fun v =>
          (dotProduct v p.1, dotProduct v p.2)
            = (dotProduct v p'.1, dotProduct v p'.2))
        = ((univ : Finset (κ → F)).filter fun v =>
            dotProduct v (p.1 - p'.1) = 0 ∧ dotProduct v (p.2 - p'.2) = 0) := by
      apply Finset.filter_congr
      intro v _
      simp only [Prod.mk.injEq, dotProduct_sub, sub_eq_zero]
    have hd : ¬(p.1 - p'.1 = 0 ∧ p.2 - p'.2 = 0) := by
      rintro ⟨h1, h2⟩
      exact hne' (Prod.ext (sub_eq_zero.mp h1) (sub_eq_zero.mp h2))
    have hcount := card_double_kernel_mul_le (p.1 - p'.1) (p.2 - p'.2) hd
    simp only [hfeq]
    rw [hqdef, mul_comm]
    exact_mod_cast hcount
  obtain ⟨v, hv⟩ := exists_large_image Λ hne
    (fun (v : κ → F) (p : (κ → F) × (κ → F)) =>
      (dotProduct v p.1, dotProduct v p.2)) q hq0 hcol1
  set Sv : Finset (F × F) :=
    Λ.image fun p => (dotProduct v p.1, dotProduct v p.2) with hSv
  have hSvne : Sv.Nonempty := hne.image _
  have hSvle : Sv.card ≤ Λ.card := Finset.card_image_le
  -- ### Choose `μ₂` outside the second coordinates of `Sv`
  have hμ₂ex : ∃ μ₂ : F, μ₂ ∉ Sv.image Prod.snd := by
    by_contra h
    push_neg at h
    have hsub : (univ : Finset F) ⊆ Sv.image Prod.snd := fun x _ => h x
    have h1 := Finset.card_le_card hsub
    rw [Finset.card_univ] at h1
    have h2 : (Sv.image Prod.snd).card ≤ Sv.card := Finset.card_image_le
    omega
  obtain ⟨μ₂, hμ₂⟩ := hμ₂ex
  have hsnd : ∀ a ∈ Sv, a.2 ≠ μ₂ := by
    intro a ha hcontra
    exact hμ₂ (hcontra ▸ Finset.mem_image_of_mem Prod.snd ha)
  -- ### Application 2 of Claim B.1: choose `μ₁`
  have hcol2 : ∀ a ∈ Sv, ∀ b ∈ Sv, a ≠ b →
      q * (((univ : Finset F).filter fun μ =>
          (fun (μ : F) (a : F × F) => (μ - a.1) * (a.2 - μ₂)⁻¹) μ a
        = (fun (μ : F) (a : F × F) => (μ - a.1) * (a.2 - μ₂)⁻¹) μ b).card : ℚ)
        ≤ (Fintype.card F : ℚ) := by
    intro a ha b hb hab
    have ha2 : a.2 - μ₂ ≠ 0 := sub_ne_zero.mpr (hsnd a ha)
    have hb2 : b.2 - μ₂ ≠ 0 := sub_ne_zero.mpr (hsnd b hb)
    have hcard1 : ((univ : Finset F).filter fun μ =>
        (μ - a.1) * (a.2 - μ₂)⁻¹ = (μ - b.1) * (b.2 - μ₂)⁻¹).card ≤ 1 := by
      rw [Finset.card_le_one]
      intro μ hμ μ' hμ'
      have hμ2 := (Finset.mem_filter.mp hμ).2
      have hμ'2 := (Finset.mem_filter.mp hμ').2
      rw [← div_eq_mul_inv, ← div_eq_mul_inv, div_eq_div_iff ha2 hb2] at hμ2 hμ'2
      by_cases hab2 : a.2 = b.2
      · -- same second coordinate forces `a.1 = b.1`, contradicting `a ≠ b`
        exfalso
        apply hab
        refine Prod.ext ?_ hab2
        have := hμ2
        rw [hab2] at this
        have hcancel := mul_right_cancel₀ hb2 this
        linarith [sub_left_injective.eq_iff.mp rfl]
      · have hzero : (μ - μ') * (b.2 - a.2) = 0 := by
          linear_combination hμ2 - hμ'2
        rcases mul_eq_zero.mp hzero with h | h
        · exact sub_eq_zero.mp h
        · exact absurd (sub_eq_zero.mp h) (Ne.symm hab2)
    calc q * (((univ : Finset F).filter fun μ =>
            (μ - a.1) * (a.2 - μ₂)⁻¹ = (μ - b.1) * (b.2 - μ₂)⁻¹).card : ℚ)
        ≤ q * 1 := by
          apply mul_le_mul_of_nonneg_left _ hq0
          exact_mod_cast hcard1
      _ = (Fintype.card F : ℚ) := by rw [mul_one, hqdef]
  obtain ⟨μ₁, hμ₁⟩ := exists_large_image Sv hSvne
    (fun (μ : F) (a : F × F) => (μ - a.1) * (a.2 - μ₂)⁻¹) q hq0 hcol2
  set Γ : Finset F := Sv.image fun a => (μ₁ - a.1) * (a.2 - μ₂)⁻¹ with hΓ
  refine ⟨v, μ₁, μ₂, Γ, ?_, ?_, ?_⟩
  -- ### Invalidity
  · intro m₁ m₂ hclose hcontra
    have hmem : ((m₁, m₂) : (κ → F) × (κ → F)) ∈ Λ := (hΛ (m₁, m₂)).mpr hclose
    have : (dotProduct v m₁, dotProduct v m₂) ∈ Sv :=
      Finset.mem_image_of_mem _ hmem
    exact hsnd _ this hcontra
  -- ### Winning set
  · intro γ hγ
    obtain ⟨a, haSv, hγa⟩ := Finset.mem_image.mp hγ
    obtain ⟨p, hpΛ, hap⟩ := Finset.mem_image.mp haSv
    have ha1 : a.1 = dotProduct v p.1 := by rw [← hap]
    have ha2 : a.2 = dotProduct v p.2 := by rw [← hap]
    have ha2μ : a.2 - μ₂ ≠ 0 := sub_ne_zero.mpr (hsnd a haSv)
    refine ⟨p.1 + γ • p.2, ?_, ?_⟩
    · -- distance: the combined word inherits the pair agreement
      have hdist := (hΛ p).mp hpΛ
      have hencm : enc (p.1 + γ • p.2)
          = fun i => enc p.1 i + γ * enc p.2 i := by
        rw [map_add, map_smul]
        funext i
        simp [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      rw [hencm]
      exact le_trans (relDist_lincomb_le_pair γ f₁ f₂ (enc p.1) (enc p.2)) hdist
    · -- the claimed value: `γ` was built exactly to satisfy it
      have hdotm : dotProduct v (p.1 + γ • p.2)
          = dotProduct v p.1 + γ * dotProduct v p.2 := by
        rw [dotProduct_add, dotProduct_smul, smul_eq_mul]
      have hγmul : γ * (a.2 - μ₂) = μ₁ - a.1 := by
        rw [← hγa]
        exact inv_mul_cancel_right₀ ha2μ _
      rw [hdotm, ← ha1, ← ha2]
      linear_combination hγmul
  -- ### The size bound
  · set lam : ℚ := (Λ.card : ℚ) with hlamdef
    set z : ℚ := (Sv.card : ℚ) with hzdef
    set g : ℚ := (Γ.card : ℚ) with hgdef
    have hlam1 : (1 : ℚ) ≤ lam := by
      rw [hlamdef]; exact_mod_cast Finset.card_pos.mpr hne
    have hlamq : lam ≤ q - 1 := by
      rw [hlamdef, hqdef]
      have : Λ.card + 1 ≤ Fintype.card F := hsize
      push_cast
      linarith [(by exact_mod_cast this : (Λ.card : ℚ) + 1 ≤ (Fintype.card F : ℚ))]
    have hz1 : (1 : ℚ) ≤ z := by
      rw [hzdef]; exact_mod_cast Finset.card_pos.mpr hSvne
    have hzlam : z ≤ lam := by
      rw [hzdef, hlamdef]; exact_mod_cast hSvle
    have hg0 : (0 : ℚ) ≤ g := by rw [hgdef]; positivity
    have hq2 : (2 : ℚ) ≤ q := by linarith
    -- `hv : q·λ ≤ (q + λ − 1)·z`,  `hμ₁ : q·z ≤ (q + z − 1)·g`
    have hvQ : q * lam ≤ (q + lam - 1) * z := hv
    have hμQ : q * z ≤ (q + z - 1) * g := hμ₁
    -- Step 1: `λ(q−1) ≤ z(q+λ)`
    have hstep1 : lam * (q - 1) ≤ z * (q + lam) := by
      have hpos : (0 : ℚ) < q + lam - 1 := by linarith
      have h1 : (q + lam) * (q * lam) ≤ (q + lam) * ((q + lam - 1) * z) :=
        mul_le_mul_of_nonneg_left hvQ (by linarith)
      have h2 : (lam * (q - 1)) * (q + lam - 1) ≤ (q + lam) * (q * lam) := by
        nlinarith [mul_nonneg (by linarith : (0:ℚ) ≤ lam)
          (by linarith : (0:ℚ) ≤ 2 * q + lam - 1)]
      have h3 : (lam * (q - 1)) * (q + lam - 1)
          ≤ (z * (q + lam)) * (q + lam - 1) := by nlinarith [h1, h2]
      exact le_of_mul_le_mul_right h3 hpos
    -- Step 2: conclude `qλ ≤ (q + 2λ)·g`
    have hpos2 : (0 : ℚ) < q + z - 1 := by linarith
    have hA : lam * (q + z - 1) ≤ z * (q + 2 * lam) := by nlinarith [hstep1]
    have hB : (q * lam) * (q + z - 1) ≤ ((q + 2 * lam) * g) * (q + z - 1) := by
      calc (q * lam) * (q + z - 1) = q * (lam * (q + z - 1)) := by ring
        _ ≤ q * (z * (q + 2 * lam)) := mul_le_mul_of_nonneg_left hA hq0
        _ = (q + 2 * lam) * (q * z) := by ring
        _ ≤ (q + 2 * lam) * ((q + z - 1) * g) :=
            mul_le_mul_of_nonneg_left hμQ (by linarith)
        _ = ((q + 2 * lam) * g) * (q + z - 1) := by ring
    exact le_of_mul_le_mul_right hB hpos2

end Main

end Proxigap
