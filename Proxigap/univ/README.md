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
  `BulkHamiltonian + agr = capacity`. The natural zero-locus theorem (loss is
  zero iff disagreement is antipodally symmetric) is sketched in the file's
  docstring but not formalized — it needs `Fold.lean`'s fibre-counting API
  composed with `fold_agree_iff`, a short but real proof, left open for the
  same reason `Vacuum.lean`'s prize-characteristic direction is left open:
  no local Lean toolchain to check it against.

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
