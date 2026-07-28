/-
# Proxigap.Domain.Defect — defect rigidity, and it holds on the prize field

**The half of the `u_min` no-go that survives in characteristic `p`.**

`ROUTES.md` §R5's master lemma.  Two sets with the same degree-`q` syndrome
cannot differ in few places:

> **Defect rigidity.**  Let `char F = 0` or `char F > q`.  If `M`, `M'` are
> equinumerous finite subsets of `F` with `E_q(M) = E_q(M')` and
> `|M ∖ M'| ≤ q`, then `M = M'`.

Equivalently (`card_sdiff_add_card_sdiff_ge`): **distinct members of a syndrome
fibre satisfy `|M △ M'| ≥ 2q + 2`.**  The fibre is a constant-weight code of
minimum distance `2q + 2`; the tail of a fibre member carries no entropy at all.

## Why this one is different from everything else in the directory

Two contrasts are the point of putting it in its own file.

**Against `Elimination.Ew_inj_of_card_le`.**  That lemma needs *both* sets to
be small (`|U| ≤ w`).  Here `M` and `M'` may be as large as one likes — at prize
parameters they are the `2^19 − q` point fibre members themselves — and only
the **defect** `|M ∖ M'|` is constrained.  That is what makes it usable as a
statement about the fibre rather than about its seed.

**Against `Crystal` (`ROUTES.md` §C1).**  `Crystal.pte_eq_biUnion_block` proves
far more — `A` and `B` are unions of `μ_E`-cosets — but it needs `CharZero`,
and §C2 measures why that does not transfer: killing `F(ζ_ℂ)` mod `p` would need
`p > (2t)^{2^19} ≈ 2^{7 340 032}`.  **Defect rigidity does transfer**, because
its only arithmetic input is the invertibility of `1, …, q`, and at prize
parameters `q = 4096` against `p ≳ 2^128` that is free with ~116 bits of margin
(`charCond_of_charP`).  So the two modules bracket the truth on the prize field:
the fibre's minimum distance is known there; its coset structure is not.

## Provenance of the proof

Nothing new is proved about Newton's identities here.  The Newton inversion is
already in the repository — `Proxigap.psum_determines_multiset`
(`PowerSumRigidity.lean`) feeding `Domain.IsPTE.card_ge` (`PTE.lean`, the floor
`a ≥ w + 1`).  Combined with `Domain.Ew_eq_iff_isPTE` (a syndrome collision *is*
a PTE pair on the symmetric difference), defect rigidity is that floor read
contrapositively.  What this module contributes is the **defect packaging** and
the two things it needs to be applied on the prize field:

| name | content |
|---|---|
| `charCond_of_charP` | the Newton hypothesis from `CharP F p` with `q < p` — for *any* field of characteristic `p`, not just `ZMod p` |
| `eq_of_card_sdiff_le` | the master lemma |
| `card_sdiff_add_card_sdiff_ge` | `\|M △ M'\| ≥ 2q + 2` |
| `Smooth.fibre_min_dist` | the same, on `Smooth.fibre` |
| `eq_of_card_sdiff_le_of_charP` | the whole statement with the characteristic hypothesis discharged |

`Bridge.charCond_zmod` discharges the Newton hypothesis only for `ZMod p`; the
prize field is an abstract field of characteristic `p` (and, at
`|F| = 2^256`, not a prime field at all), so `charCond_of_charP` is the form
that actually applies.  It supersedes `charCond_zmod` — that lemma is the
`F = ZMod p` case.

## What this does **not** give

Only the *distance*.  It says nothing about how many fibre members there are:
a constant-weight code of minimum distance `2q+2` on `n` points can still be
enormous, and bounding the count is `Λ_max` itself.  `ROUTES.md` §R5's class
theorem — inside `𝔊_E`, the fibre count is exactly `C(n/E − 1, n/(2E))` — is the
counting half and is **not** formalized here: it needs the `𝔊_E` class (agreement
sets differing by unions of full `μ_E`-cosets off one fixed broken coset) as new
`Smooth`-level data, which is a module of its own rather than a corollary of
this one.

corpus: `UMIN.NOGO.COSET.CLASS`, `PTE.TWOPOWER.RIGIDITY`; `ROUTES.md` §R5.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.PTE
import Proxigap.Domain.Bridge

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. The Newton hypothesis on a field of characteristic `p`

`Bridge.charCond_zmod` covers `ZMod p`.  The prize field is an abstract field of
characteristic `p` — at `|F| = 2^256` not even a prime field — so the hypothesis
has to be discharged from `CharP` alone. -/

omit [DecidableEq F] in
/-- **The Newton hypothesis holds in characteristic `p` for every `w < p`**, in
any field (indeed any `AddGroupWithOne` that is a `CharP`), not merely in
`ZMod p`.  This generalizes `Bridge.charCond_zmod`, which is the `F = ZMod p`
case, and it is the form that applies to the prize field.

At prize parameters — gain `q = 4096`, characteristic `p ≳ 2^128` — the
hypothesis `w < p` has about `116` bits of margin, so every theorem below is
unconditionally available there. -/
theorem charCond_of_charP {p w : ℕ} [CharP F p] (hw : w < p) :
    ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0 := by
  intro k hk1 hkw hcon
  have hdvd : p ∣ k := (CharP.cast_eq_zero_iff F p k).mp hcon
  have hle : p ≤ k := Nat.le_of_dvd (by omega) hdvd
  omega

/-! ## 2. Defect rigidity -/

/-- **DEFECT RIGIDITY.**

Two equinumerous sets with the same degree-`q` syndrome and defect `|M ∖ M'| ≤ q`
are equal.

The size of `M` itself is unconstrained — this is the difference from
`Elimination.Ew_inj_of_card_le`, which needs the sets themselves to be small.
The proof is the PTE floor read contrapositively: the collision makes
`(M ∖ M', M' ∖ M)` a PTE pair of degree `q` (`Ew_eq_iff_isPTE`), and a nonempty
such pair has half-size at least `q + 1` (`IsPTE.card_ge`, Newton). -/
theorem eq_of_card_sdiff_le {q : ℕ} {M M' : Finset F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hcard : M.card = M'.card)
    (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hdef : (M \ M').card ≤ q) : M = M' := by
  classical
  have hpte : IsPTE q (M \ M') (M' \ M) := (Ew_eq_iff_isPTE hcard).mp hEw
  have hempty : M \ M' = ∅ := by
    by_contra hne
    have hfloor := hpte.card_ge hchar (Finset.nonempty_of_ne_empty hne)
    omega
  have hempty' : M' \ M = ∅ := by
    have hc := hpte.card_eq
    rw [hempty, Finset.card_empty] at hc
    exact Finset.card_eq_zero.mp hc.symm
  exact Finset.Subset.antisymm (Finset.sdiff_eq_empty_iff_subset.mp hempty)
    (Finset.sdiff_eq_empty_iff_subset.mp hempty')

/-- **The minimum-distance form**: distinct colliding sets differ in at least
`2q + 2` places.  `(M ∖ M').card + (M' ∖ M).card` is `|M △ M'|`, the Hamming
distance of the indicator vectors. -/
theorem card_sdiff_add_card_sdiff_ge {q : ℕ} {M M' : Finset F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hcard : M.card = M'.card)
    (hEw : Rigidity.Ew q M = Rigidity.Ew q M') (hne : M ≠ M') :
    2 * q + 2 ≤ (M \ M').card + (M' \ M).card := by
  classical
  have hpte : IsPTE q (M \ M') (M' \ M) := (Ew_eq_iff_isPTE hcard).mp hEw
  have hnonempty : (M \ M').Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    intro h
    exact hne (eq_of_card_sdiff_le hchar hcard hEw (by rw [h]; simp))
  have hfloor := hpte.card_ge hchar hnonempty
  have hc := hpte.card_eq
  omega

omit [Field F] in
/-- The defect in terms of the intersection: `|M ∖ M'| = |M| − |M ∩ M'|`. -/
theorem card_sdiff_eq_sub_card_inter (M M' : Finset F) :
    (M \ M').card = M.card - (M ∩ M').card := by
  classical
  rw [Finset.card_sdiff, Finset.inter_comm]

/-- **The overlap form.**  Two distinct colliding sets of common size `m` share
at most `m − (q+1)` points: `|M ∩ M'| + q + 1 ≤ m`.  "The tail carries no
entropy" — knowing `m − q` of the points of a fibre member pins it. -/
theorem card_inter_add_le {q m : ℕ} {M M' : Finset F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hM : M.card = m) (hM' : M'.card = m)
    (hEw : Rigidity.Ew q M = Rigidity.Ew q M') (hne : M ≠ M') :
    (M ∩ M').card + (q + 1) ≤ m := by
  classical
  have hpte : IsPTE q (M \ M') (M' \ M) := (Ew_eq_iff_isPTE (hM.trans hM'.symm)).mp hEw
  have hnonempty : (M \ M').Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    intro h
    exact hne (eq_of_card_sdiff_le hchar (hM.trans hM'.symm) hEw (by rw [h]; simp))
  have hfloor := hpte.card_ge hchar hnonempty
  have hsub : (M ∩ M').card ≤ M.card := Finset.card_le_card Finset.inter_subset_left
  have hdef := card_sdiff_eq_sub_card_inter M M'
  omega

/-- The contrapositive, in the form the fibre argument uses: a large overlap
forces equality. -/
theorem eq_of_card_inter_ge {q m : ℕ} {M M' : Finset F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hM : M.card = m) (hM' : M'.card = m)
    (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hov : m ≤ (M ∩ M').card + q) : M = M' := by
  by_contra hne
  have := card_inter_add_le hchar hM hM' hEw hne
  omega

/-! ## 3. The syndrome fibre is a code of minimum distance `2q + 2` -/

namespace Smooth

variable (D : Smooth F)

/-- Defect rigidity on the fibre: two members differing in at most `q` places
are equal. -/
theorem eq_of_mem_fibre_of_card_sdiff_le {m q : ℕ} {z : Fin q → F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0) {M M' : Finset F}
    (hM : M ∈ D.fibre m q z) (hM' : M' ∈ D.fibre m q z)
    (hdef : (M \ M').card ≤ q) : M = M' := by
  obtain ⟨⟨-, hcM⟩, hzM⟩ := D.mem_fibre.mp hM
  obtain ⟨⟨-, hcM'⟩, hzM'⟩ := D.mem_fibre.mp hM'
  exact eq_of_card_sdiff_le hchar (hcM.trans hcM'.symm) (hzM.trans hzM'.symm) hdef

/-- **THE FIBRE IS A CONSTANT-WEIGHT CODE OF MINIMUM DISTANCE `2q + 2`.**

Distinct members of one syndrome fibre are `≥ 2q + 2` apart in the symmetric
difference.  This holds on the prize field (`charCond_of_charP`), unlike the
coset-union structure of `Crystal`. -/
theorem fibre_min_dist {m q : ℕ} {z : Fin q → F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0) {M M' : Finset F}
    (hM : M ∈ D.fibre m q z) (hM' : M' ∈ D.fibre m q z) (hne : M ≠ M') :
    2 * q + 2 ≤ (M \ M').card + (M' \ M).card := by
  obtain ⟨⟨-, hcM⟩, hzM⟩ := D.mem_fibre.mp hM
  obtain ⟨⟨-, hcM'⟩, hzM'⟩ := D.mem_fibre.mp hM'
  exact card_sdiff_add_card_sdiff_ge hchar (hcM.trans hcM'.symm) (hzM.trans hzM'.symm) hne

/-- The overlap form on the fibre: distinct members share at most `m − (q+1)`
points. -/
theorem card_inter_add_le_of_mem_fibre {m q : ℕ} {z : Fin q → F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0) {M M' : Finset F}
    (hM : M ∈ D.fibre m q z) (hM' : M' ∈ D.fibre m q z) (hne : M ≠ M') :
    (M ∩ M').card + (q + 1) ≤ m := by
  obtain ⟨⟨-, hcM⟩, hzM⟩ := D.mem_fibre.mp hM
  obtain ⟨⟨-, hcM'⟩, hzM'⟩ := D.mem_fibre.mp hM'
  exact card_inter_add_le hchar hcM hcM' (hzM.trans hzM'.symm) hne

end Smooth

/-! ## 4. On the prize field

The characteristic hypothesis discharged.  These are the statements that hold
verbatim at the prize parameters: `q = 4096`, `p ≳ 2^128`. -/

section PrizeField

variable {p : ℕ} [CharP F p]

/-- **Defect rigidity in characteristic `p > q`**, with the Newton hypothesis
discharged — the form that applies to the prize field. -/
theorem eq_of_card_sdiff_le_of_charP {q : ℕ} (hq : q < p) {M M' : Finset F}
    (hcard : M.card = M'.card) (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hdef : (M \ M').card ≤ q) : M = M' :=
  eq_of_card_sdiff_le (charCond_of_charP hq) hcard hEw hdef

/-- **Minimum distance `2q + 2` in characteristic `p > q`.** -/
theorem card_sdiff_add_card_sdiff_ge_of_charP {q : ℕ} (hq : q < p) {M M' : Finset F}
    (hcard : M.card = M'.card) (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hne : M ≠ M') : 2 * q + 2 ≤ (M \ M').card + (M' \ M).card :=
  card_sdiff_add_card_sdiff_ge (charCond_of_charP hq) hcard hEw hne

/-- The fibre form in characteristic `p > q`: on the prize field, a degree-`q`
syndrome fibre of a smooth domain is a constant-weight code of minimum distance
`2q + 2`. -/
theorem Smooth.fibre_min_dist_of_charP (D : Smooth F) {m q : ℕ} {z : Fin q → F}
    (hq : q < p) {M M' : Finset F} (hM : M ∈ D.fibre m q z) (hM' : M' ∈ D.fibre m q z)
    (hne : M ≠ M') : 2 * q + 2 ≤ (M \ M').card + (M' \ M).card :=
  D.fibre_min_dist (charCond_of_charP hq) hM hM' hne

end PrizeField

/-! ## 5. Characteristic zero

For completeness, the other half of the headline hypothesis "`char F = 0` or
`char F > q`".  In characteristic zero the Newton condition is free at every `q`
(`Bridge.charCond_of_charZero`), so the statement holds unconditionally — but
note that in this regime `Crystal` proves strictly more. -/

section CharZeroField

variable [CharZero F]

/-- Defect rigidity in characteristic zero, with the Newton hypothesis
discharged.  `Crystal.pte_eq_biUnion_block` supersedes this here; the point of
the module is the characteristic-`p` case, which `Crystal` cannot reach. -/
theorem eq_of_card_sdiff_le_of_charZero {q : ℕ} {M M' : Finset F}
    (hcard : M.card = M'.card) (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hdef : (M \ M').card ≤ q) : M = M' :=
  eq_of_card_sdiff_le (charCond_of_charZero F q) hcard hEw hdef

/-- Minimum distance `2q + 2` in characteristic zero. -/
theorem card_sdiff_add_card_sdiff_ge_of_charZero {q : ℕ} {M M' : Finset F}
    (hcard : M.card = M'.card) (hEw : Rigidity.Ew q M = Rigidity.Ew q M')
    (hne : M ≠ M') : 2 * q + 2 ≤ (M \ M').card + (M' \ M).card :=
  card_sdiff_add_card_sdiff_ge (charCond_of_charZero F q) hcard hEw hne

end CharZeroField

end Proxigap.Domain
