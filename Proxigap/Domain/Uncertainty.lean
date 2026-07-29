/-
# Proxigap.Domain.Uncertainty — the finite uncertainty principle on `ZMod N`

For `0 ≠ f : ZMod N → ℂ`,

```text
        |supp f| · |supp 𝓕 f|  ≥  N .
```

This is the Donoho–Stark / Matolcsi–Szűcs uncertainty principle, the finite
abelian shadow of `Δx · Δp ≥ ℏ/2`.  `DEEP.md`'s "validate the model" list wants
it because the *equality cases* are supposed to be our crystal combs: the claim
under test is "the crystal is exactly the set of minimum-uncertainty states".

## The literature statement, checked before formalizing

* **Inequality.** `|supp f| · |supp f̂| ≥ |G|` for every finite abelian `G` and
  every `0 ≠ f : G → ℂ`.  Due to Matolcsi–Szűcs (1973) in the locally compact
  abelian setting; Donoho–Stark (1989) gave the elementary cyclic proof.
* **Equality.** Equality holds **iff** `f = c · χ · 1_{a + H}` for some
  `c ∈ ℂ^*`, some character `χ` of `G`, some subgroup `H ≤ G` and some
  `a ∈ G` — i.e. iff `f` is a modulated, translated, scaled indicator of a
  **coset of a subgroup**.  The equality case is due to K. T. Smith (1990);
  for `G` cyclic of prime order Tao's sharper `|supp f| + |supp f̂| ≥ p + 1`
  replaces it.  The characterization is specific to `ℂ` (or to fields with
  enough roots of unity); the arbitrary-field versions in the recent literature
  state weaker conclusions.

So the claim as handed to this file is **correct as stated about cosets**.  What
is *not* correct is the reading of it in terms of this repository's crystal —
see "The correction" below.

## What is proved here

* `dft_orthogonality` — `∑_k ψ(a·k) = N·[a = 0]`, derived from `ZMod.dft_dft`
  (Fourier inversion) rather than from a Gauss-sum computation.
* `uncertainty` — the inequality, over `ZMod N` for arbitrary `N ≠ 0`, by the
  standard three-line sup-norm chain: `‖𝓕 f‖_∞ ≤ |supp f| · ‖f‖_∞` from the
  definition, `‖f‖_∞ ≤ N⁻¹ · |supp 𝓕 f| · ‖𝓕 f‖_∞` from inversion, and
  `‖f‖_∞ > 0`.  Note this needs **only** inversion and `‖ψ a‖ = 1`; Parseval
  (`NormBound.sum_normSq_dft`, a different setup) is not used.
* `uncertainty_eq_of_single` and `uncertainty_eq_of_addChar` — the two
  degenerate cosets `H = 0` and `H = G` attain the bound, so the inequality is
  sharp at both ends of the range.

## What is NOT proved here (honest scope)

The **equality characterization** (`equality ↔ modulated coset indicator`) is
not formalized.  The forward direction — a modulated coset indicator attains
the bound — needs the annihilator count `|H| · |H^⊥| = N`, i.e. Pontryagin
duality for `ZMod N`, which `Mathlib` has only in the `FiniteAbelian`
character-group form; the reverse direction (K. T. Smith) additionally needs
the additive-rigidity step `|A − A| = |A| → A` is a coset, which is separate
infrastructure.  Both are recorded as open in the ledger
(`UNCERTAINTY.EQUALITY.THM`) rather than sketched.

## The correction (a finding, not a formalization)

DEEP/R48's anchor — "the crystal is exactly the set of minimum-uncertainty
states" — is **false as stated**, and the literature statement above is what
shows it.  Minimum-uncertainty states are modulated indicators of a **single
coset**.  This repository's crystal is a **union** of blocks:
`Crystal.lean`/`univ.Vacuum` classify zero energy as
`∃ S, M = S.biUnion (D.block d₀)`, with `S` arbitrary.  A union of two or more
blocks is not a coset and does **not** attain the bound.  Concretely, in
`G = ZMod 8` with `H = {0, 4}`, the two-coset union `A = {0, 1, 4, 5}` has
`|supp 1_A| = 4` and `|supp 𝓕 1_A| = 3` (the transform is
`(1 + ω^{-k})(1 + (-1)^k)`, vanishing at `k` odd and at `k = 4`), so the
product is `12 > 8`.

The true statement is therefore: **the single blocks are exactly the
minimum-uncertainty states, and the crystal is the set of their unions** —
"minimum uncertainty" characterizes the crystal's *generators*, not the
crystal.  That is a weaker anchor for the quantum-from-crystal derivation than
R48 assumed, and it is the same shape of error as the `Bulk.lean` zero-locus
sketch: a correct theorem about fibres/cosets, over-read one union too far.

corpus pointers: `UNCERTAINTY.EQUALITY.THM`.

Standard axioms; zero `sorry`; no `native_decide`.  `ℂ` is used in both the
statements and the proofs here (the support sizes are combinatorial but the
transform is not), so this module joins the analysis quarantine's allowlist.
-/
import Mathlib.Analysis.Fourier.ZMod
import Mathlib.Analysis.Normed.Ring.Finite

namespace Proxigap.Domain

open Finset ZMod

variable {N : ℕ} [NeZero N]

/-! ## Supports -/

/-- The support of `f : ZMod N → ℂ`, as a `Finset`. -/
noncomputable def fSupport (f : ZMod N → ℂ) : Finset (ZMod N) :=
  (Set.toFinite (Function.support f)).toFinset

@[simp] theorem mem_fSupport {f : ZMod N → ℂ} {x : ZMod N} :
    x ∈ fSupport f ↔ f x ≠ 0 := by
  simp [fSupport]

theorem sum_eq_sum_fSupport (f : ZMod N → ℂ) (g : ZMod N → ℂ)
    (hg : ∀ x, f x = 0 → g x = 0) :
    ∑ x : ZMod N, g x = ∑ x ∈ fSupport f, g x := by
  refine (Finset.sum_subset (Finset.subset_univ _) ?_).symm
  intro x _ hx
  exact hg x (by simpa using hx)

/-! ## Orthogonality, from Fourier inversion -/

/-- **Orthogonality of the standard additive character**, `∑_k ψ(a·k) = N·[a=0]`.
Derived from `ZMod.dft_dft` (which is Fourier inversion in disguise) applied to a
point mass, so no Gauss-sum machinery is needed. -/
theorem dft_orthogonality (a : ZMod N) :
    ∑ k : ZMod N, stdAddChar (a * k) = if a = 0 then (N : ℂ) else 0 := by
  by_cases ha : a = 0
  · simp [ha]
  · rw [if_neg ha]
    have h1 : 𝓕 (fun j : ZMod N => (if j = 0 then (1 : ℂ) else 0)) = fun _ => 1 := by
      funext k
      rw [dft_apply]
      rw [Finset.sum_eq_single (0 : ZMod N)]
      · simp
      · intro b _ hb; simp [hb]
      · intro h; exact absurd (Finset.mem_univ _) h
    have h2 := dft_dft (fun j : ZMod N => (if j = 0 then (1 : ℂ) else 0))
    rw [h1] at h2
    have h3 : 𝓕 (fun _ : ZMod N => (1 : ℂ)) (-a) = 0 := by
      rw [h2]
      simp [neg_eq_zero, ha]
    rw [dft_apply] at h3
    calc ∑ k : ZMod N, stdAddChar (a * k)
        = ∑ k : ZMod N, stdAddChar (-(k * -a)) • (1 : ℂ) := by
          refine Finset.sum_congr rfl fun k _ => ?_
          rw [smul_eq_mul, mul_one]
          congr 1
          ring
      _ = 0 := h3

/-! ## The uncertainty principle -/

/-- `‖𝓕 f‖_∞ ≤ |supp f| · ‖f‖_∞`: the transform of a sparse function is small,
straight from the definition and `‖ψ a‖ = 1`. -/
theorem norm_dft_le (f : ZMod N → ℂ) (M : ℝ) (hM : ∀ x, ‖f x‖ ≤ M) (k : ZMod N) :
    ‖𝓕 f k‖ ≤ (fSupport f).card * M := by
  rw [dft_apply]
  rw [sum_eq_sum_fSupport f _ (fun x hx => by simp [hx])]
  refine le_trans (norm_sum_le _ _) ?_
  refine le_trans (Finset.sum_le_card_nsmul _ _ M ?_) ?_
  · intro x _
    rw [smul_eq_mul, norm_mul, AddChar.norm_apply, one_mul]
    exact hM x
  · rw [nsmul_eq_mul]

/-- `‖f‖_∞ ≤ N⁻¹ · |supp 𝓕 f| · ‖𝓕 f‖_∞`: the dual bound, from Fourier
inversion. -/
theorem norm_le_of_dft (f : ZMod N → ℂ) (M : ℝ) (hM : ∀ k, ‖𝓕 f k‖ ≤ M)
    (x : ZMod N) :
    ‖f x‖ ≤ (N : ℝ)⁻¹ * ((fSupport (𝓕 f)).card * M) := by
  have hinv : f x = 𝓕⁻ (𝓕 f) x := by
    rw [LinearEquiv.symm_apply_apply]
  rw [hinv, invDFT_apply, norm_smul]
  have hN : ‖(N : ℂ)⁻¹‖ = (N : ℝ)⁻¹ := by
    rw [norm_inv, Complex.norm_natCast]
  rw [hN]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  rw [sum_eq_sum_fSupport (𝓕 f) _ (fun k hk => by simp [hk])]
  refine le_trans (norm_sum_le _ _) ?_
  refine le_trans (Finset.sum_le_card_nsmul _ _ M ?_) ?_
  · intro k _
    rw [smul_eq_mul, norm_mul, AddChar.norm_apply, one_mul]
    exact hM k
  · rw [nsmul_eq_mul]

/-- **THE FINITE UNCERTAINTY PRINCIPLE** (Donoho–Stark, Matolcsi–Szűcs).  For
every nonzero `f : ZMod N → ℂ`,

```text
        |supp f| · |supp 𝓕 f|  ≥  N .
```

A function and its Fourier transform cannot both be concentrated: the product of
the two support sizes is at least the size of the group.  The proof is the
sup-norm chain `‖f‖_∞ ≤ N⁻¹ |supp 𝓕 f| ‖𝓕 f‖_∞ ≤ N⁻¹ |supp 𝓕 f| |supp f|
‖f‖_∞`, divided by `‖f‖_∞ > 0`. -/
theorem uncertainty (f : ZMod N → ℂ) (hf : f ≠ 0) :
    N ≤ (fSupport f).card * (fSupport (𝓕 f)).card := by
  obtain ⟨x₀, -, hx₀⟩ :=
    Finset.exists_max_image (univ : Finset (ZMod N)) (fun x => ‖f x‖) univ_nonempty
  obtain ⟨k₀, -, hk₀⟩ :=
    Finset.exists_max_image (univ : Finset (ZMod N)) (fun k => ‖𝓕 f k‖) univ_nonempty
  set M : ℝ := ‖f x₀‖ with hMdef
  set M' : ℝ := ‖𝓕 f k₀‖ with hM'def
  have hMx : ∀ x, ‖f x‖ ≤ M := fun x => hx₀ x (Finset.mem_univ x)
  have hM'k : ∀ k, ‖𝓕 f k‖ ≤ M' := fun k => hk₀ k (Finset.mem_univ k)
  have hMpos : 0 < M := by
    obtain ⟨x, hx⟩ := Function.ne_iff.mp hf
    exact lt_of_lt_of_le (norm_pos_iff.mpr hx) (hMx x)
  -- the two halves of the chain
  have h1 : M' ≤ (fSupport f).card * M := norm_dft_le f M hMx k₀
  have h2 : M ≤ (N : ℝ)⁻¹ * ((fSupport (𝓕 f)).card * M') :=
    norm_le_of_dft f M' hM'k x₀
  -- combine
  have hNpos : (0 : ℝ) < N := by
    have := NeZero.ne N
    positivity
  have hcard : (0 : ℝ) ≤ (fSupport (𝓕 f)).card := by positivity
  have h3 : M ≤ (N : ℝ)⁻¹ * ((fSupport (𝓕 f)).card * ((fSupport f).card * M)) := by
    refine h2.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
    exact mul_le_mul_of_nonneg_left h1 hcard
  have h4 : (N : ℝ) ≤ (fSupport f).card * (fSupport (𝓕 f)).card := by
    rw [inv_mul_eq_div, div_le_iff₀ hNpos] at h3
    nlinarith [h3, hMpos]
  exact_mod_cast h4

/-! ## Sharpness: the two degenerate cosets attain the bound -/

/-- **A point mass attains the bound** (`H = 0`, the coset `{a}`): its transform
is unimodular everywhere, so `1 · N = N`. -/
theorem uncertainty_eq_of_single (a : ZMod N) :
    (fSupport (fun x : ZMod N => if x = a then (1 : ℂ) else 0)).card *
        (fSupport (𝓕 (fun x : ZMod N => if x = a then (1 : ℂ) else 0))).card = N := by
  have hsupp : fSupport (fun x : ZMod N => if x = a then (1 : ℂ) else 0) = {a} := by
    ext x
    simp only [mem_fSupport, Finset.mem_singleton]
    by_cases hx : x = a <;> simp [hx]
  have hdft : ∀ k : ZMod N,
      𝓕 (fun x : ZMod N => if x = a then (1 : ℂ) else 0) k = stdAddChar (-(a * k)) := by
    intro k
    rw [dft_apply, Finset.sum_eq_single a]
    · simp
    · intro b _ hb; simp [hb]
    · intro h; exact absurd (Finset.mem_univ _) h
  have hdsupp : fSupport (𝓕 (fun x : ZMod N => if x = a then (1 : ℂ) else 0))
      = (univ : Finset (ZMod N)) := by
    ext k
    simp only [mem_fSupport, Finset.mem_univ, iff_true, hdft k]
    intro h
    have : ‖stdAddChar (-(a * k))‖ = 1 := AddChar.norm_apply _ _
    rw [h] at this
    simp at this
  rw [hsupp, hdsupp, Finset.card_singleton, Finset.card_univ, ZMod.card, one_mul]

/-- **A character attains the bound** (`H = G`, the coset `G` itself): its
transform is a point mass at `b`, so `N · 1 = N`.  Together with
`uncertainty_eq_of_single` this shows the bound is sharp at both ends; the
intermediate cosets are the unproved part (see the module docstring). -/
theorem uncertainty_eq_of_addChar (b : ZMod N) :
    (fSupport (fun x : ZMod N => stdAddChar (b * x))).card *
        (fSupport (𝓕 (fun x : ZMod N => stdAddChar (b * x)))).card = N := by
  have hsupp : fSupport (fun x : ZMod N => stdAddChar (b * x)) = (univ : Finset (ZMod N)) := by
    ext x
    simp only [mem_fSupport, Finset.mem_univ, iff_true]
    intro h
    have : ‖stdAddChar (b * x)‖ = 1 := AddChar.norm_apply _ _
    rw [h] at this
    simp at this
  have hdft : ∀ k : ZMod N,
      𝓕 (fun x : ZMod N => stdAddChar (b * x)) k
        = if b - k = 0 then (N : ℂ) else 0 := by
    intro k
    rw [dft_apply, ← dft_orthogonality (b - k)]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [smul_eq_mul, ← AddChar.map_add_eq_mul]
    congr 1
    ring
  have hdsupp : fSupport (𝓕 (fun x : ZMod N => stdAddChar (b * x))) = {b} := by
    ext k
    simp only [mem_fSupport, Finset.mem_singleton, hdft k]
    constructor
    · intro h
      by_contra hk
      rw [if_neg (fun hbk => hk (by rw [sub_eq_zero] at hbk; exact hbk.symm))] at h
      exact h rfl
    · rintro rfl
      simp [NeZero.ne N]
  rw [hsupp, hdsupp, Finset.card_singleton, Finset.card_univ, ZMod.card, mul_one]

end Proxigap.Domain
