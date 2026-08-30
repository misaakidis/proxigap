# Plan: prove safety the lattice-school way, then improve (S035+)

*Approved 2026-08-30; execution order confirmed: S035 (computed asserts) → S036 (Turyn setup) →
S037 (support-hypothesis descent) → S038 (improvement pass); optional skeptical skim last.*

## Context

The literature review (`notes/LITREV_20260830_techniques.md`) is back. Its verdicts:
- The **Turyn/Schmidt difference-set nonexistence school** is the established apparatus for our
  exact question shape; "safety is TIV at the ramified prime" = **Turyn's self-conjugacy**
  (trivially satisfied at 2-power conductor); Turyn's corollary is the template for the
  two-digit reduction.
- The **named gap**: field descent needs a norm equation (`AĀ = n`); we have only a **support
  hypothesis** (pair-freeness). "The missing theorem is a support-hypothesis field descent."
- Citations: mostly already on the local shelf **`refs/lit/`** (80 digests: Lam–Leung/
  Conway–Jones, Kummer 1852, Lucas 1878, Miller/Weber, Bass–Ennola, subset-sums, the full
  prize literature). Missing: Turyn 1965, Schmidt (JAMS 1999 / LNM 1797), Ma's lemma — add
  digests only as needed.
- **rs-mca / Chojecki ePrints (2026/1463, 1479)**: per user — not peer-reviewed, likely
  AI-generated. Demoted to a skeptical, optional skim; never citable as support.

User directive: **first prove safety as lattice cryptographers do, then see if we can
improve** — the lattice-school nonexistence pattern: (1) reduce a violation to a constrained
point of a named ideal lattice; (2) control the lattice invariant via self-conjugacy/Turyn
divisibility and descent. At our ramified prime the ideal-lattice invariants are *exact* (the
DVR) — the improvement seed. Per user decision, the owed asserts run **first**.

## Phase 0 — verify the backlog

**S035 — the computed verification round** *(user-approved exception to "symbolic only")*.
- Run the owed assert stack: SAFETY backlog §8.12–16 + the S023–S033 items — the meet-norm
  commutator `[β,ε](g) = g ∧ x^h g`; the R700-expansion form of `F`; the meet-sum formula
  (`F` = the tree-sum of per-node meets); the complement equation
  `c_s(S) ≡ 1 + r + P_s + [3^{-1}s ∈ R] + \binom r2 + D_s(R) + t_s(R)` on the full censuses;
  the mirror-decomposition bookkeeping (S033's kills and closed forms, exact coefficients);
  the twin-column identity; the section choice-function lemma; the gauge-anomaly package
  (§8.13); the Tate-form equivalences (§8.12); `rank(A)`/`L_j` collapse-ladder measurements
  (§8.14).
- Harness: reuse `experiments/s002_*.py`, `s003_verify.py`, `s006_*.py` patterns; zero-failure
  reporting; any failure falsifies exactly one named line and is owned in-round.
- Deliverables: `experiments/s035_*.py`, `notes/PRIZE_PROOF_S035_*.md`, SAFETY backlog items
  marked discharged (or corrections rows if anything falls).

## Phase A — prove safety the school's way

**S036 — the Turyn setup (symbolic).**
- Restate the safety half in the school's vocabulary (litrev §A): self-conjugacy of 2 at
  2-power conductor (automatic — state why); Turyn's corollary as the template the two-digit
  reduction specializes; cite Lam–Leung for the elementary form (local:
  `refs/lit/lamleung2000_conwayjones1976_vanishing_sums.txt`) and Keleti–Kolountzakis for the
  forgetting no-go.
- Define the **collision lattice**: kill-failure ⟺ `e₃(U) ∈ 𝔮^{2h} = (4)` with `e₃(U)` a
  constrained point (a sum of `C(m,3)` roots of unity from a pair-free set) — the SIS-style
  formulation — with the exact `λ₁`/valuation facts of `𝔮`-power ideal lattices stated.
- Deliverables: round note + SAFETY vocabulary block; Turyn/Schmidt digest stubs in
  `refs/lit/` if statements are needed verbatim.

**S037 — the support-hypothesis descent attempt (symbolic; the core).**
- Attempt the litrev's named missing theorem: a Turyn/field-descent-style divisibility
  argument whose *input is the support condition*. Candidate substitute for `AĀ`: the
  **mirror decomposition** (S033 — the only (T)-consuming move) and the ν-odd norm-form
  `e₃(U)·σ(e₃(U))` over the real subfield; run Turyn's corollary shape on that pair; extract
  the divisibility ceiling pair-freeness imposes.
- Honest outcomes: full success = the exit; partial = new constraints; null = the missing
  theorem is the exit restated — then bank the equivalence (still the sharpest novelty
  statement, per the litrev).

## Phase B — improve

**S038 — the improvement pass (symbolic).**
- Where the school stops (norm hypotheses), use what is exact at the ramified prime: exact
  `𝔮`-valuations, the gauge/cokernel structure, the mirror identity — push the descent toward
  the measured depth spectrum `{1:16, 2:64, 4:576}`.
- Fold in the litrev's paper actions: the two-line general proof of the `d((w^i)) = 2`
  degeneracy (the external quadratic-verdict paragraph); drop Witt and discrepancy framings
  from paper-facing docs; citation fixes (Washington; Miller not Luo; Isaksen; Holte;
  cite-not-derive Lam–Leung). Files: `SAFETY.md`, `THE_PROTOCOL.md`, `THE_PROOF.md`.
- Close the arc with a synthesis note when Phases 0/A/B settle.

**Optional, low priority:** a skeptical one-pass skim of ePrint 2026/1463/1479 and the
vendored `rs-mca/` for novelty-risk only (unrefereed, likely AI-generated — one-paragraph
note at most, never cited as support).

## Constraints and fences

- Ring-internal discipline for symbolic rounds; the litrev's negative results (3-deck failure
  at `2^k`, minimum-distance degeneracy) are citations for *why it is hard*, not tools.
- Never cite as support: circulant-Hadamard "proofs", Luo Part IV, Weber `h⁺ = 1` (unused),
  anything from rs-mca.
- Fences gain one sentence each on: the neighboring school's record of confident false
  nonexistence proofs; the SPHINCS⁺ tight-proof flaw as the miscounted-quantifier precedent.
- Nothing presumes the exit falls; every round banks its honest outcome.

## Verification

- S035: zero-failure asserts on the `h ≤ 32` censuses; S002/S003/S006-style reporting; any
  failure owned as a corrections row.
- S036–S038: derivations pass the four proof-space filters (gauge-invariance, consistency,
  Galois equivariance, matchability); asserts listed per identity for the next computed pass.
- All rounds: commit + push per house convention; SAFETY.md updated link-indexed with `(S###)`
  provenance.
