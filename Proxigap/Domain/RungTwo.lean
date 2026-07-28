/-
# Proxigap.Domain.RungTwo — the rung-2 certificate checker

`ROUTES.md` §R2.9 specifies a decision procedure for rung 2 of the ST20 ladder:
search triples of pairwise-disjoint subsets `D₁, D₂, D₃ ⊆ μ_{n'}` for a nonzero
**syzygy**

```text
        σ_{D₁}·R₁  +  σ_{D₂}·R₂  +  σ_{D₃}·R₃  =  0 ,      deg Rᵢ < d ,
```

and report a violation if one is found.  `experiments/rung2_engine.py` does the
searching; **this module is the certificate checker**, turning a found syzygy
into a machine-checked rung-2 violation.  That is the operationally needed half:
the engine is a *refutation* engine (§R2.9, "the honest asymmetry"), so only the
backward direction is on the critical path, and `Descent.listSize_le_powDescend`
then lifts a violation from `μ_{n'}` to `μ_{2^20}` at exactly the same radius.

## The certificate (`Smooth.three_le_listSize_of_witness`)

From a `Rung2Witness` — pairwise-disjoint `Dᵢ ⊆ μ_{n'}` of size `j`, polynomials
`Rᵢ` of degree `< d` satisfying the syzygy with *some* `Rᵢ ≠ 0` — the module
produces a received word `f` and **three pairwise-distinct codewords** of
`RS[F, μ_{n'}, k]` each within relative distance `j/n'`, hence

```text
        3  ≤  |Λ(RS[F, μ_{n'}, k],  j/n',  f)| .
```

The construction is R2.9's, run backwards.  With `Rest = μ_{n'} ∖ (D₁⊔D₂⊔D₃)`
and `σ_R = σ_{Rest}`, put

```text
        P₁ = −σ_{D₂}·σ_R·R₂ ,      P₂ = σ_{D₁}·σ_R·R₁ ,      P₃ = 0 ,
```

so the differences are exactly R2.9's `Q`s — `P₁−P₂ = σ_R σ_{D₃} R₃` (this one
uses the syzygy), `P₂−P₃ = σ_R σ_{D₁} R₁`, `P₃−P₁ = σ_R σ_{D₂} R₂` — and each
`Qᵢⱼ` vanishes on `Dₖ ⊔ Rest`.  The received word is

```text
        f(x)  =  c₂(x)  if x ∈ D₁ ,      c₁(x)  otherwise,
```

whose agreement sets then contain the complements of `D₁`, `D₂`, `D₃`.

## Hypotheses that R2.9's prose leaves implicit

Four, all checkable by exact computation on a concrete witness, and all used:

| hypothesis | why |
|---|---|
| `hd : d + D.n ≤ 2*j + k` | this **is** `d ≤ 2j − (n'−k)` written without truncated subtraction; it is exactly what makes `deg Pᵢ < k` |
| `hdj : d ≤ j` | non-degeneracy needs `deg Rᵢ < deg σ_{Dⱼ} = j`.  At `ρ = 1/2` it follows from the line above *together with* `j ≤ n'−k`, but it is a **separate** condition in general and R2.9 does not state it |
| `h3j : 3*j ≤ D.n` | `Rest` must exist; `\|Rest\| = n' − 3j` is the excess `E` |
| `hkn : k ≤ D.n` | distinct *polynomials* must give distinct *words*: `deg (Pᵢ−Pⱼ) < k ≤ n'`, and a nonzero polynomial cannot vanish on all `n'` points |

A fifth, `0 < k`, was carried through a first draft and then **removed as
redundant**: `hd` and `h3j` give `d + n' ≤ 2j ≤ ⅔n'`, which with `n' = 2^v ≥ 1`
is already contradictory at `k = 0`.  So the certificate needs no separate
nondegeneracy assumption on the rate.

The general-`(n',k)` degree budget is `d ≤ 2j − (n'−k)`; R2.9 states the
`ρ = 1/2` instance `d < 2j − n'/2`, which is the same thing at `k = n'/2`.

## Non-degeneracy is automatic (`R_eq_zero_of_syzygy`, `all_ne_zero`)

R2.9's three-line lemma, and formalizing it made the proof *shorter* than the
gcd argument proposed there.  From `σ_{D₂}R₂ + σ_{D₃}R₃ = 0` with `D₂ ∩ D₃ = ∅`,
evaluate at each `a ∈ D₂`: `σ_{D₂}(a) = 0` while `σ_{D₃}(a) ≠ 0`, so `R₃(a) = 0`.
So `R₃` has `j` distinct roots while `deg R₃ < j`, hence `R₃ = 0` — **pure root
counting, no coprimality and no gcd**.  One vanishing `Rᵢ` therefore forces all
three, so `∃ i, Rᵢ ≠ 0` upgrades to `∀ i, Rᵢ ≠ 0` and the codewords are distinct.

## The excess, and why `j` is the last testable radius (`excess`)

`E = L·(n−k) − (L+1)·j` at `L = 2`.  `E > 0` is the overdetermined regime, where
a violation is a genuine arithmetic coincidence; `E ≤ 0` is underdetermined,
where solutions exist for *every* pattern by linear algebra alone and the test
carries no information.  At `ρ = 1/2` this is `E = n − 3j`
(`excess_two_of_half`), and the prize's rung-2 target `j = 349 525` has `E = 1`
while `j = 349 526` has `E = −2` (`excess_prize`, `excess_prize_succ`) — R2.9's
correction to R2.2, re-derived here rather than quoted.

## The forward direction — R2.9's completeness claim is IMPRECISE

R2.9 step 2 asserts that "minimal (hardest to satisfy ⇒ the only ones that can
violate) patterns have the `Dᵢ` pairwise disjoint", and the chain is billed as an
`⟺` at every step.  The disjointification is real, but it does **not** preserve
the cardinalities, and for the engine's *enumeration* that gap matters:

* Given a violating triple `(f, c₁, c₂, c₃)` with disagreement sets `Dᵢ` of size
  `≤ j`, the **private parts** `Aᵢ = Dᵢ ∖ (Dⱼ ∪ Dₖ)` are pairwise disjoint
  (`private_pairwise_disjoint`), and `Qᵢⱼ` vanishes on
  `μ_{n'} ∖ (Dᵢ ∪ Dⱼ) ⊇ Rest' ⊔ Aₖ`, so the syzygy does descend to them
  (`locator_dvd_of_forall_eval_eq_zero` is the divisibility step).
* But `|Aᵢ| = j` fails as soon as two `Dᵢ` overlap, and the three sizes need not
  even agree with each other.  Padding `Aᵢ` back up to `j` costs the *other* two
  coefficients a linear factor each, raising their degrees, so padding does not
  stay inside the degree budget in general.

So: **searching equal-size pairwise-disjoint triples is sound — every hit is a
real violation, by this module — but is not proved complete.**  A clean run over
equal-size disjoint patterns does not exclude violations with overlapping
disagreement sets.  Since §R2.9 already records that a clean run proves nothing
upward regardless, this does not reduce the engine's value; but the "`⟺` at every
step" billing should be downgraded to "`⟸` at every step, `⟹` only modulo
disjointification with unequal sizes". **[Feedback; the `⟸` chain is what is
formalized here.]**

corpus: `ROUTES.md` §R2.9.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Descent
import Proxigap.Locator

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The excess, and the over/underdetermined dichotomy -/

/-- **The parameter-counting excess** for `L+1` codewords at agreement `n − j`:

```text
        E  =  L·(n − k)  −  (L+1)·j .
```

`E > 0` is overdetermined (a violation is a coincidence); `E ≤ 0` is
underdetermined, where solutions exist for every pattern by linear algebra and
the rank test says nothing.  Stated over `ℤ` so no truncated subtraction can
hide a sign. -/
def excess (L n k j : ℕ) : ℤ := (L : ℤ) * ((n : ℤ) - (k : ℤ)) - ((L : ℤ) + 1) * (j : ℤ)

theorem excess_two (n k j : ℕ) :
    excess 2 n k j = 2 * ((n : ℤ) - (k : ℤ)) - 3 * (j : ℤ) := by
  simp only [excess]
  norm_num

/-- At rate `ρ = 1/2` the excess is `n − 3j` — R2.9's table column. -/
theorem excess_two_of_half {n k j : ℕ} (h : n = 2 * k) :
    excess 2 n k j = (n : ℤ) - 3 * (j : ℤ) := by
  rw [excess_two, h]
  push_cast
  ring

/-- **The dichotomy**, trivially: overdetermined means conditions outnumber
unknowns. -/
theorem excess_pos_iff (L n k j : ℕ) :
    0 < excess L n k j ↔ ((L : ℤ) + 1) * (j : ℤ) < (L : ℤ) * ((n : ℤ) - (k : ℤ)) := by
  rw [excess, sub_pos]

/-- The prize's rung-2 target `j = 349 525` has excess `1`. -/
theorem excess_prize : excess 2 (2 ^ 20) (2 ^ 19) 349525 = 1 := by
  rw [excess_two_of_half (by norm_num)]; norm_num

/-- One grid step higher the system is underdetermined — R2.9's correction to
R2.2, which had proposed `349 526`. -/
theorem excess_prize_succ : excess 2 (2 ^ 20) (2 ^ 19) 349526 = -2 := by
  rw [excess_two_of_half (by norm_num)]; norm_num

/-- The engine's scoped targets `n' ∈ {16, 32, 128, 256}`. -/
theorem excess_engine_targets :
    excess 2 16 8 5 = 1 ∧ excess 2 32 16 10 = 2 ∧
      excess 2 128 64 42 = 2 ∧ excess 2 256 128 85 = 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    · rw [excess_two_of_half (by norm_num)]; norm_num

/-! ## 2. Locator facts -/

section LocatorFacts

variable {F : Type*} [Field F] [DecidableEq F]

omit [DecidableEq F] in
/-- The locator is never zero (it is monic — `Dictionary.locator_monic`). -/
theorem locator_ne_zero (S : Finset F) : Proxigap.locator S ≠ 0 :=
  (locator_monic S).ne_zero

omit [DecidableEq F] in
theorem eval_locator_ne_zero {S : Finset F} {a : F} (ha : a ∉ S) :
    (Proxigap.locator S).eval a ≠ 0 := fun h =>
  ha ((Proxigap.locator_eval_eq_zero_iff S a).mp h)

/-- A polynomial of degree below `|S|` vanishing on all of `S` is zero. -/
theorem eq_zero_of_eval_eq_zero_on {S : Finset F} {P : Polynomial F}
    (hdeg : P.degree < (S.card : WithBot ℕ)) (h : ∀ a ∈ S, P.eval a = 0) : P = 0 := by
  classical
  by_contra hP
  have hnat : P.natDegree < S.card := (natDegree_lt_iff_degree_lt hP).mpr hdeg
  have hsub : S ⊆ P.roots.toFinset := by
    intro a ha
    simpa [Multiset.mem_toFinset, mem_roots, hP] using h a ha
  have h1 : S.card ≤ P.roots.toFinset.card := Finset.card_le_card hsub
  have h2 : P.roots.toFinset.card ≤ Multiset.card P.roots := P.roots.toFinset_card_le
  have h3 : Multiset.card P.roots ≤ P.natDegree := P.card_roots'
  omega

/-- **Vanishing ⟹ divisibility** — the step the forward direction needs. -/
theorem locator_dvd_of_forall_eval_eq_zero {S : Finset F} {P : Polynomial F}
    (h : ∀ a ∈ S, P.eval a = 0) : Proxigap.locator S ∣ P := by
  classical
  induction S using Finset.induction with
  | empty => simp [Proxigap.locator]
  | insert a S ha ih =>
      obtain ⟨Q, rfl⟩ := ih fun b hb => h b (Finset.mem_insert_of_mem hb)
      have hae : (Proxigap.locator S).eval a * Q.eval a = 0 := by
        have hz := h a (Finset.mem_insert_self a S)
        rwa [eval_mul] at hz
      have hQa : Q.eval a = 0 :=
        (mul_eq_zero.mp hae).resolve_left (eval_locator_ne_zero ha)
      obtain ⟨Q', rfl⟩ := dvd_iff_isRoot.mpr hQa
      refine ⟨Q', ?_⟩
      have hins : Proxigap.locator (insert a S)
          = (X - C a) * Proxigap.locator S := by
        simp [Proxigap.locator, Finset.prod_insert ha]
      rw [hins]
      ring

omit [Field F] in
/-- **The private parts of three sets are pairwise disjoint** — the true half of
R2.9's step 2.  What fails is that they keep their cardinality. -/
theorem private_pairwise_disjoint (A B C : Finset F) :
    Disjoint (A \ (B ∪ C)) (B \ (A ∪ C)) := by
  classical
  rw [Finset.disjoint_left]
  intro x hx hx'
  rw [Finset.mem_sdiff, Finset.mem_union] at hx hx'
  exact hx.2 (Or.inl hx'.1)

end LocatorFacts

/-! ## 3. The witness, and non-degeneracy -/

section Witness

variable {F : Type*} [Field F] [DecidableEq F]

/-- **A rung-2 syzygy witness** on the point set `P`, at message length `k`,
defect size `j`, degree budget `d`.  Every field is decidable by exact
computation on a concrete instance — that is what makes this a certificate
format rather than an existence statement. -/
structure Rung2Witness (P : Finset F) (k j d : ℕ) where
  /-- First defect set. -/
  D₁ : Finset F
  /-- Second defect set. -/
  D₂ : Finset F
  /-- Third defect set. -/
  D₃ : Finset F
  sub₁ : D₁ ⊆ P
  sub₂ : D₂ ⊆ P
  sub₃ : D₃ ⊆ P
  card₁ : D₁.card = j
  card₂ : D₂.card = j
  card₃ : D₃.card = j
  disj₁₂ : Disjoint D₁ D₂
  disj₁₃ : Disjoint D₁ D₃
  disj₂₃ : Disjoint D₂ D₃
  /-- First syzygy coefficient. -/
  R₁ : Polynomial F
  /-- Second syzygy coefficient. -/
  R₂ : Polynomial F
  /-- Third syzygy coefficient. -/
  R₃ : Polynomial F
  deg₁ : R₁.degree < (d : WithBot ℕ)
  deg₂ : R₂.degree < (d : WithBot ℕ)
  deg₃ : R₃.degree < (d : WithBot ℕ)
  /-- The syzygy. -/
  syzygy : Proxigap.locator D₁ * R₁ + Proxigap.locator D₂ * R₂
    + Proxigap.locator D₃ * R₃ = 0
  /-- Nontriviality: *one* nonzero coefficient suffices; `all_ne_zero` upgrades
  it to all three. -/
  nontrivial : R₁ ≠ 0 ∨ R₂ ≠ 0 ∨ R₃ ≠ 0

/-- **The non-degeneracy kernel, by root counting.**  If `σ_A·P + σ_B·Q = 0` with
`A, B` disjoint and `deg Q < |A|`, then `Q = 0`: evaluating at `a ∈ A` kills the
first term while `σ_B(a) ≠ 0`, so `Q` has `|A|` distinct roots.

This replaces R2.9's gcd argument (`σ_{D₂} ∣ R₃`, impossible by degree) with a
strictly shorter one needing no coprimality theory. -/
theorem R_eq_zero_of_syzygy {A B : Finset F} (hAB : Disjoint A B)
    {P Q : Polynomial F} (hdeg : Q.degree < (A.card : WithBot ℕ))
    (h : Proxigap.locator A * P + Proxigap.locator B * Q = 0) : Q = 0 := by
  refine eq_zero_of_eval_eq_zero_on hdeg fun a ha => ?_
  have hev : (Proxigap.locator A).eval a * P.eval a
      + (Proxigap.locator B).eval a * Q.eval a = 0 := by
    have hz := congrArg (fun p : Polynomial F => p.eval a) h
    simpa using hz
  rw [(Proxigap.locator_eval_eq_zero_iff A a).mpr ha, zero_mul, zero_add] at hev
  exact (mul_eq_zero.mp hev).resolve_left
    (eval_locator_ne_zero (Finset.disjoint_left.mp hAB ha))

variable {P : Finset F} {k j d : ℕ}

/-- **All three coefficients are nonzero** — R2.9's "non-degeneracy is
automatic".  One vanishing `Rᵢ` forces the other two. -/
theorem Rung2Witness.all_ne_zero (W : Rung2Witness P k j d) (hdj : d ≤ j) :
    W.R₁ ≠ 0 ∧ W.R₂ ≠ 0 ∧ W.R₃ ≠ 0 := by
  have hlift : ∀ R : Polynomial F, R.degree < (d : WithBot ℕ) →
      R.degree < ((j : ℕ) : WithBot ℕ) :=
    fun R h => lt_of_lt_of_le h (by exact_mod_cast hdj)
  have key₁ : W.R₁ = 0 → W.R₂ = 0 ∧ W.R₃ = 0 := by
    intro h1
    have hsy : Proxigap.locator W.D₂ * W.R₂ + Proxigap.locator W.D₃ * W.R₃ = 0 := by
      have hz := W.syzygy
      rw [h1, mul_zero, zero_add] at hz
      exact hz
    have h3 : W.R₃ = 0 :=
      R_eq_zero_of_syzygy W.disj₂₃ (by rw [W.card₂]; exact hlift _ W.deg₃) hsy
    refine ⟨?_, h3⟩
    rw [h3, mul_zero, add_zero] at hsy
    exact (mul_eq_zero.mp hsy).resolve_left (locator_ne_zero _)
  have key₂ : W.R₂ = 0 → W.R₁ = 0 ∧ W.R₃ = 0 := by
    intro h2
    have hsy : Proxigap.locator W.D₁ * W.R₁ + Proxigap.locator W.D₃ * W.R₃ = 0 := by
      have hz := W.syzygy
      rw [h2, mul_zero] at hz
      linear_combination hz
    have h3 : W.R₃ = 0 :=
      R_eq_zero_of_syzygy W.disj₁₃ (by rw [W.card₁]; exact hlift _ W.deg₃) hsy
    refine ⟨?_, h3⟩
    rw [h3, mul_zero, add_zero] at hsy
    exact (mul_eq_zero.mp hsy).resolve_left (locator_ne_zero _)
  have key₃ : W.R₃ = 0 → W.R₁ = 0 ∧ W.R₂ = 0 := by
    intro h3
    have hsy : Proxigap.locator W.D₁ * W.R₁ + Proxigap.locator W.D₂ * W.R₂ = 0 := by
      have hz := W.syzygy
      rw [h3, mul_zero, add_zero] at hz
      exact hz
    have h2 : W.R₂ = 0 :=
      R_eq_zero_of_syzygy W.disj₁₂ (by rw [W.card₁]; exact hlift _ W.deg₂) hsy
    refine ⟨?_, h2⟩
    rw [h2, mul_zero, add_zero] at hsy
    exact (mul_eq_zero.mp hsy).resolve_left (locator_ne_zero _)
  rcases W.nontrivial with h | h | h
  · exact ⟨h, fun h2 => h (key₂ h2).1, fun h3 => h (key₃ h3).1⟩
  · exact ⟨fun h1 => h (key₁ h1).1, h, fun h3 => h (key₃ h3).2⟩
  · exact ⟨fun h1 => h (key₁ h1).2, fun h2 => h (key₂ h2).2, h⟩

end Witness

/-! ## 4. The certificate: a witness *is* a rung-2 violation -/

section Certificate

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-- **THE CERTIFICATE.**

A `Rung2Witness` on `μ_{n'}` produces a received word carrying **three pairwise
distinct** codewords of `RS[F, μ_{n'}, k]` inside the ball of relative radius
`j/n'` — i.e. `3 ≤ |Λ(RS[F, μ_{n'}, k], j/n', f)|`, a rung-2 violation.

With `Descent.listSize_le_powDescend`, which preserves the radius *exactly*, a
violation at `μ_{n'}` lifts to `μ_{2^20}` over the same field.  That composition
is the engine's whole purpose. -/
theorem three_le_listSize_of_witness {k j d : ℕ} (W : Rung2Witness D.pts k j d)
    (hd : d + D.n ≤ 2 * j + k) (hdj : d ≤ j) (h3j : 3 * j ≤ D.n)
    (hkn : k ≤ D.n) :
    ∃ f : ↥D.pts → F,
      3 ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k) ((j : ℚ) / (D.n : ℚ)) f := by
  classical
  obtain ⟨hR₁, hR₂, hR₃⟩ := W.all_ne_zero hdj
  set Rest : Finset F := D.pts \ (W.D₁ ∪ W.D₂ ∪ W.D₃) with hRestDef
  set σR : Polynomial F := Proxigap.locator Rest with hσR
  -- cardinalities
  have hsubU : W.D₁ ∪ W.D₂ ∪ W.D₃ ⊆ D.pts := by
    intro x hx
    rcases Finset.mem_union.mp hx with hx' | hx'
    · rcases Finset.mem_union.mp hx' with h | h
      · exact W.sub₁ h
      · exact W.sub₂ h
    · exact W.sub₃ hx'
  have hunion : (W.D₁ ∪ W.D₂ ∪ W.D₃).card = 3 * j := by
    rw [Finset.card_union_of_disjoint (by
      rw [Finset.disjoint_union_left]; exact ⟨W.disj₁₃, W.disj₂₃⟩),
      Finset.card_union_of_disjoint W.disj₁₂, W.card₁, W.card₂, W.card₃]
    ring
  have hcardRest : Rest.card + 3 * j = D.n := by
    have h : Rest.card = D.pts.card - (W.D₁ ∪ W.D₂ ∪ W.D₃).card := by
      rw [hRestDef, Finset.card_sdiff, Finset.inter_eq_left.mpr hsubU]
    rw [h, hunion, D.card_pts]
    omega
  -- the three message polynomials
  set P₁ : Polynomial F := -(Proxigap.locator W.D₂ * σR * W.R₂) with hP₁
  set P₂ : Polynomial F := Proxigap.locator W.D₁ * σR * W.R₁ with hP₂
  -- the differences are R2.9's `Q`s
  have hQ₁₂ : P₁ - P₂ = σR * (Proxigap.locator W.D₃ * W.R₃) := by
    rw [hP₁, hP₂]
    linear_combination (-σR) * W.syzygy
  have hQ₂₃ : P₂ - 0 = σR * (Proxigap.locator W.D₁ * W.R₁) := by
    rw [hP₂]; ring
  have hQ₃₁ : (0 : Polynomial F) - P₁ = σR * (Proxigap.locator W.D₂ * W.R₂) := by
    rw [hP₁]; ring
  -- degree bounds
  have hdegP : ∀ (S : Finset F) (R : Polynomial F), S.card = j → R ≠ 0 →
      R.degree < (d : WithBot ℕ) → (Proxigap.locator S * σR * R).natDegree < k := by
    intro S R hS hR hRd
    have h1 : (Proxigap.locator S * σR * R).natDegree
        ≤ (Proxigap.locator S * σR).natDegree + R.natDegree := natDegree_mul_le
    have h2 : (Proxigap.locator S * σR).natDegree
        ≤ (Proxigap.locator S).natDegree + σR.natDegree := natDegree_mul_le
    have h4 : (Proxigap.locator S).natDegree = j := by rw [natDegree_locator, hS]
    have h5 : σR.natDegree = Rest.card := by rw [hσR, natDegree_locator]
    have h3 : R.natDegree < d := (natDegree_lt_iff_degree_lt hR).mpr hRd
    omega
  have hdeg₁ : P₁.natDegree < k := by
    rw [hP₁, natDegree_neg]; exact hdegP _ _ W.card₂ hR₂ W.deg₂
  have hdeg₂ : P₂.natDegree < k := hdegP _ _ W.card₁ hR₁ W.deg₁
  -- the codewords
  set c₁ : ↥D.pts → F := fun x => P₁.eval (x : F) with hc₁
  set c₂ : ↥D.pts → F := fun x => P₂.eval (x : F) with hc₂
  set c₃ : ↥D.pts → F := fun _ => (0 : F) with hc₃
  have hmemRS : ∀ Q : Polynomial F, Q.natDegree < k →
      (fun x : ↥D.pts => Q.eval (x : F)) ∈ Proxigap.RSCode F D.pts k :=
    fun Q hQ => ⟨Q, lt_of_le_of_lt degree_le_natDegree (by exact_mod_cast hQ), fun _ => rfl⟩
  have hm₁ : c₁ ∈ Proxigap.RSCode F D.pts k := hmemRS _ hdeg₁
  have hm₂ : c₂ ∈ Proxigap.RSCode F D.pts k := hmemRS _ hdeg₂
  have hm₃ : c₃ ∈ Proxigap.RSCode F D.pts k := by
    refine ⟨0, ?_, fun _ => by simp [hc₃]⟩
    rw [Polynomial.degree_zero]; exact WithBot.bot_lt_coe k
  -- vanishing of the differences
  have hvan : ∀ (S : Finset F) (T : Polynomial F) (a : F), a ∈ Rest ∨ a ∈ S →
      (σR * (Proxigap.locator S * T)).eval a = 0 := by
    intro S T a ha
    rcases ha with h | h
    · rw [eval_mul, hσR, (Proxigap.locator_eval_eq_zero_iff Rest a).mpr h, zero_mul]
    · rw [eval_mul, eval_mul, (Proxigap.locator_eval_eq_zero_iff S a).mpr h,
        zero_mul, mul_zero]
  have hmemRest : ∀ x : ↥D.pts, (x : F) ∉ W.D₁ → (x : F) ∉ W.D₂ → (x : F) ∉ W.D₃ →
      (x : F) ∈ Rest := by
    intro x h1 h2 h3
    refine Finset.mem_sdiff.mpr ⟨x.2, ?_⟩
    simp only [Finset.mem_union, not_or]
    exact ⟨⟨h1, h2⟩, h3⟩
  have heq₁₂ : ∀ x : ↥D.pts, (x : F) ∉ W.D₁ → (x : F) ∉ W.D₂ → c₁ x = c₂ x := by
    intro x h1 h2
    have hz : (P₁ - P₂).eval (x : F) = 0 := by
      rw [hQ₁₂]
      by_cases h3 : (x : F) ∈ W.D₃
      · exact hvan _ _ _ (Or.inr h3)
      · exact hvan _ _ _ (Or.inl (hmemRest x h1 h2 h3))
    rw [eval_sub, sub_eq_zero] at hz
    exact hz
  have heq₂₃ : ∀ x : ↥D.pts, (x : F) ∉ W.D₂ → (x : F) ∉ W.D₃ → c₂ x = c₃ x := by
    intro x h2 h3
    have hz : (P₂ - 0).eval (x : F) = 0 := by
      rw [hQ₂₃]
      by_cases h1 : (x : F) ∈ W.D₁
      · exact hvan _ _ _ (Or.inr h1)
      · exact hvan _ _ _ (Or.inl (hmemRest x h1 h2 h3))
    rw [eval_sub, sub_eq_zero] at hz
    simpa [hc₁, hc₂, hc₃] using hz
  have heq₃₁ : ∀ x : ↥D.pts, (x : F) ∉ W.D₃ → (x : F) ∉ W.D₁ → c₃ x = c₁ x := by
    intro x h3 h1
    have hz : ((0 : Polynomial F) - P₁).eval (x : F) = 0 := by
      rw [hQ₃₁]
      by_cases h2 : (x : F) ∈ W.D₂
      · exact hvan _ _ _ (Or.inr h2)
      · exact hvan _ _ _ (Or.inl (hmemRest x h1 h2 h3))
    rw [eval_sub, sub_eq_zero] at hz
    simpa [hc₁, hc₃] using hz
  -- the received word
  set f : ↥D.pts → F := fun x => if (x : F) ∈ W.D₁ then c₂ x else c₁ x with hf
  have hf₁ : ∀ x : ↥D.pts, (x : F) ∉ W.D₁ → f x = c₁ x := by
    intro x hx; rw [hf]; simp [hx]
  have hf₂ : ∀ x : ↥D.pts, (x : F) ∉ W.D₂ → f x = c₂ x := by
    intro x hx
    by_cases h1 : (x : F) ∈ W.D₁
    · rw [hf]; simp [h1]
    · rw [hf₁ x h1]; exact heq₁₂ x h1 hx
  have hf₃ : ∀ x : ↥D.pts, (x : F) ∉ W.D₃ → f x = c₃ x := by
    intro x hx
    by_cases h1 : (x : F) ∈ W.D₁
    · have h2 : (x : F) ∉ W.D₂ := Finset.disjoint_left.mp W.disj₁₂ h1
      rw [hf]; simp only [if_pos h1]; exact heq₂₃ x h2 hx
    · rw [hf₁ x h1]; exact (heq₃₁ x hx h1).symm
  -- radii
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, D.card_pts]
  have hnpos : 0 < D.n := D.n_pos
  have hjn : j ≤ D.n := by omega
  have hn0 : (D.n : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hnpos.ne'
  have hkey : (1 - (j : ℚ) / (D.n : ℚ)) * (D.n : ℚ) = (D.n : ℚ) - (j : ℚ) := by
    field_simp
  have hdist : ∀ (S : Finset F) (c : ↥D.pts → F), S ⊆ D.pts → S.card = j →
      (∀ x : ↥D.pts, (x : F) ∉ S → f x = c x) →
      Proxigap.relDist f c ≤ (j : ℚ) / (D.n : ℚ) := by
    intro S c hS hScard hagr
    have hfil : D.pts.filter (fun a => a ∉ S) = D.pts \ S := by
      rw [Finset.sdiff_eq_filter]
    have hcardS : ((univ : Finset ↥D.pts).filter fun x : ↥D.pts => (x : F) ∉ S).card
        = D.n - j := by
      rw [Proxigap.Domain.card_filter_coe D.pts (fun a => a ∉ S), hfil,
        Finset.card_sdiff, Finset.inter_eq_left.mpr hS, hScard, D.card_pts]
    refine Proxigap.relDist_le_of_eqOn
      (S := (univ : Finset ↥D.pts).filter fun x : ↥D.pts => (x : F) ∉ S)
      (by positivity) ?_ (fun x hx => hagr x (Finset.mem_filter.mp hx).2)
    rw [hcardι, hcardS, Nat.cast_sub hjn, hkey]
  have hd₁ := hdist W.D₁ c₁ W.sub₁ W.card₁ hf₁
  have hd₂ := hdist W.D₂ c₂ W.sub₂ W.card₂ hf₂
  have hd₃ := hdist W.D₃ c₃ W.sub₃ W.card₃ hf₃
  -- distinctness
  have hdistinct : ∀ (Q : Polynomial F), Q ≠ 0 → Q.natDegree < k →
      ∃ x : ↥D.pts, Q.eval (x : F) ≠ 0 := by
    intro Q hQ hQd
    by_contra hcon
    have hcon' : ∀ x : ↥D.pts, Q.eval (x : F) = 0 := by
      intro x
      by_contra hx
      exact hcon ⟨x, hx⟩
    refine hQ (eq_zero_of_eval_eq_zero_on (S := D.pts) ?_ ?_)
    · rw [D.card_pts]
      exact lt_of_le_of_lt degree_le_natDegree (by exact_mod_cast (by omega : Q.natDegree < D.n))
    · intro a ha; exact hcon' ⟨a, ha⟩
  have hne₁₂ : c₁ ≠ c₂ := by
    intro hcon
    have hQne : P₁ - P₂ ≠ 0 := by
      rw [hQ₁₂]
      exact mul_ne_zero (locator_ne_zero _) (mul_ne_zero (locator_ne_zero _) hR₃)
    obtain ⟨x, hx⟩ := hdistinct _ hQne
      (lt_of_le_of_lt (natDegree_sub_le _ _) (by omega))
    exact hx (by rw [eval_sub, sub_eq_zero]; exact congrFun hcon x)
  have hne₂₃ : c₂ ≠ c₃ := by
    intro hcon
    have hQne : P₂ ≠ 0 := by
      have := hQ₂₃; rw [sub_zero] at this
      rw [this]
      exact mul_ne_zero (locator_ne_zero _) (mul_ne_zero (locator_ne_zero _) hR₁)
    obtain ⟨x, hx⟩ := hdistinct _ hQne hdeg₂
    exact hx (by simpa [hc₂, hc₃] using congrFun hcon x)
  have hne₁₃ : c₁ ≠ c₃ := by
    intro hcon
    have hQne : P₁ ≠ 0 := by
      have hz := hQ₃₁; rw [zero_sub] at hz
      intro h0
      rw [h0, neg_zero] at hz
      exact (mul_ne_zero (locator_ne_zero _) (mul_ne_zero (locator_ne_zero _) hR₂)) hz.symm
    obtain ⟨x, hx⟩ := hdistinct _ hQne hdeg₁
    exact hx (by simpa [hc₁, hc₃] using congrFun hcon x)
  -- assemble
  refine ⟨f, ?_⟩
  have hcard3 : ({c₁, c₂, c₃} : Finset (↥D.pts → F)).card = 3 := by
    rw [Finset.card_insert_of_notMem (by simp [hne₁₂, hne₁₃]),
      Finset.card_insert_of_notMem (by simp [hne₂₃]), Finset.card_singleton]
  have hsub : (({c₁, c₂, c₃} : Finset (↥D.pts → F)) : Set (↥D.pts → F))
      ⊆ {c | c ∈ Proxigap.RSCode F D.pts k ∧
          Proxigap.relDist f c ≤ (j : ℚ) / (D.n : ℚ)} := by
    intro c hc
    simp only [Finset.coe_insert, Set.mem_insert_iff, Finset.coe_singleton,
      Set.mem_singleton_iff] at hc
    rcases hc with rfl | rfl | rfl
    · exact ⟨hm₁, hd₁⟩
    · exact ⟨hm₂, hd₂⟩
    · exact ⟨hm₃, hd₃⟩
  calc (3 : ℕ) = ({c₁, c₂, c₃} : Finset (↥D.pts → F)).card := hcard3.symm
    _ = ((({c₁, c₂, c₃} : Finset (↥D.pts → F)) : Set (↥D.pts → F))).ncard :=
        (Set.ncard_coe_finset _).symm
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

end Smooth

end Certificate

/-! ## 5. The certificate interface

How a concrete witness produced by `experiments/rung2_engine.py` is fed in: build
the `Rung2Witness` from the engine's output (three `Finset F`s and three
`Polynomial F`s, with the six structural facts and the syzygy discharged by
`decide`/`norm_num`/`ring` on the concrete data), check the four numeric
side conditions, and apply the certificate.  No concrete computation is done
here — this is the shape of the call. -/

section Interface

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The engine's parameter sets pass the four numeric checks.**  At
`(n', k, j, d)` the budget is `d = 2j − (n'−k)`; for `n' = 16` that is `d = 2`
and for `n' = 128` it is `d = 20` — R2.9's `deg R <` column, and `3d` is its
`unknowns` column (`60 = 3·20`).  Both instances make `hd` an equality, which is
what `E > 0` being small means. -/
theorem rung2_params_ok :
    (2 + 16 ≤ 2 * 5 + 8 ∧ 2 ≤ 5 ∧ 3 * 5 ≤ 16 ∧ 8 ≤ 16) ∧
      (20 + 128 ≤ 2 * 42 + 64 ∧ 20 ≤ 42 ∧ 3 * 42 ≤ 128 ∧ 64 ≤ 128) := by
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- **The interface**, as a statement: any witness at parameters passing the four
numeric checks refutes rung 2 at `(n', k, j)`.  A concrete engine hit is exactly
an inhabitant of `Rung2Witness D.pts k j d`. -/
theorem rung2_refuted_of_witness (D : Smooth F) {k j d : ℕ}
    (hd : d + D.n ≤ 2 * j + k) (hdj : d ≤ j) (h3j : 3 * j ≤ D.n)
    (hkn : k ≤ D.n) (W : Rung2Witness D.pts k j d) :
    ¬ (∀ f : ↥D.pts → F,
        Proxigap.listSize (Proxigap.RSCode F D.pts k) ((j : ℚ) / (D.n : ℚ)) f ≤ 2) := by
  intro hcon
  obtain ⟨f, hf⟩ := D.three_le_listSize_of_witness W hd hdj h3j hkn
  exact absurd (hcon f) (by omega)

end Interface

end Proxigap.Domain
