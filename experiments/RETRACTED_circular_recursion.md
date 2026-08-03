# QUARANTINE — the circular local recursion, and the artifacts that still quote it

*Filed by the AUDIT-199 round (task #199, 2026-08-03), reasoner #7. The retraction itself
is the parallel session's own and is correct; this file closes the artifact-level half of
it, which the retraction commit (`63c3e02`) did not reach.*

## What was retracted

`Λ_max(n,m,w) ≤ 1 + Σ_{i ∈ Allowed} C(m,i)·Λ_max(n,i,w)` is **circular**: at `i = m` the
`i = m` term is `C(m,m)·Λ_max(n,m,w) = Λ_max(n,m,w)`, so the statement reads `X ≤ A + X`.
37 of 50 cells have `m ∈ Allowed`, including the entire `n = 32, m = 8` working column.
Banked as REFUTED at
`THE.LOCAL.RECURSION.INTO.SMALLER.M.BEATS.THE.ARITHMETIC.LP.AT.SEVENTEEN.CELLS.AND.THE.TRIPLE.CENSUS.FORBIDS.FOUR.TRIANGLES`.

**Withdrawn numbers, in full:** every `recursion` and `best` field of
`experiments/arithmetic_triples_and_recursion.json` at a cell with `m ∈ allowed`. The named
headline figures are `n=32, m=8`: `w=1 → 107893`, `w=2 → 1457`, `w=3 → 841`.

## Artifacts that still display them (do not quote)

| artifact | where | what it shows |
|---|---|---|
| `experiments/arithmetic_triples_and_recursion.json` | `recursion`, `best` fields | the withdrawn values themselves |
| `experiments/arithmetic_triples_and_recursion_out.txt` | the `recursion` / `BEST` columns | `1457`, `841` presented as BEST |
| `experiments/dilation_closure_bound_out.txt` | the `prev best` / `max_z bound` column | `1457`, `841` as the incumbent context |
| ledger claim `DILATION.CLOSURE.BOUNDS.THE.CONDENSATE…` | item (4) | *"far worse than the LP-plus-recursion chain (107893 and 1457)"* |

`experiments/dilation_closure_bound.py` **reads that JSON at runtime** (`["recursion"]`), so
a re-run reproduces the withdrawn numbers in its context column. The dilation bound *itself*
is unaffected — it is computed from `allowed` (the arithmetic achievability set, which is
not circular) and from an exhaustive enumeration, with its own `closed ≥ fibre(0)` assertion.

## The surviving, non-circular numbers

The bound chain's headline figures do **not** come from the recursion. `n=32, m=8, p=1153`:
`w=1 → 420732`, `w=2 → 3596`, `w=3 → 1271`, `w=4 → 4` (exact) all come from
`experiments/arithmetic_restricted_lp.py`, independently re-verified in AUDIT-199
(`experiments/r134_audit_bound_chain.py`) with **zero soundness violations**.

## Rule to carry

An assertion `bound ≥ truth` **cannot** detect circularity — a bound built from the truth
satisfies it by construction. The check that catches it is a **dependency audit**: does the
unknown appear on both sides? (The parallel session states this lesson itself; it is
repeated here because the artifact-level contamination shows the lesson has a second half —
**retracting a claim does not retract the files and the ledger prose that quote it**.)
