/-
# TerminalLean.Chain.Digital — B10, B15, B16

**What this file says, in plain mathematics.**  Two facts about the *smooth*
domain `μ_n`, `n = 2^k`, both proved here in a form that mentions neither the
prime `2` in `ℤ[ζ_n]` nor any valuation — only a ring homomorphism and a
symmetry.  (CHAIN's route, and the handoff's: *avoid formalizing valuations of
`ℤ[ζ]` — the hom is enough.*)

### B10 · the digital theorem

CHAIN B1: on `n = 2^k`, `2` is totally ramified in `ℤ[ζ_n]`, the residue field
is `𝔽₂`, and **every domain point is `1` mod `𝔮`** (B2).  All this file needs
of that is its *consequence*: a ring homomorphism `φ` to `𝔽₂` sending every
domain point to `1`.  Then, for **every** configuration `T` of size `m`,

```text
    φ(e_j(T)) = e_j(1,…,1) = C(m, j)      so     C(m,j) odd  ⟹  e_j(T) ≠ 0,
```

i.e. the index-`j` family `ℱ_j` is **identically empty** — "*seven lines, no
computation, no prime, no estimate*".  Which `j` these are is Lucas's theorem
(`bits(j) ⊆ bits(m)`), which is a statement about `C(m,j)` alone and is left
outside the Lean; the *theorem* does not need it.

### B15/B16 · the antipodal stratum and its enumerator

CHAIN B15: `t = 0 ⟺ E_T ∈ 𝔽[z²] ⟺ e_j(T) = 0` for every odd `j`.  The
mechanism is a **symmetry**, not a computation: if `T` is closed under the
antipodal involution `c ↦ c+h` (on which `α ↦ −α`), then re-indexing the
`j`-subsets by that involution gives `e_j(T) = (−1)^j e_j(T)`, so `2e_j(T) = 0`
— and `e_j(T) = 0` at odd `j` in any ring where `2` is not a zero divisor.
This is why the antipodal family is *contained in every odd family*, which is
CHAIN's "the family census is tight from below".

CHAIN B16: the two enumerators coincide, `C(h, s/2) = C(h, m/2)`, because
`s/2 + m/2 = h`.  "*What looked like two constants is one, by complementation.*"
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Esymm
import Mathlib.Data.ZMod.Basic

namespace TerminalLean.Chain

open Finset

variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-! ### Naturality, and the all-ones evaluation -/

omit [DecidableEq ι] in
/-- `e_j` is natural: a ring homomorphism may be pushed inside. -/
theorem esymmOn_map {S : Type*} [CommRing S] (φ : R →+* S) (α : ι → R) (T : Finset ι) (j : ℕ) :
    φ (esymmOn α T j) = esymmOn (fun c => φ (α c)) T j := by
  rw [esymmOn, esymmOn, map_sum]
  exact Finset.sum_congr rfl fun W _ => map_prod φ _ W

omit [DecidableEq ι] in
/-- `e_j(1,…,1) = C(|T|, j)` — the `j`-subsets are all counted with weight one. -/
theorem esymmOn_one (T : Finset ι) (j : ℕ) :
    esymmOn (fun _ => (1 : R)) T j = (T.card.choose j : R) := by
  rw [esymmOn]
  simp [Finset.card_powersetCard]

/-! ### B10 — the digital theorem -/

omit [DecidableEq ι] in
/-- **B10, congruence form.**  If a ring homomorphism `φ` sends every point of
the configuration to `1` — which on `μ_{2^k}` is the reduction mod `𝔮`, since
`Z_𝒟 = x^n − 1 ≡ (x−1)^n` makes the domain *one point of multiplicity `n`*
(CHAIN B1/B2) — then `e_j(T)` goes to the plain binomial coefficient:

`φ(e_j(T)) = C(|T|, j)`, **for every configuration `T`**. -/
theorem digital_congruence {S : Type*} [CommRing S] (φ : R →+* S) {α : ι → R} {T : Finset ι}
    (hφ : ∀ c ∈ T, φ (α c) = 1) (j : ℕ) :
    φ (esymmOn α T j) = (T.card.choose j : S) :=
  calc φ (esymmOn α T j)
      = esymmOn (fun c => φ (α c)) T j := esymmOn_map φ α T j
    _ = esymmOn (fun _ => (1 : S)) T j := esymmOn_congr hφ j
    _ = (T.card.choose j : S) := esymmOn_one T j

private theorem natCast_zmod_two_eq_one {k : ℕ} (hk : Odd k) : (k : ZMod 2) = 1 := by
  obtain ⟨t, rfl⟩ := hk
  push_cast
  rw [show (2 : ZMod 2) = 0 from by decide, zero_mul, zero_add]

omit [DecidableEq ι] in
/-- **B10 · the digital theorem.**  If `C(m, j)` is **odd** then `e_j(T) ≠ 0`
for *every* configuration `T` of size `m`: the index-`j` family is identically
empty, from the binary shape of `m` alone.

By Lucas, `C(m,j)` is odd exactly when `bits(j) ⊆ bits(m)`, so `2^{popcount m}`
of the `m+1` indices die at once; at CHAIN's answer point `ρ = 1/2`, `a = 2`,
where `m = 2^{k−1} − 2`, that is *every even `j`* — half the families.  The
Lucas step is a statement about the integer `C(m,j)` and is not needed for the
theorem itself. -/
theorem digital_theorem (φ : R →+* ZMod 2) {α : ι → R} {T : Finset ι}
    (hφ : ∀ c ∈ T, φ (α c) = 1) {j : ℕ} (hodd : Odd (T.card.choose j)) :
    esymmOn α T j ≠ 0 := by
  intro h
  have h1 : φ (esymmOn α T j) = 1 := by
    rw [digital_congruence φ hφ j]
    exact natCast_zmod_two_eq_one hodd
  rw [h, map_zero] at h1
  exact zero_ne_one h1

omit [DecidableEq ι] in
/-- **B10, rung-`a` corollary** (CHAIN: "*higher rungs die faster*").  The
rung-`a` witness locus at `j` asks `e_j(T) = ⋯ = e_{j+a−2}(T) = 0`; it is empty
as soon as **one** of those binomial coefficients is odd.

Written in the rung parametrization `a = b + 1` of `Chain/BinomialLine`, so the
conclusion is the literal negation of `binomial_line_exists_challenge`'s
right-hand side.  (The two cannot be *composed*: this lives over a ring with an
`𝔽₂`-point, that one over the code's field — see `Chain/Census`.) -/
theorem rung_family_empty (φ : R →+* ZMod 2) {α : ι → R} {T : Finset ι}
    (hφ : ∀ c ∈ T, φ (α c) = 1) {j b u : ℕ} (hu : u < b)
    (hodd : Odd (T.card.choose (j + u))) :
    ¬ (∀ u', u' < b → esymmOn α T (j + u') = 0) := by
  intro hall
  exact digital_theorem φ hφ hodd (hall u hu)

/-! ### B15 — the antipodal stratum

An **antipodal structure** on `T` is an involution `σ` of `T` under which the
domain point negates: on `μ_n` this is `c ↦ c + h`, `α ↦ −α`, the pairing of
CHAIN B13 (`T = P ⊎ U`; here `U = ∅`, the stratum `t = 0`). -/

/-- Re-indexing the `j`-subsets by an involution of `T` leaves `e_j` alone. -/
theorem esymmOn_comp_involution {σ : ι → ι} {T : Finset ι} (α : ι → R)
    (hσ : ∀ c ∈ T, σ c ∈ T) (hσσ : ∀ c ∈ T, σ (σ c) = c) (j : ℕ) :
    esymmOn (fun c => α (σ c)) T j = esymmOn α T j := by
  classical
  -- `σ` is injective on `T` because it is an involution there.
  have hinj : ∀ (W : Finset ι), W ⊆ T → Set.InjOn σ W := by
    intro W hWT a ha b hb hab
    have := congrArg σ hab
    rwa [hσσ a (hWT ha), hσσ b (hWT hb)] at this
  have hmap : ∀ W ∈ T.powersetCard j, W.image σ ∈ T.powersetCard j := by
    intro W hW
    obtain ⟨hWT, hcard⟩ := Finset.mem_powersetCard.1 hW
    refine Finset.mem_powersetCard.2 ⟨?_, ?_⟩
    · intro y hy
      obtain ⟨c, hc, rfl⟩ := Finset.mem_image.1 hy
      exact hσ c (hWT hc)
    · rw [Finset.card_image_of_injOn (hinj W hWT), hcard]
  have hinv : ∀ W ∈ T.powersetCard j, (W.image σ).image σ = W := by
    intro W hW
    obtain ⟨hWT, _⟩ := Finset.mem_powersetCard.1 hW
    rw [Finset.image_image]
    have hid : ∀ c ∈ W, (σ ∘ σ) c = id c := fun c hc => hσσ c (hWT hc)
    rw [Finset.image_congr hid, Finset.image_id]
  refine Finset.sum_nbij' (fun W => W.image σ) (fun W => W.image σ) hmap hmap hinv hinv ?_
  intro W hW
  obtain ⟨hWT, _⟩ := Finset.mem_powersetCard.1 hW
  exact (Finset.prod_image (fun a ha b hb => hinj W hWT ha hb)).symm

/-- **B15 · the antipodal stratum, the reflection.**  On a cell-closed
configuration, `e_j` is its own `(−1)^j`-multiple. -/
theorem esymmOn_antipodal {σ : ι → ι} {T : Finset ι} {α : ι → R}
    (hσ : ∀ c ∈ T, σ c ∈ T) (hσσ : ∀ c ∈ T, σ (σ c) = c) (hα : ∀ c ∈ T, α (σ c) = -α c)
    (j : ℕ) : esymmOn α T j = (-1) ^ j * esymmOn α T j := by
  calc esymmOn α T j
      = esymmOn (fun c => α (σ c)) T j := (esymmOn_comp_involution α hσ hσσ j).symm
    _ = esymmOn (flip T α) T j := esymmOn_congr (fun c hc => by rw [hα c hc, flip_mem hc]) j
    _ = (-1) ^ j * esymmOn α T j := esymmOn_flip_self α T j

/-- **B15 · every odd `e_j` is 2-torsion on the antipodal stratum.** -/
theorem two_esymmOn_antipodal_odd {σ : ι → ι} {T : Finset ι} {α : ι → R}
    (hσ : ∀ c ∈ T, σ c ∈ T) (hσσ : ∀ c ∈ T, σ (σ c) = c) (hα : ∀ c ∈ T, α (σ c) = -α c)
    {j : ℕ} (hj : Odd j) : 2 * esymmOn α T j = 0 := by
  have h := esymmOn_antipodal hσ hσσ hα j
  rw [hj.neg_one_pow, neg_one_mul] at h
  linear_combination h

/-- **B15.**  Away from characteristic 2 — CHAIN's `[P]` scope, and the whole
of Part B lives in `ℤ[ζ_n]` — the antipodal stratum lies inside **every** odd
family: `t = 0 ⟹ e_j(T) = 0` for every odd `j`.  Hence the family census
`Ξ₀ = C(h, m/2)` is a *lower* bound that no argument can push down. -/
theorem esymmOn_antipodal_odd_eq_zero [NoZeroDivisors R] (h2 : (2 : R) ≠ 0)
    {σ : ι → ι} {T : Finset ι} {α : ι → R}
    (hσ : ∀ c ∈ T, σ c ∈ T) (hσσ : ∀ c ∈ T, σ (σ c) = c) (hα : ∀ c ∈ T, α (σ c) = -α c)
    {j : ℕ} (hj : Odd j) : esymmOn α T j = 0 :=
  (mul_eq_zero.1 (two_esymmOn_antipodal_odd hσ hσσ hα hj)).resolve_left h2

/-! ### B16 — the enumerator's two hats coincide -/

/-- **B16.**  Cell-closed *witnesses* number `C(h, s/2)` and cell-closed
*supports* `C(h, m/2)`; these are equal because `s/2 + m/2 = h`.  What looked
like two constants is one, by complementation. -/
theorem choose_complement {h a b : ℕ} (hab : a + b = h) : h.choose a = h.choose b := by
  have hb : b = h - a := by omega
  rw [hb, Nat.choose_symm (by omega)]

end TerminalLean.Chain
