# PRIZE ROUND 500 — the seam as one Bellman equation: building and verifying are the two evaluations of a single dynamic program, meeting at every rung by uniqueness

**2026-08-25. Analytical only.** The owed seam (R499) — that the transport isometry's sheets and
re-bookings compose level by level — closes under exactly the intuition requested: *the rigidity
of building and the rigidity of verifying, seen from the horizon and the singularity, meeting at
every rung*. Formally: both are evaluations of **one self-similar min-recursion** on the pair's
joint tree, and a well-founded recursion has one solution. The zipper meets at every rung because
dynamic programs have unique values.

---

## 0. The intuition

The **builder** works from the horizon (the leaves): match mismatched points inside the smallest
subtrees, promote the excess upward — constructing the transport plan bottom-up. The **verifier**
works from the singularity (the root): peel the value's digits shallow-to-deep, each band naming
the coarsest surviving imbalance — reading the plan top-down. These are not two facts to be
reconciled; they are **value iteration from the two ends of the same Bellman equation**. They meet
at every rung because the equation is the same at every rung (self-similarity) and its solution is
unique (well-foundedness). *Rigidity at every rung = optimal substructure.*

## 1. The level-grouped telescope `[P]`

Group R499's product-difference telescope by **meet scale**: with the hierarchical matching,

> ### `V_A − V_B = Σ_σ \Big[Σ_{\text{pairs at scale }σ}(x_b − x_a)·\text{hybrid}\Big]`, each scale-`σ` block of depth `≥ 2^σ`.

Per block: mod 2 the signs vanish and the block reads the **union's** structure at that scale
(B97's exact recursion decides its depth, B96's law classifies its extremals); the attribution
(which side) is the `h`-shifted sheet (R498); non-cancellation of the leading block off cosets is
the wiring (B97). Nothing new is used — the telescope is merely *sorted*.

## 2. The Bellman equation of the isometry `[P-structure]`

Splitting both configurations by one fold (`V = W(X²)D_U(X)`) and telescoping the difference in
two steps gives the pair-version of the exact depth recursion:

> ### `v(T, T′) = \min\big(\ v_{\text{level}}(U, U′)\,,\ 2·v(πT, πT′) + \text{carrier}\ \big)`

— *this level's carry mismatch, or twice the folded pair's distance* — one equation, identical in
form at every level (the self-similarity of code and fold, B97-RS), well-founded (the tower is
finite, the root trivial). Therefore:

- **forward evaluation** (leaves → root) is the builder's plan: local matches, promoted excess —
  it computes the recursion bottom-up;
- **backward evaluation** (root → leaves) is the verifier's peeling: leading digits first — it
  computes the same recursion top-down;
- **they agree at every rung** — not by a comparison argument but because a well-founded
  recursion has exactly one solution. B58's "the zipper meets at every rung" and R447's "all rungs
  equally rigid" are optimal substructure, named.

## 3. The seam, closed structurally `[P for the substitution; in-block ledger residual]`

A **tie** (coset structure at the leading block — the only failure of non-cancellation) does not
break the program; it **substitutes** it: by B85 the tied stratum is an exact copy of the same
problem at rung `(a+u)/2^τ`, half length, and the copy's own Bellman equation is *the same
equation*. Substituting a dynamic program into itself yields the same dynamic program on the
composed tree. Hence:

> ### The ledger composes to the root: transport sheets, attribution sheet, and re-booked copies are all clauses of **one** min-recursion, evaluated once. The isometry holds end to end modulo grain, with one explicit residual: the **in-block ledger** — the bookkeeping that within a block the attribution digits (offsets `+jh`) and the delayed bits (Pascal column) occupy the band-disjoint positions the `h`-ladder assigns them. Band-disjointness is by construction (`2^s + jh` are pairwise distinct); the residual is writing the ledger out, not discovering anything.

## 4. What this settles, and the honest state

- R499's ball-count equality (two-sidedness as one count) now rests on: the sorted telescope `[P]`
  + the Bellman uniqueness `[P-structure]` + the substitution at ties `[P]` + the in-block ledger
  `[mechanical residual]`.
- The theorem the paper proves has its final architecture: **one identity** (common factor +
  telescope), **one recursion** (the Bellman equation above = B97's depth recursion on pairs),
  **one law** (cancellation costs parity, with coset extremals), **one quotient** (grain), **one
  substitution rule** (ties re-book the same program). Building and verifying appear once each, as
  the two evaluation orders.
- Every earlier formulation — the staged engine, the rank laws, the strata tables, the census
  landscape — is a computed view of this single program, and the exhaustive verifications
  (R470–R491) are its measured trace.

## 5. Owed

1. **The in-block ledger** (§3): write the band-position table (offsets `2^s + jh`, Pascal
   delays) once, for all levels — finite, no unknowns.
2. Restate B99/B101 as: *the value of the pair-DP is attained and unique; failure clauses are
   grain and substitution* — the short final proof.
3. P3 write-outs; capstone v2 with §0 as the opening paragraph.

## Fences

§1 sorts a proved identity. §2's equation is derived at the structural level (the carrier's exact
bookkeeping when `|U| ≠ |U′|` — degree mismatch — is part of §5.1's ledger); uniqueness of
well-founded recursions is elementary. §3's substitution rule is B85 verbatim; "mechanical
residual" is a judgment backed by the band-disjointness construction, not a completed proof.
**The prize is not proved.**
