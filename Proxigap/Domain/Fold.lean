/-
# Proxigap.Domain.Fold — the even/odd projection, and where the factor 2 goes

The protocol's fold step, read as a map on *words* rather than on oracles.  On a
2-power domain `μ_n` of depth `v ≥ 1` the squaring map

```text
        π : μ_n → μ_{n/2} ,        x ↦ x²
```

is exactly 2-to-1 (`Tower.card_fibre_powImage` at `d = 2`) and its fibres are
the **antipodal pairs** `{x, −x}`: `−1 = g^{n/2}` (`neg_one_eq`), whose mere
existence forces `char F ≠ 2` (`two_ne_zero'`, so no characteristic hypothesis
is needed anywhere below — depth `≥ 1` supplies it).  Over each fibre a word
`f : μ_n → F` carries two values, and the fold is the change of basis

```text
        foldE f (x²) = (f(x) + f(−x)) / 2 ,
        foldO f (x²) = (f(x) − f(−x)) / (2x) ,
        f(x)         = foldE f (x²) + x · foldO f (x²) .
```

Packaged as `foldPair f : μ_{n/2} → Fin 2 → F` this is a word of the
**2-interleaved** code, matching `Proxigap.interleave`'s value type.

## The correlated-agreement kernel

`fold_agree_iff` is the lemma the module exists for.  At one point `y = x²` of
the folded domain,

```text
        foldE f (y) = foldE c (y)  ∧  foldO f (y) = foldO c (y)
                ⟺   f(x) = c(x)  ∧  f(−x) = c(−x) .
```

Neither direction is free: `⇐` is linearity of the fold, `⇒` is the inversion
of the `2 × 2` system and needs `2 ≠ 0` and `x ≠ 0`.  The two folded components
therefore agree on one and the *same* subset `Both(f,c) ⊆ μ_{n/2}` — never on
two different subsets.  That is what makes the pair a *correlated*-agreement
object, and the exact ℕ-level bookkeeping is

```text
        dis(foldPair f, foldPair c)  ≤  dis(f, c)              `card_dis_foldPair_le`
        agr(f, c)   ≤   n/2  +  |Both(f, c)|                   `card_agr_le_add_card_both`
```

The second is the first rewritten through `agr + dis = n` at both levels, with
`n = 2·(n/2)` (`card_pts_eq_two_mul`).  The `n/2` is the loss and it is tight:
a word agreeing with a codeword in exactly one place of every fibre has
`agr = n/2` upstairs and `Both = ∅` downstairs.

## The projection theorem

Dividing by the two block lengths turns `dis' ≤ dis` into

```text
        Δ(foldPair f, foldPair c)  ≤  2 · Δ(f, c)              `relDist_foldPair_le`
```

(`n/2` in the denominator downstairs against `n` upstairs), hence

```text
        |Λ(RS[F, μ_n, k], δ, f)| ≤ |Λ((RS[F, μ_{n/2}, k'])^{≡2}, 2δ, foldPair f)|
```

for `k ≤ 2k'` (`listSize_le_foldPair`).  This is an *embedding*, not a counting
argument: `foldPair` is injective on all words, because `fold_recover` gets `f`
back from its halves.  Composed with `Interleave`'s
`listBoundHoldsFor_interleave_of_base` it transports the challenge predicate
from level `n/2` up to level `n` (`listBoundHoldsFor_fold`) — the induction
step of the 2-adic route, **with a factor 2 on the radius.**

## Folding is interleaving here (`FOLDING.NOT.INTERLEAVING`)

At `m = 2` the projection is not merely an embedding: on codewords it is a
**bijection** onto the full interleaved code (`foldPair_bijOn`, for `k = 2k'`).
Surjectivity is `P := Pe(X²) + X·Po(X²)`, the inverse of the even/odd split.
So the degree-`k` code on `μ_n` and the 2-interleaving of the degree-`k/2` code
on `μ_{n/2}` are the *same* code up to the position-wise linear isomorphism
`(a, b) ↦ ((a+b)/2, (a−b)/(2x))`, and the 2-folded block metric — a position of
`μ_{n/2}` counts as correct iff *both* evaluations `f(x), f(−x)` are correct —
is exactly this module's `Both` set.

That identification is what makes the corpus claim `FOLDING.NOT.INTERLEAVING`
concrete on this domain: Guruswami–Rudra folded Reed–Solomon reaches capacity
because folding *coarsens* the metric, but at folding parameter `m = 2` with
`γ = ζ^{n/2} = −1` the coarsening degenerates into interleaving, which is
provably free (`Interleave`).  GR's capacity needs a high-order `γ`, where no
such position-wise isomorphism exists.  The prize offers only interleaving.

## Why this module *is* the MCA challenge

The factor 2 above is the honest content of `card_agr_le_add_card_both`, not an
artefact.  What one wants instead is the γ-fold

```text
        foldγ f  =  foldE f  +  γ · foldO f                    `foldGamma`
```

for random `γ ∈ F`, a *plain* word on `μ_{n/2}` in the same half code
(`foldGamma_mem_RSCode`).  The easy direction is here: on `Both(f,c)` every
linear combination of the two components agrees, so

```text
        ∀ γ,  agr(foldγ f, foldγ c)  ≥  |Both(f, c)|   `card_both_le_card_agr_foldGamma`
```

The converse — recovering top-level proximity from `foldγ`-proximity at a
random `γ` *without* the `n/2` giveaway — is precisely mutual correlated
agreement for the pair `(foldE, foldO)`: proximity of the random combination
must certify a single large set on which **both** components agree.  That is
the corpus object `MCA.LINEKERNEL.ONLY.ROUTE`, and it is why the coupling term
of the 2-adic induction (`GENERICITY.md`, route R1) *is* the MCA challenge
rather than merely resembling it.  MCA is what would compensate for the
order-2 degeneracy of `γ` along the 2-adic tower.

## Adjointness with `Descent`

`Descent.powDescend` is pre-composition with the same map `x ↦ x^d`; this
module is the **projection** direction along `d = 2`.  The two are adjoint
faces of one square: `powDescend` pushes a word *up* the tower and preserves
relative distance exactly (`Descent.relDist_powDescend`) because it duplicates
information; `foldPair` pushes a word *down* and pays a factor 2 because it
splits information across two interleaved slots that are only jointly
meaningful.  Lower bounds lift along `powDescend`; upper bounds descend along
`foldPair`.  `fold_descent.md` (notes track) walked the same axis for the
syndrome-fibre object and measured its product bound exponentially loose — the
loss lives in exactly the correlation that `Both(f,c)` makes explicit here.

corpus: `MCA.LINEKERNEL.ONLY.ROUTE`, `FOLDING.NOT.INTERLEAVING`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Descent
import Proxigap.Domain.Interleave

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 0. Preliminaries with no domain in them -/

omit [DecidableEq F] in
/-- In a field a square root is determined up to sign. -/
theorem eq_or_eq_neg_of_sq_eq_sq {a b : F} (h : a ^ 2 = b ^ 2) : a = b ∨ a = -b := by
  have hz : (a - b) * (a + b) = 0 := by linear_combination h
  rcases mul_eq_zero.mp hz with h1 | h1
  · exact Or.inl (sub_eq_zero.mp h1)
  · exact Or.inr (eq_neg_of_add_eq_zero_left h1)

/-- Splitting a range of even length into its even and odd halves. -/
private theorem sum_range_two_mul {M : Type*} [AddCommMonoid M] (g : ℕ → M) (t : ℕ) :
    ∑ i ∈ range (2 * t), g i = ∑ i ∈ range t, (g (2 * i) + g (2 * i + 1)) := by
  induction t with
  | zero => simp
  | succ t ih =>
      have h : 2 * (t + 1) = 2 * t + 1 + 1 := by ring
      rw [h, Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ, ih]
      abel

omit [DecidableEq F] in
/-- A sum of polynomials each below degree `b` is below degree `b`. -/
private theorem degree_sum_lt_of_forall {ι : Type*} {s : Finset ι}
    {f : ι → Polynomial F} {b : ℕ}
    (h : ∀ i ∈ s, (f i).degree < (b : WithBot ℕ)) :
    (∑ i ∈ s, f i).degree < (b : WithBot ℕ) :=
  lt_of_le_of_lt (Polynomial.degree_sum_le _ _)
    ((Finset.sup_lt_iff (WithBot.bot_lt_coe _)).mpr h)

omit [DecidableEq F] in
/-- `eval` as a truncated coefficient sum, in the `degree < n` form (which, unlike
`Polynomial.eval_eq_sum_range'`, also covers `p = 0` at `n = 0`). -/
private theorem eval_eq_sum_range_of_degree_lt {p : Polynomial F} {n : ℕ}
    (h : p.degree < (n : WithBot ℕ)) (x : F) :
    p.eval x = ∑ i ∈ range n, p.coeff i * x ^ i := by
  rcases eq_or_ne p 0 with rfl | hp
  · simp
  · exact Polynomial.eval_eq_sum_range' ((Polynomial.natDegree_lt_iff_degree_lt hp).mpr h) x

/-! ### The even/odd split of a polynomial

`P ↔ (Pe, Po)` with `P = Pe(X²) + X·Po(X²)` — a bijection between polynomials of
degree `< 2k'` and pairs of degree `< k'`, in both directions.  Mathlib has no
even/odd-part API, so both halves are built by hand from the coefficients. -/

omit [DecidableEq F] in
/-- **The even/odd split of a polynomial.**  `deg P < 2k'` gives `Pe`, `Po` of
degree `< k'` with `P(x) = Pe(x²) + x·Po(x²)`. -/
theorem exists_evenOdd_split (P : Polynomial F) (k' : ℕ)
    (hdeg : P.degree < ((2 * k' : ℕ) : WithBot ℕ)) :
    ∃ Pe Po : Polynomial F, Pe.degree < (k' : WithBot ℕ) ∧ Po.degree < (k' : WithBot ℕ) ∧
      ∀ x : F, P.eval x = Pe.eval (x ^ 2) + x * Po.eval (x ^ 2) := by
  classical
  refine ⟨∑ i ∈ range k', Polynomial.C (P.coeff (2 * i)) * Polynomial.X ^ i,
          ∑ i ∈ range k', Polynomial.C (P.coeff (2 * i + 1)) * Polynomial.X ^ i,
          ?_, ?_, ?_⟩
  · refine degree_sum_lt_of_forall fun i hi => ?_
    exact lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le _ _)
      (by exact_mod_cast Finset.mem_range.mp hi)
  · refine degree_sum_lt_of_forall fun i hi => ?_
    exact lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le _ _)
      (by exact_mod_cast Finset.mem_range.mp hi)
  · intro x
    have hE : (∑ i ∈ range k', Polynomial.C (P.coeff (2 * i)) * Polynomial.X ^ i).eval (x ^ 2)
        = ∑ i ∈ range k', P.coeff (2 * i) * x ^ (2 * i) := by
      rw [Polynomial.eval_finsetSum]
      exact Finset.sum_congr rfl fun i _ => by simp [pow_mul]
    have hO : (∑ i ∈ range k',
          Polynomial.C (P.coeff (2 * i + 1)) * Polynomial.X ^ i).eval (x ^ 2)
        = ∑ i ∈ range k', P.coeff (2 * i + 1) * x ^ (2 * i) := by
      rw [Polynomial.eval_finsetSum]
      exact Finset.sum_congr rfl fun i _ => by simp [pow_mul]
    rw [hE, hO, eval_eq_sum_range_of_degree_lt hdeg x,
      sum_range_two_mul (fun i => P.coeff i * x ^ i) k', Finset.mul_sum,
      ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [pow_succ]
    ring

omit [DecidableEq F] in
/-- **The reconstruction.**  Two polynomials of degree `< k'` assemble into one
of degree `< 2k'`.  This is the inverse of `exists_evenOdd_split`, and it is
what makes `foldPair` *surjective* onto the interleaved code. -/
theorem exists_evenOdd_join (Pe Po : Polynomial F) (k' : ℕ)
    (hE : Pe.degree < (k' : WithBot ℕ)) (hO : Po.degree < (k' : WithBot ℕ)) :
    ∃ P : Polynomial F, P.degree < ((2 * k' : ℕ) : WithBot ℕ) ∧
      ∀ x : F, P.eval x = Pe.eval (x ^ 2) + x * Po.eval (x ^ 2) := by
  classical
  refine ⟨(∑ i ∈ range k', Polynomial.C (Pe.coeff i) * Polynomial.X ^ (2 * i))
          + ∑ i ∈ range k', Polynomial.C (Po.coeff i) * Polynomial.X ^ (2 * i + 1),
          ?_, ?_⟩
  · refine lt_of_le_of_lt (Polynomial.degree_add_le _ _) (max_lt ?_ ?_)
    · refine degree_sum_lt_of_forall fun i hi => ?_
      refine lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le _ _) ?_
      have h := Finset.mem_range.mp hi
      exact_mod_cast (by omega : 2 * i < 2 * k')
    · refine degree_sum_lt_of_forall fun i hi => ?_
      refine lt_of_le_of_lt (Polynomial.degree_C_mul_X_pow_le _ _) ?_
      have h := Finset.mem_range.mp hi
      exact_mod_cast (by omega : 2 * i + 1 < 2 * k')
  · intro x
    rw [Polynomial.eval_add, Polynomial.eval_finsetSum, Polynomial.eval_finsetSum,
      eval_eq_sum_range_of_degree_lt hE (x ^ 2),
      eval_eq_sum_range_of_degree_lt hO (x ^ 2), Finset.mul_sum]
    refine congrArg₂ (· + ·) (Finset.sum_congr rfl fun i _ => ?_)
      (Finset.sum_congr rfl fun i _ => ?_)
    · simp [pow_mul]
    · rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
        pow_succ, pow_mul]
      ring

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The antipodal structure of a 2-power domain

Everything here is powered by one identity: `g^{n/2} = −1`. -/

omit [DecidableEq F] in
/-- A domain of depth `≥ 1` has even size. -/
theorem two_dvd_n (hv : 1 ≤ D.v) : 2 ∣ D.n := by
  refine ⟨2 ^ (D.v - 1), ?_⟩
  rw [Smooth.n, ← pow_succ']
  congr 1
  omega

omit [DecidableEq F] in
theorem blockCount_two_pos (hv : 1 ≤ D.v) : 0 < D.blockCount 2 :=
  D.blockCount_pos (D.two_dvd_n hv) (by norm_num)

omit [DecidableEq F] in
theorem blockCount_two_mul (hv : 1 ≤ D.v) : D.blockCount 2 * 2 = D.n :=
  D.blockCount_mul (D.two_dvd_n hv)

omit [DecidableEq F] in
/-- **`g^{n/2} = −1`.**  Its square is `g^n = 1` and it is not `1`; in a field
the only other square root of `1` is `−1`.  This is why the fibres of `x ↦ x²`
are antipodal pairs. -/
theorem neg_one_eq (hv : 1 ≤ D.v) : D.g ^ D.blockCount 2 = -1 := by
  have hmul := D.blockCount_two_mul hv
  have hpos := D.blockCount_two_pos hv
  have hsq : (D.g ^ D.blockCount 2) ^ 2 = (1 : F) ^ 2 := by
    rw [← pow_mul, hmul, D.pow_n, one_pow]
  have hne : D.g ^ D.blockCount 2 ≠ 1 :=
    D.isRoot'.pow_ne_one_of_pos_of_lt hpos.ne' (by omega)
  rcases eq_or_eq_neg_of_sq_eq_sq hsq with h | h
  · exact absurd h hne
  · simpa using h

omit [DecidableEq F] in
/-- **The domain forces `char F ≠ 2`.**  If `2 = 0` then `−1 = 1`, so
`g^{n/2} = 1` with `0 < n/2 < n`, contradicting primitivity.  Hence no
characteristic hypothesis is carried anywhere in this module: `1 ≤ v` supplies
it, and the statements compose with `Bridge`'s `charCond` machinery for free. -/
theorem two_ne_zero' (hv : 1 ≤ D.v) : (2 : F) ≠ 0 := by
  intro h
  have hmul := D.blockCount_two_mul hv
  have hpos := D.blockCount_two_pos hv
  refine D.isRoot'.pow_ne_one_of_pos_of_lt hpos.ne' (by omega) ?_
  rw [D.neg_one_eq hv]
  linear_combination -h

/-- The domain is closed under negation: `−x = g^{n/2}·x`. -/
theorem neg_mem_pts (hv : 1 ≤ D.v) {x : F} (hx : x ∈ D.pts) : -x ∈ D.pts := by
  obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
  have h : -(D.g ^ i) = D.g ^ (D.blockCount 2 + i) := by
    rw [pow_add, D.neg_one_eq hv]; ring
  rw [h]
  exact D.pow_mem_pts _

/-- **The antipode** `x ↦ −x`, as a self-map of the domain. -/
def negPt (hv : 1 ≤ D.v) (x : ↥D.pts) : ↥D.pts := ⟨-(x : F), D.neg_mem_pts hv x.2⟩

@[simp] theorem coe_negPt (hv : 1 ≤ D.v) (x : ↥D.pts) :
    ((D.negPt hv x : ↥D.pts) : F) = -(x : F) := rfl

@[simp] theorem negPt_negPt (hv : 1 ≤ D.v) (x : ↥D.pts) :
    D.negPt hv (D.negPt hv x) = x := Subtype.ext (by simp)

/-- The antipode is fixed-point free (`x ≠ 0`, `2 ≠ 0`), so every fibre of
`x ↦ x²` really has two points. -/
theorem negPt_ne (hv : 1 ≤ D.v) (x : ↥D.pts) : D.negPt hv x ≠ x := by
  intro h
  have h' : -(x : F) = (x : F) := congrArg Subtype.val h
  have hx : (x : F) ≠ 0 := D.ne_zero_of_mem x.2
  have hz : (2 : F) * (x : F) = 0 := by linear_combination -h'
  rcases mul_eq_zero.mp hz with h2 | h2
  · exact D.two_ne_zero' hv h2
  · exact hx h2

/-- **The fibre of `x ↦ x²` over `x²` is `{x, −x}`**, as the disjunction the
counting below consumes. -/
theorem eq_or_eq_negPt (hv : 1 ≤ D.v) {x x' : ↥D.pts}
    (h : (x' : F) ^ 2 = (x : F) ^ 2) : x' = x ∨ x' = D.negPt hv x := by
  rcases eq_or_eq_neg_of_sq_eq_sq h with h1 | h1
  · exact Or.inl (Subtype.ext h1)
  · exact Or.inr (Subtype.ext h1)

/-! ## 2. The folded domain `μ_{n/2}` and a square-root section -/

/-- Every point of `μ_{n/2} = D.powImage 2` is a square of a domain point. -/
theorem exists_sqrt (hv : 1 ≤ D.v) {y : F} (hy : y ∈ D.powImage 2) :
    ∃ x, x ∈ D.pts ∧ x ^ 2 = y := by
  have h := D.card_fibre_powImage (D.two_dvd_n hv) (by norm_num) y hy
  obtain ⟨x, hx⟩ : (D.pts.filter fun x => x ^ 2 = y).Nonempty := by
    rw [← Finset.card_pos, h]; norm_num
  exact ⟨x, (Finset.mem_filter.mp hx).1, (Finset.mem_filter.mp hx).2⟩

/-- **A section of the squaring map**: a chosen square root of each point of the
folded domain.  Everything below is proved independent of the choice
(`foldE_eq`, `foldO_eq`). -/
noncomputable def rep (hv : 1 ≤ D.v) (y : ↥(D.powImage 2)) : ↥D.pts :=
  ⟨(D.exists_sqrt hv y.2).choose, (D.exists_sqrt hv y.2).choose_spec.1⟩

theorem rep_sq (hv : 1 ≤ D.v) (y : ↥(D.powImage 2)) :
    ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) :=
  (D.exists_sqrt hv y.2).choose_spec.2

/-- The squaring map `π : μ_n → μ_{n/2}`, on subtypes. -/
def sqPt (hv : 1 ≤ D.v) (x : ↥D.pts) : ↥(D.powImage 2) :=
  ⟨(x : F) ^ 2, D.pow_mem_powImage (D.two_dvd_n hv) (by norm_num) (x : F) x.2⟩

@[simp] theorem coe_sqPt (hv : 1 ≤ D.v) (x : ↥D.pts) :
    ((D.sqPt hv x : ↥(D.powImage 2)) : F) = (x : F) ^ 2 := rfl

@[simp] theorem sqPt_negPt (hv : 1 ≤ D.v) (x : ↥D.pts) :
    D.sqPt hv (D.negPt hv x) = D.sqPt hv x := Subtype.ext (by simp)

theorem sqPt_rep (hv : 1 ≤ D.v) (y : ↥(D.powImage 2)) : D.sqPt hv (D.rep hv y) = y :=
  Subtype.ext (D.rep_sq hv y)

/-- The two block lengths: `n = 2·(n/2)`. -/
theorem card_pts_eq_two_mul (hv : 1 ≤ D.v) :
    D.pts.card = 2 * (D.powImage 2).card := by
  rw [D.card_pts, D.card_powImage (D.two_dvd_n hv) (by norm_num),
    ← D.blockCount_two_mul hv]
  ring

/-! ## 3. The word-level fold -/

/-- **The even half**: `foldE f (x²) = (f(x) + f(−x))/2`. -/
noncomputable def foldE (hv : 1 ≤ D.v) (f : ↥D.pts → F) (y : ↥(D.powImage 2)) : F :=
  (f (D.rep hv y) + f (D.negPt hv (D.rep hv y))) / 2

/-- **The odd half**: `foldO f (x²) = (f(x) − f(−x))/(2x)`. -/
noncomputable def foldO (hv : 1 ≤ D.v) (f : ↥D.pts → F) (y : ↥(D.powImage 2)) : F :=
  (f (D.rep hv y) - f (D.negPt hv (D.rep hv y))) / (2 * ((D.rep hv y : ↥D.pts) : F))

/-- **Well-definedness of the even half**: the formula is invariant under the
swap `x ↦ −x` of the fibre, so *any* representative computes it. -/
theorem foldE_eq (hv : 1 ≤ D.v) (f : ↥D.pts → F) {y : ↥(D.powImage 2)} {x : ↥D.pts}
    (hx : (x : F) ^ 2 = (y : F)) :
    D.foldE hv f y = (f x + f (D.negPt hv x)) / 2 := by
  have hsq : (x : F) ^ 2 = ((D.rep hv y : ↥D.pts) : F) ^ 2 := by
    rw [hx, D.rep_sq hv y]
  rcases D.eq_or_eq_negPt hv hsq with h | h
  · rw [h]; rfl
  · rw [h, D.negPt_negPt hv]
    unfold foldE
    rw [add_comm]

/-- **Well-definedness of the odd half**: the swap negates both the numerator and
the denominator. -/
theorem foldO_eq (hv : 1 ≤ D.v) (f : ↥D.pts → F) {y : ↥(D.powImage 2)} {x : ↥D.pts}
    (hx : (x : F) ^ 2 = (y : F)) :
    D.foldO hv f y = (f x - f (D.negPt hv x)) / (2 * (x : F)) := by
  have hsq : (x : F) ^ 2 = ((D.rep hv y : ↥D.pts) : F) ^ 2 := by
    rw [hx, D.rep_sq hv y]
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  rcases D.eq_or_eq_negPt hv hsq with h | h
  · rw [h]; rfl
  · have hne : ((D.rep hv y : ↥D.pts) : F) ≠ 0 := D.ne_zero_of_mem (D.rep hv y).2
    rw [h, D.negPt_negPt hv]
    unfold foldO
    rw [D.coe_negPt hv]
    rw [div_eq_div_iff (mul_ne_zero h2 hne)
      (by simpa [neg_ne_zero] using mul_ne_zero h2 hne)]
    ring

/-- **The inverse change of basis**: `f(x) = foldE f (x²) + x · foldO f (x²)`.
This is what makes the projection injective. -/
theorem fold_recover (hv : 1 ≤ D.v) (f : ↥D.pts → F) (x : ↥D.pts) :
    D.foldE hv f (D.sqPt hv x) + (x : F) * D.foldO hv f (D.sqPt hv x) = f x := by
  have hx : (x : F) ^ 2 = ((D.sqPt hv x : ↥(D.powImage 2)) : F) := by simp
  have hne : (x : F) ≠ 0 := D.ne_zero_of_mem x.2
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  rw [D.foldE_eq hv f hx, D.foldO_eq hv f hx]
  field_simp
  ring

/-! ## 4. The correlated-agreement kernel -/

/-- **THE lemma of this module.**  At one point `y = x²` of the folded domain,
*both* folded components of `f` and `c` agree **iff** `f` and `c` agree at
*both* points of the fibre `{x, −x}`.

`⇐` is linearity of the fold.  `⇒` inverts the `2 × 2` system and needs
`2 ≠ 0` (`two_ne_zero'`) and `x ≠ 0` (`Smooth.ne_zero_of_mem`).

The two components therefore agree on one and the same subset of `μ_{n/2}` —
this is the correlated-agreement structure, and the `Both` set it defines is
exactly the 2-folded block metric of `FOLDING.NOT.INTERLEAVING`. -/
theorem fold_agree_iff (hv : 1 ≤ D.v) (f c : ↥D.pts → F) {y : ↥(D.powImage 2)}
    {x : ↥D.pts} (hx : (x : F) ^ 2 = (y : F)) :
    (D.foldE hv f y = D.foldE hv c y ∧ D.foldO hv f y = D.foldO hv c y)
      ↔ (f x = c x ∧ f (D.negPt hv x) = c (D.negPt hv x)) := by
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  have hne : (x : F) ≠ 0 := D.ne_zero_of_mem x.2
  have hd : (2 : F) * (x : F) ≠ 0 := mul_ne_zero h2 hne
  rw [D.foldE_eq hv f hx, D.foldE_eq hv c hx, D.foldO_eq hv f hx, D.foldO_eq hv c hx]
  constructor
  · rintro ⟨h1, h1'⟩
    rw [div_eq_div_iff h2 h2] at h1
    rw [div_eq_div_iff hd hd] at h1'
    have hsum : f x + f (D.negPt hv x) = c x + c (D.negPt hv x) :=
      mul_right_cancel₀ h2 h1
    have hdif : f x - f (D.negPt hv x) = c x - c (D.negPt hv x) :=
      mul_right_cancel₀ hd h1'
    exact ⟨mul_left_cancel₀ h2 (by linear_combination hsum + hdif),
      mul_left_cancel₀ h2 (by linear_combination hsum - hdif)⟩
  · rintro ⟨h1, h1'⟩
    rw [h1, h1']
    exact ⟨rfl, rfl⟩

/-! ## 5. The 2-interleaved word -/

/-- **The fold, as a word of the 2-interleaved code**: slot `0` is the even
half, slot `1` the odd half. -/
noncomputable def foldPair (hv : 1 ≤ D.v) (f : ↥D.pts → F) :
    ↥(D.powImage 2) → Fin 2 → F :=
  fun y j => if j = 0 then D.foldE hv f y else D.foldO hv f y

@[simp] theorem foldPair_zero (hv : 1 ≤ D.v) (f : ↥D.pts → F) (y : ↥(D.powImage 2)) :
    D.foldPair hv f y 0 = D.foldE hv f y := by simp [foldPair]

@[simp] theorem foldPair_one (hv : 1 ≤ D.v) (f : ↥D.pts → F) (y : ↥(D.powImage 2)) :
    D.foldPair hv f y 1 = D.foldO hv f y := by
  simp only [foldPair, if_neg (by decide : ¬ (1 : Fin 2) = 0)]

theorem foldPair_slot_zero (hv : 1 ≤ D.v) (f : ↥D.pts → F) :
    (fun y => D.foldPair hv f y 0) = D.foldE hv f := funext fun _ => by simp

theorem foldPair_slot_one (hv : 1 ≤ D.v) (f : ↥D.pts → F) :
    (fun y => D.foldPair hv f y 1) = D.foldO hv f := funext fun _ => by simp

theorem foldPair_apply_eq_iff (hv : 1 ≤ D.v) (f c : ↥D.pts → F)
    (y : ↥(D.powImage 2)) :
    D.foldPair hv f y = D.foldPair hv c y
      ↔ (D.foldE hv f y = D.foldE hv c y ∧ D.foldO hv f y = D.foldO hv c y) := by
  constructor
  · intro h
    exact ⟨by simpa using congrFun h 0, by simpa using congrFun h 1⟩
  · rintro ⟨h1, h2⟩
    funext j
    by_cases hj : j = 0
    · simp only [foldPair, if_pos hj, h1]
    · simp only [foldPair, if_neg hj, h2]

/-- **A position of the folded domain is correct iff both fibre values are.**
The `Both` set, in one statement. -/
theorem foldPair_apply_eq_iff_fibre (hv : 1 ≤ D.v) (f c : ↥D.pts → F)
    {y : ↥(D.powImage 2)} {x : ↥D.pts} (hx : (x : F) ^ 2 = (y : F)) :
    D.foldPair hv f y = D.foldPair hv c y
      ↔ (f x = c x ∧ f (D.negPt hv x) = c (D.negPt hv x)) :=
  (D.foldPair_apply_eq_iff hv f c y).trans (D.fold_agree_iff hv f c hx)

/-- **The projection is injective on all words** — not just on codewords —
because `fold_recover` reconstructs `f`. -/
theorem foldPair_injective (hv : 1 ≤ D.v) :
    Function.Injective (D.foldPair hv) := by
  intro f c h
  funext x
  have hx : (x : F) ^ 2 = ((D.sqPt hv x : ↥(D.powImage 2)) : F) := by simp
  exact ((D.foldPair_apply_eq_iff_fibre hv f c hx).mp (congrFun h _)).1

/-! ## 6. The exact ℕ-level bookkeeping -/

/-- **The heart of the radius accounting.**  Every disagreement downstairs is
witnessed by a disagreement upstairs inside its own fibre, and distinct folded
positions have disjoint fibres:

```text
        dis(foldPair f, foldPair c)  ≤  dis(f, c) .
```
-/
theorem card_dis_foldPair_le (hv : 1 ≤ D.v) (f c : ↥D.pts → F) :
    ((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldPair hv f y ≠ D.foldPair hv c y).card
      ≤ ((univ : Finset ↥D.pts).filter fun i => f i ≠ c i).card := by
  classical
  set S : Finset ↥D.pts := (univ : Finset ↥D.pts).filter (fun i => f i ≠ c i) with hS
  set Bad : Finset ↥(D.powImage 2) :=
    (univ : Finset ↥(D.powImage 2)).filter
      (fun y => D.foldPair hv f y ≠ D.foldPair hv c y) with hBad
  have hfib : ∀ y ∈ Bad, 1 ≤ (S.filter fun i => D.sqPt hv i = y).card := by
    intro y hy
    rw [Nat.one_le_iff_ne_zero, ← Nat.pos_iff_ne_zero, Finset.card_pos]
    have hne : D.foldPair hv f y ≠ D.foldPair hv c y := (Finset.mem_filter.mp hy).2
    have hxsq : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
    have hsplit : ¬ (f (D.rep hv y) = c (D.rep hv y) ∧
        f (D.negPt hv (D.rep hv y)) = c (D.negPt hv (D.rep hv y))) :=
      fun h => hne ((D.foldPair_apply_eq_iff_fibre hv f c hxsq).mpr h)
    by_cases h1 : f (D.rep hv y) = c (D.rep hv y)
    · refine ⟨D.negPt hv (D.rep hv y), Finset.mem_filter.mpr ⟨?_, ?_⟩⟩
      · rw [hS]
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun h => hsplit ⟨h1, h⟩⟩
      · rw [D.sqPt_negPt hv]; exact Subtype.ext hxsq
    · refine ⟨D.rep hv y, Finset.mem_filter.mpr ⟨?_, ?_⟩⟩
      · rw [hS]; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h1⟩
      · exact Subtype.ext hxsq
  calc Bad.card = ∑ _y ∈ Bad, 1 := by simp
    _ ≤ ∑ y ∈ Bad, (S.filter fun i => D.sqPt hv i = y).card :=
        Finset.sum_le_sum hfib
    _ ≤ ∑ y ∈ (univ : Finset ↥(D.powImage 2)),
          (S.filter fun i => D.sqPt hv i = y).card :=
        Finset.sum_le_sum_of_subset (Finset.filter_subset _ _)
    _ = S.card :=
        (Finset.card_eq_sum_card_fiberwise (fun x _ => Finset.mem_univ _)).symm

/-- **The agreement form.**  With `Both(f,c) = {y : foldPair f y = foldPair c y}`,

```text
        agr(f, c)  ≤  n/2  +  |Both(f, c)| .
```

Equivalent to `card_dis_foldPair_le` through `agr + dis = n` at both levels and
`n = 2·(n/2)`; the `n/2` is the exact price of a fibre that agrees in only one
of its two places. -/
theorem card_agr_le_add_card_both (hv : 1 ≤ D.v) (f c : ↥D.pts → F) :
    ((univ : Finset ↥D.pts).filter fun i => f i = c i).card
      ≤ (D.powImage 2).card
        + ((univ : Finset ↥(D.powImage 2)).filter
            fun y => D.foldPair hv f y = D.foldPair hv c y).card := by
  classical
  have hdis := D.card_dis_foldPair_le hv f c
  have htop := Proxigap.card_ne_add_card_eq f c
  have hbot := Proxigap.card_ne_add_card_eq (D.foldPair hv f) (D.foldPair hv c)
  have hcT : Fintype.card ↥D.pts = D.pts.card := Fintype.card_coe _
  have hcB : Fintype.card ↥(D.powImage 2) = (D.powImage 2).card := Fintype.card_coe _
  have hn := D.card_pts_eq_two_mul hv
  omega

/-! ## 7. The radius: a factor 2, and no more -/

/-- **`Δ(foldPair f, foldPair c) ≤ 2·Δ(f, c)`.**  The disagreement count does
not grow (`card_dis_foldPair_le`) while the block length halves. -/
theorem relDist_foldPair_le (hv : 1 ≤ D.v) (f c : ↥D.pts → F) :
    Proxigap.relDist (D.foldPair hv f) (D.foldPair hv c)
      ≤ 2 * Proxigap.relDist f c := by
  classical
  have hcT : Fintype.card ↥D.pts = D.pts.card := Fintype.card_coe _
  have hcB : Fintype.card ↥(D.powImage 2) = (D.powImage 2).card := Fintype.card_coe _
  have hn := D.card_pts_eq_two_mul hv
  have hdis : (((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldPair hv f y ≠ D.foldPair hv c y).card : ℚ)
      ≤ (((univ : Finset ↥D.pts).filter fun i => f i ≠ c i).card : ℚ) := by
    exact_mod_cast D.card_dis_foldPair_le hv f c
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, hcT, hcB, hn]
  have hrw : (2 : ℚ) *
      ((((univ : Finset ↥D.pts).filter fun i => f i ≠ c i).card : ℚ)
        / ((2 * (D.powImage 2).card : ℕ) : ℚ))
      = (((univ : Finset ↥D.pts).filter fun i => f i ≠ c i).card : ℚ)
        / (((D.powImage 2).card : ℕ) : ℚ) := by
    push_cast
    rw [mul_div_assoc']
    exact mul_div_mul_left _ _ (by norm_num)
  rw [hrw]
  gcongr

/-! ## 8. Codewords split: `P = Pe(X²) + X·Po(X²)` -/

/-- **The fold of an evaluation word, read off the split.**  If `c(x) = Pe(x²) +
x·Po(x²)` pointwise, then `foldE c = Pe` and `foldO c = Po` on the folded
domain. -/
theorem foldE_foldO_of_eval (hv : 1 ≤ D.v) {Pe Po : Polynomial F} {c : ↥D.pts → F}
    (hc : ∀ x : ↥D.pts, c x = Pe.eval ((x : F) ^ 2) + (x : F) * Po.eval ((x : F) ^ 2)) :
    (∀ y : ↥(D.powImage 2), D.foldE hv c y = Pe.eval (y : F)) ∧
      (∀ y : ↥(D.powImage 2), D.foldO hv c y = Po.eval (y : F)) := by
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  have key : ∀ y : ↥(D.powImage 2),
      D.foldE hv c y = Pe.eval (y : F) ∧ D.foldO hv c y = Po.eval (y : F) := by
    intro y
    have hxsq : ((D.rep hv y : ↥D.pts) : F) ^ 2 = (y : F) := D.rep_sq hv y
    have hne : ((D.rep hv y : ↥D.pts) : F) ≠ 0 := D.ne_zero_of_mem (D.rep hv y).2
    have hcx : c (D.rep hv y)
        = Pe.eval (y : F) + ((D.rep hv y : ↥D.pts) : F) * Po.eval (y : F) := by
      rw [hc (D.rep hv y), hxsq]
    have hcnx : c (D.negPt hv (D.rep hv y))
        = Pe.eval (y : F) - ((D.rep hv y : ↥D.pts) : F) * Po.eval (y : F) := by
      rw [hc (D.negPt hv (D.rep hv y)), D.coe_negPt hv, neg_sq, hxsq]
      ring
    refine ⟨?_, ?_⟩
    · rw [D.foldE_eq hv c hxsq, hcx, hcnx]
      field_simp
      ring
    · rw [D.foldO_eq hv c hxsq, hcx, hcnx]
      field_simp
      ring
  exact ⟨fun y => (key y).1, fun y => (key y).2⟩

/-- **The split of a codeword.**  `c ∈ RS[F, μ_n, k]` with `k ≤ 2k'` gives
`Pe, Po` of degree `< k'` computing the two halves of the fold. -/
theorem exists_fold_split (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k')
    {c : ↥D.pts → F} (hc : c ∈ Proxigap.RSCode F D.pts k) :
    ∃ Pe Po : Polynomial F, Pe.degree < (k' : WithBot ℕ) ∧ Po.degree < (k' : WithBot ℕ) ∧
      (∀ y : ↥(D.powImage 2), D.foldE hv c y = Pe.eval (y : F)) ∧
      (∀ y : ↥(D.powImage 2), D.foldO hv c y = Po.eval (y : F)) := by
  obtain ⟨P, hdeg, hval⟩ := hc
  have hdeg' : P.degree < ((2 * k' : ℕ) : WithBot ℕ) :=
    lt_of_lt_of_le hdeg (by exact_mod_cast hk)
  obtain ⟨Pe, Po, hE, hO, hsplit⟩ := exists_evenOdd_split P k' hdeg'
  have hc' : ∀ x : ↥D.pts,
      c x = Pe.eval ((x : F) ^ 2) + (x : F) * Po.eval ((x : F) ^ 2) := by
    intro x; rw [hval x, hsplit]
  obtain ⟨hfE, hfO⟩ := D.foldE_foldO_of_eval hv hc'
  exact ⟨Pe, Po, hE, hO, hfE, hfO⟩

/-- The even half of the fold of a codeword is a codeword of the half-length,
half-degree code. -/
theorem foldE_mem_RSCode (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k')
    {c : ↥D.pts → F} (hc : c ∈ Proxigap.RSCode F D.pts k) :
    D.foldE hv c ∈ Proxigap.RSCode F (D.powImage 2) k' := by
  obtain ⟨Pe, Po, hE, -, hfE, -⟩ := D.exists_fold_split hv hk hc
  exact ⟨Pe, hE, hfE⟩

/-- The odd half likewise. -/
theorem foldO_mem_RSCode (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k')
    {c : ↥D.pts → F} (hc : c ∈ Proxigap.RSCode F D.pts k) :
    D.foldO hv c ∈ Proxigap.RSCode F (D.powImage 2) k' := by
  obtain ⟨Pe, Po, -, hO, -, hfO⟩ := D.exists_fold_split hv hk hc
  exact ⟨Po, hO, hfO⟩

/-- **Codewords fold to interleaved codewords.** -/
theorem foldPair_mem_interleave (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k')
    {c : ↥D.pts → F} (hc : c ∈ Proxigap.RSCode F D.pts k) :
    D.foldPair hv c ∈
      Proxigap.interleave (Proxigap.RSCode F (D.powImage 2) k') 2 := by
  intro j
  by_cases hj : j = 0
  · have hfun : (fun y => D.foldPair hv c y j) = D.foldE hv c :=
      funext fun y => by simp only [foldPair, if_pos hj]
    rw [hfun]
    exact D.foldE_mem_RSCode hv hk hc
  · have hfun : (fun y => D.foldPair hv c y j) = D.foldO hv c :=
      funext fun y => by simp only [foldPair, if_neg hj]
    rw [hfun]
    exact D.foldO_mem_RSCode hv hk hc

/-- **Surjectivity — folding *is* interleaving at `m = 2`.**  Every word of the
2-interleaved half code is the fold of a codeword, via `P = Pe(X²) + X·Po(X²)`.

This is the content of `FOLDING.NOT.INTERLEAVING` on this domain: the
degree-`2k'` code on `μ_n` and the 2-interleaving of the degree-`k'` code on
`μ_{n/2}` are the same code up to the position-wise linear isomorphism
`(a, b) ↦ ((a+b)/2, (a−b)/(2x))`. -/
theorem foldPair_surjOn (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k = 2 * k')
    {u : ↥(D.powImage 2) → Fin 2 → F}
    (hu : u ∈ Proxigap.interleave (Proxigap.RSCode F (D.powImage 2) k') 2) :
    ∃ c ∈ Proxigap.RSCode F D.pts k, D.foldPair hv c = u := by
  obtain ⟨Pe, hEdeg, hEval⟩ := hu 0
  obtain ⟨Po, hOdeg, hOval⟩ := hu 1
  obtain ⟨P, hPdeg, hPval⟩ := exists_evenOdd_join Pe Po k' hEdeg hOdeg
  refine ⟨fun x => P.eval (x : F), ⟨P, by rw [hk]; exact hPdeg, fun _ => rfl⟩, ?_⟩
  obtain ⟨hfE, hfO⟩ :=
    D.foldE_foldO_of_eval (c := fun x : ↥D.pts => P.eval (x : F)) hv
      (fun x => hPval (x : F))
  funext y j
  by_cases hj : j = 0
  · rw [hj]
    rw [D.foldPair_zero hv, hfE y, ← hEval y]
  · have hj1 : j = 1 := by
      rcases j with ⟨jv, hjv⟩
      interval_cases jv
      · exact absurd rfl hj
      · rfl
    rw [hj1, D.foldPair_one hv, hfO y, ← hOval y]

/-- **The projection is a bijection on codewords.**  Injective by
`fold_recover`, surjective by the reconstruction. -/
theorem foldPair_bijOn (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k = 2 * k') :
    Set.BijOn (D.foldPair hv) (Proxigap.RSCode F D.pts k)
      (Proxigap.interleave (Proxigap.RSCode F (D.powImage 2) k') 2) := by
  refine ⟨fun c hc => D.foldPair_mem_interleave hv (le_of_eq hk) hc,
    (D.foldPair_injective hv).injOn, fun u hu => ?_⟩
  obtain ⟨c, hc, hcu⟩ := D.foldPair_surjOn hv hk hu
  exact ⟨c, hc, hcu⟩

/-! ## 9. The projection theorem -/

section Lists

variable [Fintype F]

/-- **THE FOLD PROJECTION.**

```text
        |Λ(RS[F, μ_n, k], δ, f)|  ≤  |Λ((RS[F, μ_{n/2}, k'])^{≡2}, 2δ, foldPair f)|
```

for `k ≤ 2k'`.  The list embeds because `foldPair` is injective on words, and
the radius doubles because `card_dis_foldPair_le` keeps the disagreement count
while the block length halves.  The factor 2 is exactly what MCA would
remove. -/
theorem listSize_le_foldPair (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k') (δ : ℚ)
    (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f
      ≤ Proxigap.listSize
          (Proxigap.interleave (Proxigap.RSCode F (D.powImage 2) k') 2)
          (2 * δ) (D.foldPair hv f) := by
  classical
  refine Set.ncard_le_ncard_of_injOn (D.foldPair hv) ?_
    ((D.foldPair_injective hv).injOn) (Set.toFinite _)
  rintro c ⟨hcC, hcd⟩
  refine ⟨D.foldPair_mem_interleave hv hk hcC, ?_⟩
  refine le_trans (D.relDist_foldPair_le hv f c) ?_
  linarith

/-- **The budget form.**  A list bound for the 2-interleaved half code at radius
`2δ` on `μ_{n/2}` is a list bound for the base code at radius `δ` on `μ_n`. -/
theorem listSize_le_of_listBoundHoldsFor_fold (hv : 1 ≤ D.v) {k k' : ℕ} {δ ε : ℚ}
    (hk : k ≤ 2 * k')
    (H : ListBoundHoldsFor F (D.powImage 2) k' 2 (2 * δ) ε) (f : ↥D.pts → F) :
    (Proxigap.listSize (Proxigap.RSCode F D.pts k) δ f : ℚ)
      ≤ ε * (Fintype.card F : ℚ) := by
  refine le_trans ?_ (H (D.foldPair hv f))
  exact_mod_cast D.listSize_le_foldPair hv hk δ f

/-- **The induction step of the 2-adic route.**  Admissibility at level `n/2`
and radius `2δ` gives admissibility at level `n` and radius `δ`, for every
interleaving `m` — the last step through `Interleave`'s
`listBoundHoldsFor_interleave_of_base`, whose side condition `N(N−1) < |F|` is
the prize's own regime.

Contrapositively: a challenge violation at the top lifts to a violation at
radius `2δ` one rung down.  The factor 2 *is* the coupling term; removing it is
`MCA.LINEKERNEL.ONLY.ROUTE`. -/
theorem listBoundHoldsFor_fold (hv : 1 ≤ D.v) {k k' m : ℕ} {δ ε : ℚ}
    (hm : 0 < m) {N : ℕ} (hN : N * (N - 1) < Fintype.card F)
    (hNlow : (N : ℚ) - 1 ≤ ε * (Fintype.card F : ℚ))
    (hNbig : ε * (Fintype.card F : ℚ) < (N : ℚ))
    (hk : k ≤ 2 * k')
    (H : ListBoundHoldsFor F (D.powImage 2) k' 2 (2 * δ) ε) :
    ListBoundHoldsFor F D.pts k m δ ε :=
  listBoundHoldsFor_interleave_of_base hm hN hNlow hNbig
    (fun f => D.listSize_le_of_listBoundHoldsFor_fold hv hk H f)

end Lists

/-! ## 10. The γ-fold — the MCA hook -/

/-- **The γ-fold** `foldγ f = foldE f + γ·foldO f`: a *plain* word on the folded
domain.  At `γ = x` (a square root of the position) it is `f` itself
(`fold_recover`); at random `γ ∈ F` it is what a folding protocol actually
sends. -/
noncomputable def foldGamma (hv : 1 ≤ D.v) (γ : F) (f : ↥D.pts → F) :
    ↥(D.powImage 2) → F :=
  fun y => D.foldE hv f y + γ * D.foldO hv f y

/-- The γ-fold of a codeword is a codeword of the half code, for every `γ`. -/
theorem foldGamma_mem_RSCode (hv : 1 ≤ D.v) {k k' : ℕ} (hk : k ≤ 2 * k') (γ : F)
    {c : ↥D.pts → F} (hc : c ∈ Proxigap.RSCode F D.pts k) :
    D.foldGamma hv γ c ∈ Proxigap.RSCode F (D.powImage 2) k' := by
  obtain ⟨Pe, Po, hE, hO, hfE, hfO⟩ := D.exists_fold_split hv hk hc
  refine ⟨Pe + Polynomial.C γ * Po, ?_, fun y => ?_⟩
  · refine lt_of_le_of_lt (Polynomial.degree_add_le _ _) (max_lt hE ?_)
    rw [← Polynomial.smul_eq_C_mul]
    exact lt_of_le_of_lt (Polynomial.degree_smul_le _ _) hO
  · simp [foldGamma, hfE y, hfO y]

/-- The pointwise statement behind the γ-hook: agreement of the *pair* at `y`
forces agreement of every linear combination at `y`. -/
theorem foldGamma_apply_eq (hv : 1 ≤ D.v) (γ : F) (f c : ↥D.pts → F)
    {y : ↥(D.powImage 2)} (h : D.foldPair hv f y = D.foldPair hv c y) :
    D.foldGamma hv γ f y = D.foldGamma hv γ c y := by
  obtain ⟨h1, h2⟩ := (D.foldPair_apply_eq_iff hv f c y).mp h
  simp [foldGamma, h1, h2]

/-- **The easy half of the MCA hook.**  On `Both(f,c)` both components agree, so
*every* linear combination of them agrees:

```text
        ∀ γ,   agr(foldγ f, foldγ c)  ≥  |Both(f, c)| .
```

The converse — that proximity of `foldγ f` to `foldγ c` at a *random* `γ`
certifies a single large `Both` set — is mutual correlated agreement, and it is
not proved here because it is the open challenge
(`MCA.LINEKERNEL.ONLY.ROUTE`). -/
theorem card_both_le_card_agr_foldGamma (hv : 1 ≤ D.v) (γ : F) (f c : ↥D.pts → F) :
    ((univ : Finset ↥(D.powImage 2)).filter
        fun y => D.foldPair hv f y = D.foldPair hv c y).card
      ≤ ((univ : Finset ↥(D.powImage 2)).filter
          fun y => D.foldGamma hv γ f y = D.foldGamma hv γ c y).card := by
  classical
  refine Finset.card_le_card fun y hy => ?_
  obtain ⟨-, hy'⟩ := Finset.mem_filter.mp hy
  exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, D.foldGamma_apply_eq hv γ f c hy'⟩

end Smooth

end Proxigap.Domain
