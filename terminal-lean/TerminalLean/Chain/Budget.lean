/-
# TerminalLean.Chain.Budget — the image-level budget, for binomial lines

**What this file says, in plain mathematics.**  CHAIN C7's family-level budget
was amended in round R435: B44's reflection stratum contributes `≈ log₂(n/4)`
bits of excess against `A − X ≈ 2.85` bits of headroom, so *the family budget is
true but insufficient*, and the operative statement is at **image** level.  The
file currently carries that replacement only in prose.  This module writes it
down.

The definitions are not a new choice — they are forced by A7 (`Bad = im cert`)
and B6 (what `cert` is at rung 2):

```text
    familyAt D m j  := { T ⊆ 𝒟 : |T| = m, e_j(T) = 0 }        (B6 at rung 2)
    certOf j T      := (−1)^j · e_{j+1}(T)                     (B6's certificate)
    badImage        := image of certOf over familyAt           (A7: Bad = im cert)
    ImageBudget     := ∀ odd j, |badImage| ≤ ε*·|𝔽|
```

**`mem_badImage_iff` is the bridge and is proved**: a challenge lies in
`badImage` **iff** some set of size `s = κ + 2` witnesses it for the rung-2
binomial line.  So `badImage` is not a proxy for the bad set — it *is* the bad
set of that line, and the budget is a statement about the object the challenge
asks about.

**SCOPE — read this before using `ImageBudget`.**  This is the **binomial-line**
budget.  It does *not* give `ε_mca(𝒞, δ) ≤ ε*`, because `ε_mca` is a maximum
over **all** lines: general lines ride B26 (the cell-closed injection) and B32
(the parity dichotomy / two-horn rule), and B44's symmetric horn is separately
owed.  `McaSafety` below therefore keeps the general-line quantifier **visible
as a hypothesis** rather than hiding it in a definition — the gap stays where it
actually is.  Nothing here should be read as safety.

Proved here: the bridge, and the trivial direction `|image| ≤ |family|` (which
is why the family budget implies the image budget and not conversely — the
content of C7's amendment).  `ImageBudget` itself is **open**: it is K1 + K6.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.BinomialLine

namespace TerminalLean.Chain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### The three objects -/

/-- `ℱ_j` at rung 2: the error supports of size `m` on which `e_j` vanishes. -/
noncomputable def familyAt (D : Finset F) (m j : ℕ) : Finset (Finset F) :=
  (D.powersetCard m).filter fun T => esymmOn id T j = 0

/-- B6's certificate at rung 2: `cert(S) = (−1)^j e_{j+1}(T)`, `T = 𝒟 ∖ S`. -/
noncomputable def certOf (j : ℕ) (T : Finset F) : F := (-1) ^ j * esymmOn id T (j + 1)

/-- A7's `Bad = im cert`, made concrete for the rung-2 binomial line at `j`. -/
noncomputable def badImage (D : Finset F) (m j : ℕ) : Finset F :=
  (familyAt D m j).image (certOf j)

/-! ### The bridge: `badImage` *is* the line's bad set -/

/-- **The bridge.**  `γ ∈ badImage` **iff** some set `S` of size `s = κ + 2`
witnesses `γ` for the rung-2 binomial line `(x^{κ+1+j}, x^κ)`.

So the census target is not a proxy: it is the Definition-4.3 bad set of that
line, by B6 (`binomial_line_rung_two`) and A7.

**Why this is rightly unconditional, and would not be for a general line.**
A7's `Bad = im(cert)` needs a *no-correlated-agreement* fence: on a rank-0
witness set every `γ` is certified, so `cert` is not a function there and `Bad`
is not an image at all.  (That fence is not stated in CHAIN's A7 and is a
finding for the file.)  For the **rung-2 binomial line** it is automatic: by B6
the direction word `x^κ` has syndrome `(0,…,0,1)` at *every* `S`
(`BinomialLine.coeff_vanish_mul_X_pow_kappa`), so the pair never agrees, the
rank-0 stratum is empty, and `cert` is total.  Hence no hypothesis here — and
hence, for a general line, `general` in `McaSafety` must stay visible. -/
theorem mem_badImage_iff {D : Finset F} {n κ m j : ℕ} {γ : F}
    (hcyc : vanish D = (Polynomial.X : F[X]) ^ n - 1) (hn : D.card = n)
    (hnm : n = m + κ + 2) (hj : j ≤ m) :
    γ ∈ badImage D m j
      ↔ ∃ S : Finset F, S ⊆ D ∧ S.card = κ + 2 ∧
          ∃ c : F[X], c.degree < (κ : WithBot ℕ) ∧
            ∀ x ∈ S, ((Polynomial.X : F[X]) ^ (κ + 1 + j)
                + C γ * Polynomial.X ^ κ).eval x = c.eval x := by
  classical
  rw [badImage, Finset.mem_image]
  constructor
  · -- a family member gives a witness: take `S = 𝒟 ∖ T`
    rintro ⟨T, hT, rfl⟩
    rw [familyAt, Finset.mem_filter, Finset.mem_powersetCard] at hT
    obtain ⟨⟨hTD, hTcard⟩, hTzero⟩ := hT
    refine ⟨D \ T, Finset.sdiff_subset, ?_, ?_⟩
    · rw [Finset.card_sdiff_of_subset hTD, hn, hTcard]; omega
    · have hback : D \ (D \ T) = T := Finset.sdiff_sdiff_eq_self hTD
      have hcard : (D \ T).card = κ + 2 := by
        rw [Finset.card_sdiff_of_subset hTD, hn, hTcard]; omega
      refine (binomial_line_rung_two Finset.sdiff_subset hn hcard hcyc
        (by rw [hback, hTcard]; exact hj) _).2 ⟨?_, ?_⟩ <;> rw [hback]
      · exact hTzero
      · rfl
  · -- a witness gives a family member: take `T = 𝒟 ∖ S`
    rintro ⟨S, hSD, hScard, hwit⟩
    have hTcard : (D \ S).card = m := by
      rw [Finset.card_sdiff_of_subset hSD, hn, hScard]; omega
    obtain ⟨hzero, hγ⟩ :=
      (binomial_line_rung_two hSD hn hScard hcyc (by rw [hTcard]; exact hj) γ).1 hwit
    refine ⟨D \ S, ?_, ?_⟩
    · rw [familyAt, Finset.mem_filter, Finset.mem_powersetCard]
      exact ⟨⟨Finset.sdiff_subset, hTcard⟩, hzero⟩
    · rw [certOf, ← hγ]

/-! ### The budget -/

/-- The image never exceeds the family — the *trivial* direction, and exactly
why C7's family-level budget **implies** the image budget and not conversely.
When the family budget fails (as B44 shows it does, by `≈ 6` bits against
`≈ 2.85`), this inequality carries no information and the image must be counted
directly. -/
theorem card_badImage_le_family (D : Finset F) (m j : ℕ) :
    (badImage D m j).card ≤ (familyAt D m j).card :=
  Finset.card_image_le

/-- **The image budget** (open: this is K1 + K6).  For every odd index, the
rung-2 binomial line's bad set fits inside the allowance.

The maximum over odd `j` is essential and is what B23 measures — at `n = 16` it
is attained at `j = 1`, not at the crystal pencil. -/
def ImageBudget (D : Finset F) (m allowance : ℕ) : Prop :=
  ∀ j, Odd j → (badImage D m j).card ≤ allowance

/-- **What safety would need, with the gap left visible.**  `ε_mca ≤ ε*` is a
statement about **every** line.  `ImageBudget` covers the binomial ones; the
hypothesis `general` below is the rest — B26's cell-closed injection, B32's
parity dichotomy, and B44's symmetric horn — and is deliberately *not* packaged
away, so that reading this definition shows exactly what is missing.

This is a `Prop`, not a theorem: nothing here proves safety. -/
def McaSafety (D : Finset F) (m allowance : ℕ)
    (general : Prop) : Prop :=
  ImageBudget D m allowance ∧ general

end TerminalLean.Chain
