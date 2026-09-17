# `[X]` `(RSC)` is FALSE — and `(DAP)`, the weaker statement the chain carries, survives

*2026-09-17. Harness `experiments/ns1003ew_rsc_refuted.py` (`PASS R1 … R5`). Two explicit
witnesses. **`(K1)` is not proved, and is not damaged.***

---

## 1. The refutation

`GALERKIN_ENERGY_GATE_20260915.md` §6 step 4: *"That locus is, **measured exactly at `n ≤ 64`**,
precisely the **reflective** sets."* It was measured at `|T'| ≤ 5`. It is **false at `|T'| = 9`**:

| | witness | `σ` | `m` | axes |
|---|---|---|---|---|
| **W1** | `(1, 9, 18, 24, 29, 34, 36, 48, 57)` | 256 | **9** *(odd)* | **none** |
| **W2** | `(2, 12, 14, 18, 40, 48, 58, 60, 62)` | 314 | 56 | **none** |

Both are fold-injective in `ℤ/64`; both have `e_J(T')` **self-conjugate** with a unique rotation;
neither has a reflection axis. So **self-conjugacy does not force reflectivity.** `(RSC)` is dead,
and ledger task #35 ("prove (RSC)") should be closed as refuted.

`W1`'s rotation is **odd**, which the reflective case cannot produce (`m = aJ` with `a` even there).
That is the corrected `m ≡ e ≡ v(x) (mod 2)` of `THE_UNIQUE_DANGEROUS_POINT` §5 showing up in a
witness: the `π^e` factor is real, and the odd-`e` stratum is exactly where the reflective
description fails.

**How they were found.** Adversarial local search minimising the self-conjugacy defect over
*non-reflective* sets. **Random sampling cannot find them**: a 150 000-set sample at `|T'| = 9`,
`n = 64` turned up only **15** self-conjugate sets, all reflective. The corpus's own warning —
*"random sampling simply does not find the extremes"* — is exactly right here, and the whole value
of the run came from searching adversarially rather than sampling.

## 2. Why the chain survives — the weaker hypothesis was the right one

`THE_UNIQUE_DANGEROUS_POINT_20260917.md` separated two statements and argued the weaker one was
what the chain actually needs. That separation is now load-bearing:

| | statement | asks | status |
|---|---|---|---|
| `(RSC)` | self-conjugate ⟹ reflective | classifies a **locus** | **`[X]` FALSE** |
| **`(DAP)`** | the unique dangerous point `s^* = m − σ − h` is inadmissible | where **one point** lands | **survives** |

`(RSC) +` the fixed-point lemma `⟹ (DAP)`, and `(DAP) ⟹ (K1)` at the surviving layer. On both
witnesses:

| | `s^*` | `s^* ∈ T'`? | `s^* + h` | in `T'`? | verdict |
|---|---|---|---|---|---|
| W1 | 41 | no | 9 | **yes** | inadmissible — `(DAP)` holds |
| W2 | 30 | no | 62 | **yes** | inadmissible — `(DAP)` holds |

And `(K1)` itself holds on both, by brute force over **every** admissible extension point: no
vanishing. The duality `y = ζ^σ \bar x` also still holds on them, as it must — it has no hypothesis.

> ### The lesson worth keeping. Had the chain been built on `(RSC)` it would now be dead. It was built on `(DAP)` — deliberately, because `(DAP)` asks about one point rather than classifying a locus — and the refutation passes straight through. **Carry the weakest hypothesis that closes the argument.**

## 3. A method note: two of the four "witnesses" were my own bug

The search first reported **four**. Two were artifacts: it recorded the current set when the defect
hit zero **without re-checking reflectivity**, so a reflective *restart seed* that happened to have
defect 0 was logged as a find. Independent verification caught them — `(1,4,7,14,58)` has axis `8`,
`(8,28,36,44,52)` has axis `16`. Both are asserted in the harness so the bug cannot recur silently.

**A candidate counterexample must be re-verified by code that does not share the search's
predicates.** This is the second measurement artifact in one session (the first: a coverage figure
computed on a sample whose maximum valuation was zero, `LADDER_RUNGS_ANSWERED` §5).

## 4. Where this leaves the chain

Proved, unconditional, every `h`: **duality** → **the vanishing condition** `x = ζ^m \bar x` →
**the quantifier collapses to one point** `s^* = m − σ − h`. Proved on the reflective locus: `s^*`
is the reflection's other fixed point, antipodal to a point of `T'`, hence forbidden.

**Now open, and the whole residue:** `(DAP)` off the reflective locus — which is a strictly larger
locus than anyone thought yesterday, since W1 and W2 live there. Evidence: 0 violations in 3552
self-conjugate sets at `h ≤ 16` (exhaustive), 953 self-conjugate sets at `n = 64` (sampled), and the
two witnesses. **The fixed-point proof does not cover them**, so `(DAP)` on the non-reflective
self-conjugate locus is now the named open problem.

## Fence

§1's witnesses are verified by an independent harness: fold-injectivity, uniqueness of the
self-conjugacy rotation, absence of a reflection axis, and the duality are each asserted. §2's
`(DAP)` and `(K1)` checks on the witnesses are exhaustive over extension points. `(DAP)` in general
remains `[C]` and is now known **not** to follow from reflectivity alone.

**The prize is not proved.**
