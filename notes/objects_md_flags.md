# objects.md tag-mismatch flags (for the owner to reconcile)

*This file exists because `objects.md` is the canonical synchronization
artifact for the parallel-session tracks and is not to be edited casually
(sync-gated across sessions). Discrepancies between `objects.md` and its
source notes are recorded here instead, for the owner to reconcile directly
in `objects.md`.*

## Flag 1 — Kernel-equivalence lemma (rung track): missing downgrade tag

- **Object/edge name (as it appears in `objects.md`):** "Kernel-equivalence
  (rung track): E_w-form ⟺ windowed S-form, the useful direction by rung
  induction (`notes/rung_theorem.md`)."
- **Where in `objects.md`:** under the `## Proved edges` list (root
  `objects.md`), the last bullet in that list — immediately below the
  B15–B22 `[THEOREM]` bullet and the persistent-sector `[THEOREM]` bullet.
  It carries **no status tag at all**, so sitting in a section titled
  "Proved edges" directly below genuine `[THEOREM]` rows, it reads as
  equally proved.
- **Source note's own tag:** `notes/rung_theorem.md` line 147 heads this
  exact result "## Kernel-equivalence lemma (added 2026-07-18) **[DERIV]**"
  — i.e. the source explicitly marks it a weaker/derived status, not
  `[THEOREM]`. Also note the source itself flags an asymmetry (§(c), lines
  171–179): only direction B⟹A is useful at matched single thresholds; the
  full A⟺B equivalence only holds quantified over all thresholds/rungs.
- **Also cross-referenced in:** `notes/RESULTS.md` line 108 (Track A §A3),
  which already records this same mismatch, citing this as "Inconsistencies
  §Z2."
- **Suggested reconciliation (for the owner, not applied here):** append
  `[DERIV]` (or similarly explicit downgrade) to the `objects.md` bullet, so
  it does not read as flush with the `[THEOREM]` bullets around it in the
  same "Proved edges" list.
