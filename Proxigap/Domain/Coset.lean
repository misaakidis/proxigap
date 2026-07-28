/-
# Proxigap.Domain.Coset — the `∀ f` in the grand list challenge is a `∀ f mod C`

`ListBoundHoldsFor` quantifies over **every** received word.  For the prize
parameters (`n = 128`, `m` arbitrary, `|F| ≈ 2^128`) that is `|F|^{nm}` words, a
quantifier no search can touch and no induction has a handle on.  This module
removes almost all of it, by the one structural fact the challenge never uses:
`Λ(C, δ, f)` **depends only on the coset `f + C`**.

## Coset invariance

The list of `f` is the set of codewords near `f`; translating both `f` and the
codeword by a fixed `c₀ ∈ C` is a bijection of `C` that preserves Hamming
distance.  So (`listSize_add_right`)

```text
        |Λ(C, δ, f + c₀)|  =  |Λ(C, δ, f)|        for every c₀ ∈ C .
```

The same argument, with the other two symmetries of a linear code, gives
`listSize_smul` (scaling by `a ≠ 0`) and `listSize_comp_perm` (any permutation of
the evaluation domain that stabilises `C`).  The last one is not vacuous here:
`Smooth.listSize_comp_rotate` proves that on a smooth domain every rotation
`x ↦ g·x` **is** an automorphism of `RS[F, μ_n, k]` — `p(gX)` has the degree of
`p` — so the list is constant along the orbit `f, f∘g, f∘g², …` as well.

## Prior art — this is textbook

`|Λ(C,δ,f)|` is a partial sum of the **coset weight distribution** `A_i(f + C)`,
an object with chapter-level treatment: Huffman & Pless, *Fundamentals of
Error-Correcting Codes* (CUP 2003) §7.5 and Ch. 11; MacWilliams & Sloane (1977)
Ch. 1 §4 ("the possible error vectors are exactly the vectors in the coset
containing `y`") and Ch. 6 §6; originally Delsarte, *Information and Control* 23
(1973).  `listSize_smul` is **Huffman–Pless Lemma 7.5.1(i) verbatim**.
`listSize_comp_perm` is the action of `Aut(C)` on cosets (H&P §§1.6–1.7), and for
RS on a smooth domain the rotation subgroup used here is only a small part of the
known automorphism group — Dür, *J. Combin. Theory Ser. A* 44 (1987) 69–82 — so
the factor `n` is a **floor, not a ceiling**: a larger symmetry group would give
a proportionally larger reduction, which is a live lead rather than a closed
door.  `exists_vanishing_repr` is the standard-form fact (H&P §1.2), and "any `I`
with `|I| ≤ k` is an information set for RS" is **Huffman–Pless Theorem 2.4.3**
(MDS ⟺ every `k` coordinates form an information set).  Normalizing a received
word by the low-degree part of its Lagrange interpolant is the standing
convention of the deep-hole literature (Cheng–Murray, arXiv:cs/0509065; Li–Wan).

What this module adds is the composition — a machine-checked `iff` against
[ABF26]'s own `ListBoundHoldsFor` — not the mathematics.  [ABF26] never invokes
cosets or information sets, so the reduction is new *to the challenge*, not to
coding theory.

## The information set

For `RS[F, L, k]` the coset structure is completely explicit: pick any `I ⊆ L`
with `|I| ≤ k`.  Lagrange interpolation through `f|_I` has degree `< |I| ≤ k`, so
it *is* a codeword, and subtracting it kills `f` on `I`.  Hence every word is
congruent mod `C` to one **vanishing on `I`** (`exists_vanishing_repr`), and the
challenge need only be checked there:

```text
        ListBoundHoldsFor F L k m δ ε
          ↔  ∀ f vanishing on I,  |Λ(C^{≡m}, δ, f)| ≤ ε·|F| .
```

## What that buys

`card_vanishing`: the words vanishing on an information set number
`|F|^{(n−k)·m}`, against `|F|^{n·m}` in the original quantifier — a factor
`|F|^{k·m}` deleted.  Composed with `Interleave.listBoundHoldsFor_iff_base`,
which deletes the `m`, the grand list challenge becomes

```text
        ∀ f₀ : L → F  vanishing on a fixed k-subset,  |Λ(RS, δ, f₀)| ≤ ε*·|F| ,
```

`|F|^{n−k}` words instead of `|F|^{nm}`.  At the prize parameters
`n = 128, ρ = 1/2` that is `|F|^{64}` — still astronomically many, but the
statement is now about the **syndrome** of `f`, i.e. about a single coset
representative, which is the form every classical list-decoding argument
(Johnson, Guruswami–Sudan, KKH's own families) actually takes.

This is why `G-DICT`'s refutation of the "worst `f` is a locator word" guess does
not hurt: we do not need a *single* worst word, only a small **transversal**, and
linear-algebra gives one for free.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Interleave
import Mathlib.LinearAlgebra.Lagrange

namespace Proxigap.Domain

open Finset

/-! ## 1. The list depends only on the coset -/

section Invariance

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
/-- **Hamming distance is translation-invariant.** -/
theorem relDist_add_right {G : Type*} [AddGroup G] [DecidableEq G] (f g t : ι → G) :
    Proxigap.relDist (f + t) (g + t) = Proxigap.relDist f g := by
  have hfe : ((univ : Finset ι).filter fun i : ι => (f + t) i ≠ (g + t) i)
      = (univ : Finset ι).filter fun i : ι => f i ≠ g i :=
    Finset.filter_congr fun i _ => by
      simp only [Pi.add_apply, ne_eq, add_left_inj]
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, hfe]

omit [DecidableEq ι] in
/-- **`Λ(C, δ, ·)` is constant on cosets of `C`.**

The map `u ↦ u + c₀` is a distance-preserving bijection of the code, so it
carries the list of `f` onto the list of `f + c₀`.  The two hypotheses say
exactly that `C` is stable under translation by `±c₀`; for a subspace and
`c₀ ∈ C` they are automatic (`listSize_add_mem`). -/
theorem listSize_add_right {G : Type*} [AddCommGroup G] [DecidableEq G]
    (C : Set (ι → G)) {c₀ : ι → G}
    (h₁ : ∀ c ∈ C, c + c₀ ∈ C) (h₂ : ∀ c ∈ C, c - c₀ ∈ C) (δ : ℚ) (f : ι → G) :
    Proxigap.listSize C δ (f + c₀) = Proxigap.listSize C δ f := by
  classical
  have himg : {c ∈ C | Proxigap.relDist (f + c₀) c ≤ δ}
      = (fun u => u + c₀) '' {c ∈ C | Proxigap.relDist f c ≤ δ} := by
    ext u
    constructor
    · rintro ⟨huC, hud⟩
      refine ⟨u - c₀, ⟨h₂ u huC, ?_⟩, by show u - c₀ + c₀ = u; abel⟩
      rw [← relDist_add_right f (u - c₀) c₀]
      simpa using hud
    · rintro ⟨v, ⟨hvC, hvd⟩, rfl⟩
      exact ⟨h₁ v hvC, by rwa [relDist_add_right]⟩
  rw [Proxigap.listSize, Proxigap.listSize, himg,
    Set.ncard_image_of_injective _ (add_left_injective c₀)]

omit [DecidableEq ι] in
/-- Coset invariance for a subspace, in the form it is used. -/
theorem listSize_add_mem {F : Type*} [Field F] [DecidableEq F]
    (C : Submodule F (ι → F)) {c₀ : ι → F} (hc₀ : c₀ ∈ C) (δ : ℚ) (f : ι → F) :
    Proxigap.listSize (C : Set (ι → F)) δ (f + c₀)
      = Proxigap.listSize (C : Set (ι → F)) δ f :=
  listSize_add_right _ (fun _ hc => C.add_mem hc hc₀) (fun _ hc => C.sub_mem hc hc₀) δ f

omit [DecidableEq ι] in
/-- **Hamming distance is invariant under a nonzero scaling.** -/
theorem relDist_smul {F : Type*} [Field F] [DecidableEq F] {a : F} (ha : a ≠ 0)
    (f g : ι → F) :
    Proxigap.relDist (a • f) (a • g) = Proxigap.relDist f g := by
  have hfe : ((univ : Finset ι).filter fun i : ι => (a • f) i ≠ (a • g) i)
      = (univ : Finset ι).filter fun i : ι => f i ≠ g i :=
    Finset.filter_congr fun i _ => by
      simp only [Pi.smul_apply, smul_eq_mul, ne_eq, mul_right_inj' ha]
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, hfe]

omit [DecidableEq ι] in
/-- **The list is invariant under scaling the received word.**  A second symmetry
of a linear code: the ball around `a·f` is `a` times the ball around `f`. -/
theorem listSize_smul {F : Type*} [Field F] [DecidableEq F]
    (C : Submodule F (ι → F)) {a : F} (ha : a ≠ 0) (δ : ℚ) (f : ι → F) :
    Proxigap.listSize (C : Set (ι → F)) δ (a • f)
      = Proxigap.listSize (C : Set (ι → F)) δ f := by
  classical
  have himg : {c ∈ (C : Set (ι → F)) | Proxigap.relDist (a • f) c ≤ δ}
      = (fun u => a • u) '' {c ∈ (C : Set (ι → F)) | Proxigap.relDist f c ≤ δ} := by
    ext u
    constructor
    · rintro ⟨huC, hud⟩
      refine ⟨a⁻¹ • u, ⟨C.smul_mem _ huC, ?_⟩, ?_⟩
      · rw [← relDist_smul ha f (a⁻¹ • u), smul_smul, mul_inv_cancel₀ ha, one_smul]
        exact hud
      · show a • a⁻¹ • u = u
        rw [smul_smul, mul_inv_cancel₀ ha, one_smul]
    · rintro ⟨v, ⟨hvC, hvd⟩, rfl⟩
      exact ⟨C.smul_mem _ hvC, by rwa [relDist_smul ha]⟩
  rw [Proxigap.listSize, Proxigap.listSize, himg,
    Set.ncard_image_of_injective _ (smul_right_injective (ι → F) ha)]

omit [DecidableEq ι] in
/-- **Hamming distance does not see a relabelling of the domain**, even one that
changes the index type.  `Rescale` uses this across two different evaluation
domains; `relDist_comp_perm` below is the self-map case. -/
theorem relDist_comp_equiv {ι' : Type*} [Fintype ι'] {α : Type*} [DecidableEq α]
    (e : ι ≃ ι') (f g : ι' → α) :
    Proxigap.relDist (f ∘ e) (g ∘ e) = Proxigap.relDist f g := by
  classical
  have hcard : ((univ : Finset ι).filter fun i : ι => (f ∘ e) i ≠ (g ∘ e) i).card
      = ((univ : Finset ι').filter fun i' : ι' => f i' ≠ g i').card :=
    Finset.card_equiv e (by simp)
  have hn : Fintype.card ι = Fintype.card ι' := Fintype.card_congr e
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, hcard, hn]

omit [DecidableEq ι] in
/-- **Hamming distance is invariant under relabelling the domain** — the self-map
case of `relDist_comp_equiv`. -/
theorem relDist_comp_perm {α : Type*} [DecidableEq α] (σ : Equiv.Perm ι) (f g : ι → α) :
    Proxigap.relDist (f ∘ σ) (g ∘ σ) = Proxigap.relDist f g :=
  relDist_comp_equiv σ f g

omit [DecidableEq ι] in
/-- **The list is invariant under any automorphism of the code.**

The hypothesis is that `σ` stabilises `C`; `Smooth.listSize_comp_rotate` below
discharges it for the rotations of a smooth domain. -/
theorem listSize_comp_perm {α : Type*} [DecidableEq α] (C : Set (ι → α))
    (σ : Equiv.Perm ι) (hC : ∀ c : ι → α, c ∈ C ↔ c ∘ σ ∈ C) (δ : ℚ) (f : ι → α) :
    Proxigap.listSize C δ (f ∘ σ) = Proxigap.listSize C δ f := by
  classical
  have himg : {c ∈ C | Proxigap.relDist (f ∘ σ) c ≤ δ}
      = (fun u => u ∘ σ) '' {c ∈ C | Proxigap.relDist f c ≤ δ} := by
    ext u
    constructor
    · rintro ⟨huC, hud⟩
      refine ⟨u ∘ σ.symm, ⟨(hC _).mpr ?_, ?_⟩, ?_⟩
      · simpa [Function.comp_def] using huC
      · rwa [← relDist_comp_perm σ f (u ∘ σ.symm),
          show (u ∘ σ.symm) ∘ σ = u from by funext i; simp]
      · funext i; simp
    · rintro ⟨v, ⟨hvC, hvd⟩, rfl⟩
      exact ⟨(hC v).mp hvC, by rwa [relDist_comp_perm]⟩
  rw [Proxigap.listSize, Proxigap.listSize, himg,
    Set.ncard_image_of_injective _ (fun u v huv => funext fun i => by
      simpa using congrFun huv (σ.symm i))]

end Invariance

/-! ## 2. An information set is a transversal of the cosets -/

section InfoSet

variable {F : Type*} [Field F] [DecidableEq F] {L : Finset F} {k : ℕ}

/-- The Lagrange codeword agreeing with `f` on `I`.  For `|I| ≤ k` it is a
genuine element of `RS[F, L, k]`. -/
noncomputable def interpWord (I : Finset ↥L) (f : ↥L → F) : ↥L → F :=
  fun x => (Lagrange.interpolate I (fun i : ↥L => (i : F)) f).eval (x : F)

omit [Field F] [DecidableEq F] in
theorem coe_injOn (I : Finset ↥L) : Set.InjOn (fun i : ↥L => (i : F)) (I : Set ↥L) :=
  fun _ _ _ _ hab => Subtype.ext hab

/-- **The interpolant of `f` on a `≤ k`-subset is a codeword.** -/
theorem interpWord_mem (I : Finset ↥L) (hI : I.card ≤ k) (f : ↥L → F) :
    interpWord I f ∈ Proxigap.RSCode F L k :=
  ⟨Lagrange.interpolate I (fun i : ↥L => (i : F)) f,
    lt_of_lt_of_le (Lagrange.degree_interpolate_lt f (coe_injOn I))
      (by exact_mod_cast hI),
    fun _ => rfl⟩

/-- **And it agrees with `f` on `I`.** -/
theorem interpWord_eq (I : Finset ↥L) (f : ↥L → F) {i : ↥L} (hi : i ∈ I) :
    interpWord I f i = f i :=
  Lagrange.eval_interpolate_at_node f (coe_injOn I) hi

/-- **Every word is congruent, modulo the code, to one vanishing on `I`.**

This is the statement that an information set is a transversal of `F^n / C`:
subtracting the interpolant is the syndrome map. -/
theorem exists_vanishing_repr (I : Finset ↥L) (hI : I.card ≤ k) (f : ↥L → F) :
    ∃ c ∈ Proxigap.RSCode F L k, ∀ i ∈ I, (f - c) i = 0 :=
  ⟨interpWord I f, interpWord_mem I hI f, fun i hi => by
    simp [Pi.sub_apply, interpWord_eq I f hi]⟩

/-- The slotwise interpolant of an interleaved word. -/
noncomputable def interpWordM {m : ℕ} (I : Finset ↥L) (f : ↥L → Fin m → F) :
    ↥L → Fin m → F :=
  fun x j => interpWord I (fun i => f i j) x

theorem interpWordM_mem {m : ℕ} (I : Finset ↥L) (hI : I.card ≤ k) (f : ↥L → Fin m → F) :
    interpWordM I f ∈ Proxigap.interleave (Proxigap.RSCode F L k) m :=
  fun _ => interpWord_mem I hI _

theorem interpWordM_eq {m : ℕ} (I : Finset ↥L) (f : ↥L → Fin m → F) {i : ↥L}
    (hi : i ∈ I) : interpWordM I f i = f i :=
  funext fun _ => interpWord_eq I _ hi

omit [DecidableEq F] in
theorem interleave_add_mem {m : ℕ} {c c₀ : ↥L → Fin m → F}
    (hc : c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m)
    (hc₀ : c₀ ∈ Proxigap.interleave (Proxigap.RSCode F L k) m) :
    c + c₀ ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := fun j =>
  (rsSubmodule L k).add_mem (hc j) (hc₀ j)

omit [DecidableEq F] in
theorem interleave_sub_mem {m : ℕ} {c c₀ : ↥L → Fin m → F}
    (hc : c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m)
    (hc₀ : c₀ ∈ Proxigap.interleave (Proxigap.RSCode F L k) m) :
    c - c₀ ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := fun j =>
  (rsSubmodule L k).sub_mem (hc j) (hc₀ j)

end InfoSet

/-! ## 3. The challenge only needs the vanishing words -/

section Reduction

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The `∀ f` may be restricted to an information set's kernel.**

`|Λ(C^{≡m}, δ, ·)|` is constant on cosets of `C^{≡m}`, and the words vanishing on
a fixed `k`-subset `I` meet every coset (`exists_vanishing_repr`, slotwise).  So
the grand list challenge for `RS[F,L,k]` is decided by the `|F|^{(n−k)m}` words
that vanish on `I`, not by all `|F|^{nm}` words. -/
theorem listBoundHoldsFor_iff_vanishing {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (I : Finset ↥L) (hI : I.card ≤ k) :
    ListBoundHoldsFor F L k m δ ε
      ↔ ∀ f : ↥L → Fin m → F, (∀ i ∈ I, f i = 0) →
          (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f : ℚ)
            ≤ ε * (Fintype.card F : ℚ) := by
  classical
  refine ⟨fun h f _ => h f, fun h f => ?_⟩
  set c := interpWordM I f with hcdef
  have hc : c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := interpWordM_mem I hI f
  have hzero : ∀ i ∈ I, (f - c) i = 0 := by
    intro i hi
    rw [Pi.sub_apply, hcdef, interpWordM_eq I f hi, sub_self]
  have heq : Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f
      = Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ (f - c) := by
    conv_lhs => rw [show f = (f - c) + c from by abel]
    exact listSize_add_right _ (fun u hu => interleave_add_mem hu hc)
      (fun u hu => interleave_sub_mem hu hc) δ (f - c)
  rw [heq]
  exact h (f - c) hzero

/-- The base-code form of the same reduction. -/
theorem base_iff_vanishing {L : Finset F} {k : ℕ} {δ ε : ℚ}
    (I : Finset ↥L) (hI : I.card ≤ k) :
    (∀ f₀ : ↥L → F,
        (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ) ≤ ε * (Fintype.card F : ℚ))
      ↔ ∀ f₀ : ↥L → F, (∀ i ∈ I, f₀ i = 0) →
          (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ)
            ≤ ε * (Fintype.card F : ℚ) := by
  classical
  refine ⟨fun h f _ => h f, fun h f => ?_⟩
  have hc : interpWord I f ∈ Proxigap.RSCode F L k := interpWord_mem I hI f
  have heq : Proxigap.listSize (Proxigap.RSCode F L k) δ f
      = Proxigap.listSize (Proxigap.RSCode F L k) δ (f - interpWord I f) := by
    conv_lhs => rw [show f = (f - interpWord I f) + interpWord I f from by abel]
    have := listSize_add_mem (rsSubmodule L k) (c₀ := interpWord I f)
      (by rwa [← coe_rsSubmodule] at hc) δ (f - interpWord I f)
    rwa [coe_rsSubmodule] at this
  rw [heq]
  refine h _ fun i hi => ?_
  rw [Pi.sub_apply, interpWord_eq I f hi, sub_self]

/-- **Both quantifiers at once.**

Composing `Interleave.listBoundHoldsFor_iff_base` (which deletes the `m`,
in the paper's own regime `N(N−1) < |F|`) with `base_iff_vanishing` (which
deletes the codeword directions), the grand list-decoding challenge for
`RS[F, L, k]^{≡m}` is *equivalent* to a statement about the `|F|^{n−k}` words
vanishing on a fixed `k`-subset. -/
theorem listBoundHoldsFor_iff_base_vanishing {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hm : 0 < m) {N : ℕ}
    (hN : N * (N - 1) < Fintype.card F)
    (hNlow : (N : ℚ) - 1 ≤ ε * (Fintype.card F : ℚ))
    (hNbig : ε * (Fintype.card F : ℚ) < (N : ℚ))
    (I : Finset ↥L) (hI : I.card ≤ k) :
    ListBoundHoldsFor F L k m δ ε
      ↔ ∀ f₀ : ↥L → F, (∀ i ∈ I, f₀ i = 0) →
          (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ)
            ≤ ε * (Fintype.card F : ℚ) :=
  (listBoundHoldsFor_iff_base hm hN hNlow hNbig).trans (base_iff_vanishing I hI)

end Reduction

/-! ## 4. The third symmetry: rotating a smooth domain -/

section Dilation

variable {F : Type*} [Field F] [DecidableEq F] {L : Finset F} {k : ℕ}

/-- Multiplication by a nonzero `a` mapping `L` into itself is a permutation of
`L` — injective because `a ≠ 0`, hence bijective because `L` is finite. -/
noncomputable def dilate (L : Finset F) {a : F} (ha : a ≠ 0)
    (hL : ∀ x ∈ L, a * x ∈ L) : Equiv.Perm ↥L :=
  Equiv.ofBijective (fun x => ⟨a * (x : F), hL x x.2⟩)
    (Finite.injective_iff_bijective.mp fun _ _ hxy =>
      Subtype.ext (mul_left_cancel₀ ha (Subtype.ext_iff.mp hxy)))

omit [DecidableEq F] in
@[simp] theorem dilate_apply (L : Finset F) {a : F} (ha : a ≠ 0)
    (hL : ∀ x ∈ L, a * x ∈ L) (x : ↥L) :
    ((dilate L ha hL x : ↥L) : F) = a * (x : F) := rfl

omit [DecidableEq F] in
/-- **`p(aX)` has the degree of `p`.**  The general form: if a bijection of
evaluation domains is multiplication by `a`, it pulls Reed–Solomon codewords back
to Reed–Solomon codewords.  `Rescale` uses this across two different domains;
`RSCode_comp_dilate` below is the self-map case. -/
theorem mem_RSCode_comp {L M : Finset F} {a : F}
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

omit [DecidableEq F] in
/-- **A dilation is a code automorphism of `RS[F, L, k]`** — the self-map case of
`mem_RSCode_comp`. -/
theorem RSCode_comp_dilate {a : F} (ha : a ≠ 0) (hL : ∀ x ∈ L, a * x ∈ L)
    {c : ↥L → F} (hc : c ∈ Proxigap.RSCode F L k) :
    c ∘ dilate L ha hL ∈ Proxigap.RSCode F L k :=
  mem_RSCode_comp (a := a) (dilate L ha hL) (fun x => dilate_apply L ha hL x) hc

omit [DecidableEq F] in
/-- The inverse dilation also maps `L` into itself. -/
theorem dilate_inv_mem {a : F} (ha : a ≠ 0) (hL : ∀ x ∈ L, a * x ∈ L) :
    ∀ x ∈ L, a⁻¹ * x ∈ L := by
  intro x hx
  obtain ⟨y, hy⟩ := (dilate L ha hL).surjective ⟨x, hx⟩
  have hxy : a * (y : F) = x := congrArg Subtype.val hy
  rw [← hxy, ← mul_assoc, inv_mul_cancel₀ ha, one_mul]
  exact y.2

omit [DecidableEq F] in
theorem comp_dilate_dilate_inv {a : F} (ha : a ≠ 0) (hL : ∀ x ∈ L, a * x ∈ L)
    (c : ↥L → F) :
    (c ∘ dilate L ha hL) ∘ dilate L (inv_ne_zero ha) (dilate_inv_mem ha hL) = c := by
  funext x
  show c (dilate L ha hL (dilate L (inv_ne_zero ha) (dilate_inv_mem ha hL) x)) = c x
  refine congrArg c (Subtype.ext ?_)
  rw [dilate_apply, dilate_apply, ← mul_assoc, mul_inv_cancel₀ ha, one_mul]

omit [DecidableEq F] in
theorem RSCode_comp_dilate_iff {a : F} (ha : a ≠ 0) (hL : ∀ x ∈ L, a * x ∈ L)
    (c : ↥L → F) :
    c ∈ Proxigap.RSCode F L k ↔ c ∘ dilate L ha hL ∈ Proxigap.RSCode F L k := by
  refine ⟨RSCode_comp_dilate ha hL, fun h => ?_⟩
  have := RSCode_comp_dilate (k := k) (inv_ne_zero ha) (dilate_inv_mem ha hL) h
  rwa [comp_dilate_dilate_inv] at this

/-- **The list is invariant under rotating the received word.** -/
theorem listSize_comp_dilate {a : F} (ha : a ≠ 0) (hL : ∀ x ∈ L, a * x ∈ L)
    (δ : ℚ) (f : ↥L → F) :
    Proxigap.listSize (Proxigap.RSCode F L k) δ (f ∘ dilate L ha hL)
      = Proxigap.listSize (Proxigap.RSCode F L k) δ f :=
  listSize_comp_perm _ _ (RSCode_comp_dilate_iff ha hL) δ f

/-- On a smooth domain the generator itself is such an `a`: `μ_n` is a group. -/
theorem Smooth.g_mul_mem_pts (D : Smooth F) : ∀ x ∈ D.pts, D.g * x ∈ D.pts := by
  intro x hx
  obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
  rw [← pow_succ']
  exact D.pow_mem_pts _

/-- **Every rotation of a smooth domain is a code automorphism**, so the list is
constant along the orbit `f, f∘g, f∘g², …` — the third symmetry, on top of coset
translation and scaling. -/
theorem Smooth.listSize_comp_rotate (D : Smooth F) (δ : ℚ) (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) δ
        (f ∘ dilate D.pts D.g_ne_zero D.g_mul_mem_pts)
      = Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f :=
  listSize_comp_dilate D.g_ne_zero D.g_mul_mem_pts δ f

end Dilation

/-! ## 5. How much of the quantifier is gone -/

section Counting

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F}

/-- The words vanishing on `I` are the words on the complement of `I`. -/
noncomputable def vanishingEquiv (I : Finset ↥L) (m : ℕ) :
    {f : ↥L → Fin m → F // ∀ i ∈ I, f i = 0} ≃ ({i : ↥L // i ∉ I} → Fin m → F) where
  toFun f := fun i => f.1 (i : ↥L)
  invFun g := ⟨fun i => if h : i ∈ I then 0 else g ⟨i, h⟩, fun i hi => by simp [hi]⟩
  left_inv f := by
    refine Subtype.ext (funext fun i => ?_)
    dsimp only
    by_cases hi : i ∈ I
    · rw [dif_pos hi, f.2 i hi]
    · rw [dif_neg hi]
  right_inv g := by
    refine funext fun i => ?_
    dsimp only
    rw [dif_neg i.2]

/-- **The quantifier shrinks by a factor `|F|^{k·m}`.**

The original challenge quantifies over `|F|^{n·m}` words; after
`listBoundHoldsFor_iff_vanishing` it quantifies over `|F|^{(n−|I|)·m}`, and one
takes `|I| = k`. -/
theorem card_vanishing (I : Finset ↥L) (m : ℕ) :
    Fintype.card {f : ↥L → Fin m → F // ∀ i ∈ I, f i = 0}
      = Fintype.card F ^ ((L.card - I.card) * m) := by
  classical
  rw [Fintype.card_congr (vanishingEquiv I m)]
  have hcompl : Fintype.card {i : ↥L // i ∉ I} = L.card - I.card := by
    have h1 : Fintype.card {i : ↥L // i ∈ I} = I.card := Fintype.card_coe I
    have h2 := Fintype.card_subtype_compl (p := fun i : ↥L => i ∈ I)
    rw [h1, Fintype.card_coe] at h2
    exact h2
  rw [Fintype.card_fun, Fintype.card_fun, hcompl, Fintype.card_fin, ← pow_mul, mul_comm m]

end Counting

end Proxigap.Domain
