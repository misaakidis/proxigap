# `Proxigap/univ/` — does the domain host a quantum theory?

This directory formalizes the parts of a conversation (and of
`Proxigap/Domain/DEEP.md`'s "quantum reality" / "quantum gravity" closing
brainstorm) that turned out, on inspection, to be precise claims rather than
vocabulary — plus the field-agnostic core (`VanishesUpTo`) that makes the
main open theorem's char-0-vs-char-p boundary visible as a single `Prop`
that is proved on one side and open on the other.

## Files

- `Hamiltonian.lean` — `VanishesUpTo q M` (any field: "the first `q` power
  sums vanish") and `Hamiltonian q M` (`ℂ` only: `Σ_{r≤q} ‖p_r(M)‖²`, the
  boson-number energy of the occupation state `M`). Proves energy is
  nonnegative and vanishes exactly on `VanishesUpTo`.
- `Vacuum.lean` — **the main content.** Blocks (any field) have zero energy;
  zero energy forces a block union (characteristic zero only, reusing
  `Proxigap.Domain.Crystal`'s PTE-rigidity machine at the degenerate pair
  `(M, ∅)`, which needs reproving two of that file's `private` lemmas
  in-place rather than importing them — see the file for exactly which two
  and why). Composes into one `iff`: `Hamiltonian q M = 0 ↔ ∃ S, M =
  S.biUnion (D.block (d₀ q))`, over `ℂ`.
- `Dynamics.lean` — a renamed pointer to `Proxigap.Domain.Stationary`,
  which already proves "the crystal is the set of stationary states" over
  *every* field. No new proof; this file exists so the dynamical half of the
  physics reading has a name in the same directory as the energy half.
- `Bulk.lean` — the **radial** Hamiltonian, as opposed to `Hamiltonian.lean`'s
  Hamiltonian of a *state*. Reads `Domain.Fold.card_agr_le_add_card_both`
  (the exact loss of one fold step `μ_n → μ_{n/2}`) as an energy,
  `BulkHamiltonian`, and upgrades the inequality to an exact conservation law
  `BulkHamiltonian + agr = capacity`. The zero-locus theorem is now proved
  (task #76): `bulkHamiltonian_eq_card_bothDisagree` identifies the energy
  with `#{y : f and c disagree at BOTH points of the antipodal fibre over
  y}`, and `bulkHamiltonian_eq_zero_iff` reads off that the fold step is
  lossless **iff every antipodal fibre carries at least one agreement** —
  weaker, not stronger, than antipodal symmetry of the disagreement set,
  since half-disagreeing fibres are free.

## The one-paragraph answer to "does our domain create a quantum universe?"

Trivially yes, and that triviality isn't worth defending: any finite cyclic
group with a shift-invariant functional is formally a tight-binding quantum
system, and `μ_n` is no exception. What is *not* trivial, and what this
directory actually establishes, is narrower and sharper: the specific
energy functional DEEP.md proposes has an exact vacuum sector, that vacuum
sector is exactly the crystal (block unions), **and this identity is a
theorem in characteristic zero and is exactly the standing open problem in
characteristic `p`.** That is the real content of "vacuum = crystal" — not
a metaphor delivering new intuition, but a literal restatement of the
existing prize question in a different, self-consistent vocabulary. Whether
restating it this way *helps* is a separate question from whether the
restatement is correct; this directory only answers the second one.

## What is not here

Three things from the conversation this directory grew out of were
deliberately left alone, because formalizing them honestly would mean
proving new mathematics, not repackaging existing theorems:

1. **A genuine boson–fermion operator correspondence** (vertex operators,
   the Frenkel–Kac lattice construction, an exact finite/mod-`p` analogue of
   the Jacobi triple product). `Hamiltonian`'s vacuum *classification* is
   proved; a literal *operator isomorphism* between a fermionic Fock space
   on occupation states and a bosonic Fock space on power-sum modes is a
   materially larger claim, and nothing here asserts it. The concrete,
   checkable next step, if this is worth pursuing, is the generating-function
   identity discussed in the originating conversation: does
   `Σ_{M⊆μ_n, |M|=m} q^{H(M)}` (for some honest integer-valued refinement of
   `H` — the real-valued norm-squared version here is not obviously the
   right grading) factor the way the free-boson side predicts? That is a
   computation against existing census data, not a Lean formalization task,
   and it has not been attempted.
2. **The S/T modular-relations test.** `Proxigap/Domain/DEEP.md`'s "quantum
   gravity" section identifies this as its one falsifiable output (does the
   comb/annihilator duality and the twist action satisfy `SL₂`-type modular
   relations on fibre-count vectors?). It is tracked by the census/builder
   work under `Proxigap/Domain/`, not duplicated here.
3. **Gravity, holography, black holes.** Left alone entirely past the one
   genuinely checkable anchor (the 2-adic fold tower as a Bruhat–Tits tree,
   which is an existing-literature-comparison question, not a Lean
   question). See the conversation this directory originated from for the
   fuller calibration of which parts of that reading are load-bearing.

## Naming

This directory is named `Proxigap/univ/` in lowercase, unlike `Domain`
elsewhere in the repository, because that is the exact name requested when
it was created. The Lean namespace is `Proxigap.univ` to match (Lean 4 does
not require namespace components to be capitalized, but the repository's
own convention elsewhere is `Domain`-style capitalization — worth renaming
to `Proxigap/Univ/` for consistency if a future session wants to align it,
which would just be a mechanical rename, not a content change).

## Build status — read before trusting anything above

**This directory was written in a sandbox with no local Lean toolchain**
(no `elan`, `lake`, or `lean` on `PATH`) — it has not been built or checked
by `lake build`, only assembled by hand against the existing source of
`Proxigap/Domain/Basic.lean`, `Vanishing.lean`, `Crystal.lean`, and
`Stationary.lean`, read directly rather than guessed. Two proofs in
`Vacuum.lean` reproduce logic from `private` lemmas in `Crystal.lean`
(`log_succ_le_v`, `image_biUnion'`) that could not be imported; they are
copied to match the original source as closely as possible, but — as with
every proof in this directory — **the first thing to do with this code is
run `lake build` and fix whatever it reports**, not trust the docstrings'
claims of `[proved]` status at face value. Wire it into the root import
(`Proxigap.lean`) only after that build is green, or expect the root build
to fail on this directory's account.

## Review (2026-07-29)

Reviewed by the formalizer session (task #73) with a real toolchain, under
instruction to fix, refactor, or reject per module. **Verdict: all four modules
ACCEPTED and wired into the root build.**

### What was actually broken

Nothing that stopped a build. Every module compiled as committed, against the
current `Proxigap/Domain/`. The "written without a Lean toolchain" caveat above
was honest and correct to record, and it turned out the code was right anyway.

What *was* wrong is the **root build's green said nothing about this
directory**: `Proxigap/univ.lean` existed but was not imported by
`Proxigap.lean`, and `lake build`'s default target follows imports from
`Proxigap.lean`, so `Proxigap/univ/**` was never in it (adding the import took
the root build from 3375 to 3380 jobs — the five previously-unbuilt modules).
That is now fixed: `Proxigap.lean` imports `Proxigap.univ`, so this directory is
inside the gate from here on.

Two docstrings made claims the proofs do not support. Both are corrected in
place, with the correction marked:

* **`Bulk.lean`'s zero-locus sketch was wrong**, and self-contradictory as
  written ("disagreeing at both costs nothing extra… the loss comes from fibres
  where the *fold* agrees"). Computed from `Fold.fold_agree_iff` — which says
  `foldPair f y = foldPair c y` iff `f` and `c` agree at **both** points of the
  antipodal fibre over `y` — and writing `a_y ∈ {0,1,2}` for the agreements in
  that fibre, the summand `1 + [a_y = 2] − a_y` is `1, 0, 0` for
  `a_y = 0, 1, 2`. So

  ```text
     BulkHamiltonian D hv f c = #{y : f and c disagree at BOTH points of the fibre over y}
  ```

  and `BulkHamiltonian = 0` iff **every antipodal fibre contains at least one
  agreement** — the opposite of the original sketch. *(Update, task #76: the
  corrected statement has since been formalized verbatim as
  `bulkHamiltonian_eq_card_bothDisagree` / `bulkHamiltonian_eq_zero_iff`; the
  review's recomputation was right.)*
* **`Vacuum.lean` overstated its own subtlety.** It claimed the proof needs
  `Crystal.lean`'s "`r = 0` is not used" remark in order to drop `IsPTE`'s
  `card_eq` field at the degenerate pair `(M, ∅)`. It does not. The proof calls
  the **public** `Proxigap.Domain.pte_index_biUnion` directly, whose hypotheses
  are `hL, hA, hB, hdisj, hζ, hpow`; `IsPTE` never appears on this path, so
  there is no `card_eq` to discharge or argue away. Verified at the proof level,
  not the docstring level, as instructed.

### What was fixed (refactor)

The two lemmas copied out of `Crystal.lean`'s `private` block
(`log_succ_le_v`, `image_biUnion'`) were **byte-identical** in body to the
originals. Per the engineering call, the duplicates are deleted and the
originals are now non-`private` in `Crystal.lean`:
`Proxigap.Domain.image_biUnion'` and `Proxigap.Domain.Smooth.log_succ_le_v`.
`Vacuum.lean` imports them. Root build stays green; no drift surface remains.

### What was verified

* `lake build Proxigap.univ.Hamiltonian Proxigap.univ.Vacuum
  Proxigap.univ.Dynamics Proxigap.univ.Bulk` — clean, and then the whole root
  `lake build` — clean at 3380 jobs.
* Zero `sorry` and zero `native_decide` in the directory (the only occurrences
  of either string are the docstrings claiming their absence).
* `#print axioms` on all twelve public declarations plus the two
  newly-public `Crystal` lemmas: `[propext, Classical.choice, Quot.sound]`
  throughout, and `VanishesUpTo` / `vanishesUpTo_empty` need only
  `[propext, Quot.sound]`.
* **`Bulk.bulkHamiltonian_add_agr_eq`'s ℕ-subtraction claim checks out.**
  `BulkHamiltonian := (n/2 + |Both|) − agr` and
  `Fold.card_agr_le_add_card_both` is exactly `agr ≤ n/2 + |Both|`, so the
  subtraction cannot truncate and `omega` closes the conservation law from that
  single hypothesis. The docstring's "that is exactly what this theorem checks"
  is accurate.

### What remains open

1. ~~**`Bulk.lean`'s zero-locus `iff`**~~ — **CLOSED (task #76)**, exactly as
   the review restated it: `bulkHamiltonian_eq_card_bothDisagree` and
   `bulkHamiltonian_eq_zero_iff`, both standard-axioms, root build green at
   3380 jobs. The predicted proof shape held (fibre partition of
   `univ : Finset ↥D.pts` along `x ↦ x²` via
   `Finset.card_eq_sum_card_fiberwise`, plus a per-fibre case split), with one
   correction to the sketch: **`card_fibre_powImage` is not the lemma the
   proof wants.** What a `Finset` argument needs is the fibre *as a pair*,
   which `Fold.eq_or_eq_negPt` (fibre `⊆ {x, −x}`) plus `Fold.negPt_ne`
   (`−x ≠ x`) give directly, feeding `Finset.card_pair`;
   `card_fibre_powImage`'s bare cardinality `= 2` enters this file only
   indirectly, through `Fold.exists_sqrt`/`Fold.rep`.
2. **`Vacuum.lean` at characteristic `p`** — open, and correctly labelled as
   the repository's standing question rather than a gap in this directory.
3. **The `ℂ` perimeter.** `Hamiltonian.lean` and `Vacuum.lean` use `ℂ`, so this
   directory is now the fifth and sixth `ℂ`-using module set in the repo. The
   quarantine invariant checked by `corpus/lint_analysis_quarantine.py` is
   scoped to `Proxigap/Domain/` and is unaffected (still clean), but `univ/` is
   **outside the checked perimeter**. Extending the lint to cover `univ/` with
   its own allowlist is a small, worthwhile follow-up and was not done here to
   avoid silently widening a stated invariant during a review.
4. **Naming.** Left lowercase `Proxigap/univ/` as instructed. Mechanical rename
   to `Proxigap/Univ/` remains available and remains not worth churn.

### One editorial note

The directory's own honesty about its build status is the reason this review was
cheap: the caveat pointed straight at the two things that needed checking. The
docstrings' `[proved]` claims turned out to be true of the *theorems* and false
of two *sketches* — which is the failure mode to expect from hand-assembly, and
an argument for keeping prose claims about unproved statements as short as the
proved ones are precise.
