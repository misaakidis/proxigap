/-
# Proxigap.Domain.FirstMoment — the zeroth Fourier coefficient, and what it already decides

The Fourier picture of the challenge is the coset weight enumerator.  For a
linear code `C` and a received word `f`, `|Λ(C, δ, f)|` is the number of words of
weight `≤ δn` in the coset `f + C`, and Poisson summation writes that as

```text
        |Λ(C, δ, f)|  =  V(δ)/|F|^{n−k}                    ← the w = 0 term
                          + (1/|F|^{n−k}) Σ_{w ∈ C^⊥∖0} χ(−⟨w,f⟩)·K_δ(w) .
```

The main term is field-blind and completely explicit; every difficulty of the
prize lives in the character sum.  This module computes the main term **exactly**
— no characters needed, since the `w = 0` coefficient is just double counting —
and extracts everything it decides.

## The identity

```text
        Σ_f |Λ(C, δ, f)|  =  Σ_{c ∈ C} vol(δ)  =  |C| · V(δ)
```

(`sum_listSize`, the Fubini already present as `Moments.sum_listCount`), so the
**average** list size over all received words is `V(δ)·|F|^k/|F|^n`.  With the
exact weight count `W_r = C(n,r)·(|F|−1)^r` (`card_weight_eq`) this is a closed
form, and it is a *lower* bound on the maximum — which makes it a **refutation
tool that needs no construction at all**:

```text
        ε·|F|·|F|^n  <  |F|^k · C(n,r) · (|F|−1)^r    ⟹   δ = r/n is inadmissible.
```

That is `not_listBoundHoldsFor_of_firstMoment`.

## Attribution — this is not new

The identity and the refutation it yields are **[ABF26] Lemma 3.7**, stated there
for an arbitrary code and attributed to **[Eli57]**:
`|Λ(C,δ)| ≥ Vol_q(δ,n)/q^{n−k}`, proved by exactly the double count below
("there must exist `g` with `|Λ(C,δ,g)| ≥ E_f[|Λ(C,δ,f)|]`").  [ABF26]
Corollary 3.8 turns it into a closed form using the [MS77] volume estimate and is
therefore **stronger than what is proved here**, since this module lower-bounds
the ball by the single shell of weight `r` rather than by the full volume.

Specialised to Reed–Solomon it is **Justesen–Høholdt [JH01]** — some ball of
radius `n − g` holds at least `C(n,g)/q^{g−k}` codewords — whose crossing point
is [ABF26] Theorem 3.16 ([CW07]) verbatim: "the smallest `t` with
`C(n,t)/q^{t−k} ≤ 1`".  Cheng–Wan record the asymptotics as
`ĝ(n,k,q) = k + Θ(n/log n)`, i.e. the same `1/log₂|F|` gain computed below.  The
averaging converse is textbook (Guruswami, CMU Coding Theory notes, Lemma 2).

`lines_above_johnson.md` in this repository already cited "Eli57 Lem. 3.7–3.8".
This module did not, and presented the bound as its own; that was an error.

**What is this module's own**: the Lean formalization; the lift to `C^{≡m}`
through `Interleave.listSize_le_interleave`, putting the classical bound inside
the prize's `ListBoundHoldsFor` predicate; the identification of the `t = 0` case
with `PerCode.capacity_admissible_iff`; and the measured comparison against
Tower's KKH coset family, where the 2-power block quantization decides the ratio.
Calling it "the `w = 0` Fourier coefficient" is a framing choice — neither
[ABF26]'s proof nor the Lean proof mentions a character.

    [Eli57] P. Elias, "List decoding for noisy channels", MIT RLE TR 335, 1957.
    [JH01]  Justesen, Høholdt, "Bounds on list decoding of MDS codes",
            IEEE Trans. Inform. Theory 47(4):1604-1609, 2001.
    [CW07]  Cheng, Wan, "On the List and Bounded Distance Decodability of
            Reed-Solomon Codes", SIAM J. Comput. 37(1):195-209, 2007.

## What it decides, numerically

With `q = 2^Q`, `M = ε*·q = 2^{Q−128}` and `r = n − k − t`, the condition is
exactly

```text
        C(n, k + t)  >  2^{(Q − 128) + Q·t}          (up to (q/(q−1))^r ≈ 1)
```

so `δ*_C < (1−ρ) − t_max/n`, and the gain `t_max/n → 1/Q = 1/log₂|F|`.

Two things fall out (`experiments/first_moment_vs_kkh.py`).

**It subsumes the capacity refutation.**  At `t = 0` the condition is
`C(n,k) > ε*·|F|` — precisely the failing half of
`PerCode.capacity_admissible_iff`, which is proved there from an *explicit* word
`x ↦ x^k`.  The first moment reproduces it from counting alone, and keeps going
for `t ≥ 1`.  Measured at `ρ = 1/2`, `|F| = 2^256`: nothing refuted at `n = 128`
(capacity really is admissible there), `t = 0` at `n = 256`, `t = 4095` at
`n = 2^20`, i.e. `δ*_C < 0.496095`.

**It matches — and sometimes beats — the explicit construction.**
`Tower.isDeltaStarGrid_lt_coset_of_eq` refutes above `(1−ρ) − (c−1)/n`, where the
block count `u = n/c` must satisfy `C(u−1, u/2) > ε*·|F|`, i.e. `u ≥ 133` at
`|F| = 2^256`.  But on a smooth domain `n = 2^v` the block count is a **power of
two**, so `u ≥ 133` really means `u ≥ 256` — which is exactly the constant
Tower's corollary quotes.  The first moment has no such quantization, and the
measured comparison is:

```text
        |F| = 2^192     KKH better        ratio 0.67
        |F| = 2^256     IDENTICAL         ratio 1.00   (every n from 2^9 to 2^20)
        |F| = 2^384     first moment wins ratio 1.33
        |F| = 2^512     identical         ratio 1.00
```

At the prize's own field size the counting bound and the best construction in
this repository give **the same answer**, and at `|F| = 2^384` counting is
strictly better — because the 2-power block quantization costs KKH a factor two
there and costs the first moment nothing.

## Why this is the honest state of the Fourier route

The `w = 0` term is free and gives a bound within a factor two of the best known
construction.  Everything beyond it requires cancellation in
`Σ_{w ∈ C^⊥∖0} χ(−⟨w,f⟩)K_δ(w)` — and `f` is adversarial, so the phases cannot be
averaged away.  That is the real content of `G-FOURIER`, and it is untouched
here.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Moments
import Proxigap.Domain.Coset

namespace Proxigap.Domain

open Finset

/-! ## 1. The exact number of words of a given weight -/

section Weight

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The support of a word, as a `Finset`. -/
def support (u : ι → F) : Finset ι := univ.filter fun i => u i ≠ 0

/-- Words with a **prescribed** support form a product set: free nonzero choices
on the support, forced zeroes off it. -/
theorem filter_support_eq (S : Finset ι) :
    ((univ : Finset (ι → F)).filter fun u => support u = S)
      = Fintype.piFinset (fun i => if i ∈ S then (univ.erase (0 : F)) else {(0 : F)}) := by
  ext u
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset]
  constructor
  · intro h i
    by_cases hi : i ∈ S
    · rw [if_pos hi]
      refine Finset.mem_erase.mpr ⟨?_, Finset.mem_univ _⟩
      rw [← h, support, Finset.mem_filter] at hi
      exact hi.2
    · rw [if_neg hi, Finset.mem_singleton]
      by_contra hu
      exact hi (h ▸ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hu⟩))
  · intro h
    ext i
    simp only [support, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro hu
      by_contra hi
      have hs := h i
      rw [if_neg hi, Finset.mem_singleton] at hs
      exact hu hs
    · intro hi
      have hs := h i
      rw [if_pos hi] at hs
      exact (Finset.mem_erase.mp hs).1

/-- There are `(|F| − 1)^{|S|}` words with support exactly `S`. -/
theorem card_filter_support_eq (S : Finset ι) :
    ((univ : Finset (ι → F)).filter fun u => support u = S).card
      = (Fintype.card F - 1) ^ S.card := by
  classical
  rw [filter_support_eq, Fintype.card_piFinset]
  have hcard : ∀ i : ι,
      (if i ∈ S then (univ.erase (0 : F)) else {(0 : F)}).card
        = if i ∈ S then (Fintype.card F - 1) else 1 := by
    intro i
    by_cases hi : i ∈ S <;>
      simp [hi, Finset.card_erase_of_mem, Finset.card_univ]
  simp_rw [hcard]
  rw [Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]

/-- **The exact weight count**: `W_r = C(n, r)·(|F| − 1)^r`.

The `w = 0` Fourier coefficient needs this and nothing else. -/
theorem card_weight_eq (r : ℕ) :
    ((univ : Finset (ι → F)).filter fun u => (support u).card = r).card
      = (Fintype.card ι).choose r * (Fintype.card F - 1) ^ r := by
  classical
  have hsplit : ((univ : Finset (ι → F)).filter fun u => (support u).card = r)
      = ((univ : Finset ι).powersetCard r).biUnion
          (fun S => (univ : Finset (ι → F)).filter fun u => support u = S) := by
    ext u
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_biUnion,
      Finset.mem_powersetCard]
    constructor
    · intro h
      exact ⟨support u, ⟨Finset.subset_univ _, h⟩, rfl⟩
    · rintro ⟨S, ⟨-, hScard⟩, hu⟩
      rw [hu]
      exact hScard
  have hdisj : ∀ S ∈ (univ : Finset ι).powersetCard r, ∀ S' ∈ (univ : Finset ι).powersetCard r,
      S ≠ S' → Disjoint ((univ : Finset (ι → F)).filter fun u => support u = S)
        ((univ : Finset (ι → F)).filter fun u => support u = S') := by
    intro S _ S' _ hne
    rw [Finset.disjoint_left]
    intro u hu hu'
    exact hne (((Finset.mem_filter.mp hu).2).symm.trans (Finset.mem_filter.mp hu').2)
  rw [hsplit, Finset.card_biUnion hdisj]
  have : ∀ S ∈ (univ : Finset ι).powersetCard r,
      ((univ : Finset (ι → F)).filter fun u => support u = S).card
        = (Fintype.card F - 1) ^ r := by
    intro S hS
    rw [card_filter_support_eq, (Finset.mem_powersetCard.mp hS).2]
  rw [Finset.sum_congr rfl this, Finset.sum_const, Finset.card_powersetCard,
    Finset.card_univ, smul_eq_mul]

/-- **The ball is at least as big as one of its shells.**

Every `c + u` with `u` of weight `r` is at relative distance `r/n` from `c`. -/
theorem card_weight_le_ballVol {δ : ℚ} (c : ι → F) (r : ℕ)
    (hr : (r : ℚ) / (Fintype.card ι : ℚ) ≤ δ) :
    (Fintype.card ι).choose r * (Fintype.card F - 1) ^ r ≤ Proxigap.ballVol δ c := by
  classical
  rw [← card_weight_eq (ι := ι) (F := F) r, Proxigap.ballVol]
  refine Finset.card_le_card_of_injOn (fun u => c + u) (fun u hu => ?_)
    (fun u _ u' _ h => by simpa using h)
  refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
  have hfe : ((univ : Finset ι).filter fun i => (c + u) i ≠ c i) = support u := by
    refine Finset.filter_congr fun i _ => ?_
    simp
  rw [Proxigap.relDist_eq_div, hfe, (Finset.mem_filter.mp hu).2]
  exact hr

end Weight

/-! ## 2. The first-moment identity for `listSize` -/

section FirstMoment

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Field F] in
theorem listSize_eq_card_filter (C : Set (ι → F)) (δ : ℚ) (f : ι → F) :
    Proxigap.listSize C δ f
      = ((Set.toFinite C).toFinset.filter fun c => Proxigap.relDist f c ≤ δ).card := by
  classical
  rw [Proxigap.listSize, Set.ncard_eq_toFinset_card _ (Set.toFinite _)]
  congr 1
  ext c
  simp

omit [Field F] in
/-- **The first moment, exactly.**

```text
        Σ_f |Λ(C, δ, f)|  =  Σ_{c ∈ C} vol(δ, c) .
```

This is the `w = 0` term of the Fourier expansion of the coset weight
enumerator, and it is pure double counting: each pair `(f, c)` with `c` a
codeword near `f` is counted once from each side. -/
theorem sum_listSize (C : Set (ι → F)) (δ : ℚ) :
    ∑ f : ι → F, Proxigap.listSize C δ f
      = ∑ c ∈ (Set.toFinite C).toFinset, Proxigap.ballVol δ c := by
  classical
  simp only [listSize_eq_card_filter, Proxigap.ballVol, Finset.card_filter]
  rw [Finset.sum_comm]

omit [Field F] in
/-- **The average is a lower bound on the maximum.**  If the total exceeds
`M·|F|^n` then some received word has list size `> M`. -/
theorem exists_listSize_gt (C : Set (ι → F)) (δ : ℚ) {M : ℕ}
    (h : M * Fintype.card (ι → F) < ∑ f : ι → F, Proxigap.listSize C δ f) :
    ∃ f : ι → F, M < Proxigap.listSize C δ f := by
  by_contra hcon
  simp only [not_exists, not_lt] at hcon
  have : ∑ f : ι → F, Proxigap.listSize C δ f ≤ ∑ _f : ι → F, M :=
    Finset.sum_le_sum fun f _ => hcon f
  rw [Finset.sum_const, Finset.card_univ, smul_eq_mul, mul_comm] at this
  omega

end FirstMoment

/-! ## 3. The refutation that needs no construction -/

section Refutation

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- `|F|^k ≤ |RS[F, L, k]|`: an information set of size `k` injects into the
code, by Lagrange interpolation (`Coset.interpWord`). -/
theorem pow_le_card_RSCode {L : Finset F} {k : ℕ} (I : Finset ↥L) (hI : I.card = k) :
    Fintype.card F ^ k
      ≤ (Set.toFinite (Proxigap.RSCode F L k)).toFinset.card := by
  classical
  have hcardI : Fintype.card (↥I → F) = Fintype.card F ^ k := by
    rw [Fintype.card_fun, Fintype.card_coe, hI]
  rw [← hcardI, ← Finset.card_univ]
  refine Finset.card_le_card_of_injOn
    (fun g => interpWord I (fun x => if h : x ∈ I then g ⟨x, h⟩ else 0))
    (fun g _ => (Set.Finite.mem_toFinset _).mpr (interpWord_mem I (le_of_eq hI) _))
    (fun g _ g' _ heq => ?_)
  have heq' : interpWord I (fun x => if h : x ∈ I then g ⟨x, h⟩ else 0)
      = interpWord I (fun x => if h : x ∈ I then g' ⟨x, h⟩ else 0) := heq
  funext i
  have h1 := interpWord_eq I (fun x => if h : x ∈ I then g ⟨x, h⟩ else 0) i.2
  have h2 := interpWord_eq I (fun x => if h : x ∈ I then g' ⟨x, h⟩ else 0) i.2
  rw [heq'] at h1
  have key : (if h : (i : ↥L) ∈ I then g ⟨i, h⟩ else 0)
      = (if h : (i : ↥L) ∈ I then g' ⟨i, h⟩ else 0) := h1.symm.trans h2
  rwa [dif_pos i.2, dif_pos i.2] at key

/-- **The first-moment refutation.**

If the *average* list size exceeds the budget then so does the maximum, and no
construction is needed to see it:

```text
        ε·|F| · |F|^n  <  |F|^k · C(n, r) · (|F| − 1)^r
                ⟹  the radius r/n is inadmissible for RS[F, L, k].
```

The three factors on the right are the code size, the number of supports of size
`r`, and the number of nonzero error patterns on each — i.e. exactly the `w = 0`
Fourier coefficient of the coset weight enumerator. -/
theorem exists_listSize_gt_of_firstMoment {L : Finset F} {k r : ℕ} {δ : ℚ}
    (I : Finset ↥L) (hI : I.card = k)
    (hr : (r : ℚ) / (L.card : ℚ) ≤ δ) {M : ℕ}
    (hbig : M * Fintype.card F ^ L.card
      < Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r)) :
    ∃ f : ↥L → F, M < Proxigap.listSize (Proxigap.RSCode F L k) δ f := by
  classical
  refine exists_listSize_gt _ δ ?_
  rw [sum_listSize]
  have hι : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hlow : ∀ c ∈ (Set.toFinite (Proxigap.RSCode F L k)).toFinset,
      L.card.choose r * (Fintype.card F - 1) ^ r ≤ Proxigap.ballVol δ c := by
    intro c _
    have := card_weight_le_ballVol (ι := ↥L) (F := F) (δ := δ) c r (by rwa [hι])
    rwa [hι] at this
  calc M * Fintype.card (↥L → F)
      = M * Fintype.card F ^ L.card := by rw [Fintype.card_fun, hι]
    _ < Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r) := hbig
    _ ≤ (Set.toFinite (Proxigap.RSCode F L k)).toFinset.card
          * (L.card.choose r * (Fintype.card F - 1) ^ r) :=
        Nat.mul_le_mul_right _ (pow_le_card_RSCode I hI)
    _ ≤ ∑ _c ∈ (Set.toFinite (Proxigap.RSCode F L k)).toFinset,
          (L.card.choose r * (Fintype.card F - 1) ^ r) := by
        rw [Finset.sum_const, smul_eq_mul, mul_comm]
    _ ≤ ∑ c ∈ (Set.toFinite (Proxigap.RSCode F L k)).toFinset, Proxigap.ballVol δ c :=
        Finset.sum_le_sum hlow

/-- **The radius is inadmissible**, in the challenge's own predicate.

The base-code refutation lifts to `C^{≡m}` for free: repeating the bad word `m`
times has at least the base list (`Interleave.listSize_le_interleave`). -/
theorem not_listBoundHoldsFor_of_firstMoment {L : Finset F} {k m r : ℕ} {δ ε : ℚ}
    (hm : 0 < m) (I : Finset ↥L) (hI : I.card = k)
    (hr : (r : ℚ) / (L.card : ℚ) ≤ δ) {M : ℕ}
    (hM : ε * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ L.card
      < Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r)) :
    ¬ ListBoundHoldsFor F L k m δ ε := by
  intro h
  obtain ⟨f₀, hf₀⟩ := exists_listSize_gt_of_firstMoment I hI hr hbig
  have hlift : Proxigap.listSize (Proxigap.RSCode F L k) δ f₀
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun i _ => f₀ i) := listSize_le_interleave _ hm f₀
  have hq : ((M : ℕ) : ℚ)
      < (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ) := by exact_mod_cast hf₀
  have hq2 : (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun i _ => f₀ i) : ℚ) := by exact_mod_cast hlift
  have := h (fun i _ => f₀ i)
  linarith

end Refutation

end Proxigap.Domain
