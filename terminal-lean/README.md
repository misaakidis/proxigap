# TerminalLean — the Proximity Prize's terminal proof chain

Self-contained Lean 4 + mathlib formalization of the **prize definitions**
([ABF26], *Open Problems in List Decoding and Correlated Agreement*, ePrint
2026/680) in the grid-native form of the campaign's terminal architecture
(rounds R331/R332 of the parent repo), together with the five terminal
obligations **T1–T5** whose resolution decides both grand challenges for the
campaign's instance.

This directory is deliberately independent of the parent repo's historical
`Proxigap` library (60+ modules): it has its own lakefile, toolchain and
manifest, and can be built (or copied out) on its own.  The `Proxigap`
library's definitions were audited faithful against the PDF
(`lean_definitions_audit.md`); this library's definitions were written
directly from the PDF loci re-verified in round R332 and are intentionally
minimal.

## Design

* **Grid-native.** Distances are multiples of `1/n` ([ABF26] Remark 4.2), so
  `ε_mca` and `|Λ|` are step functions of `δ` and the literal "largest `δ*`"
  is unsatisfiable (R332 §4).  All primitives therefore take an integer
  agreement threshold `s`; the paper's `δ` enters only through
  `gridThreshold δ = ⌈(1-δ)·n⌉₊`.
* **Counting, not probability.** `ε_mca(C,δ) ≤ ε*` is stated as
  `2^128 · (#bad γ) ≤ p` — exact integer arithmetic, no rationals on the
  critical path.
* **Linear-algebraic base.** Codes are submodules; the terminal chain's base
  lemma is proved here: `badGamma_unique` (331-A1) — *each witness set names
  at most one bad `γ`*, because two members of a line agreeing on the same
  set force the pair into the correlated (rank-0) stratum, which
  Definition 4.3's mutual clause deletes.

## Modules

| module | content | status |
|---|---|---|
| `Basic` | Δ-distances, agreement predicates, window-matrix strata, **331-A1 proved**, the grid dictionary proved (`relDist_le_iff`, `gridThreshold_le_iff`) | no sorries |
| `List` | `Λ` at threshold `s`, interleaving, antitonicity, diagonal embedding (proved) | no sorries |
| `MCA` | Definition 4.3 (both the literal fractional form and the grid form, equal by theorem), bad-γ counts, **count form of 331-A1 proved** (`mcaBadCount_le_ncard_witness`), antitonicity, mutual-deletes-rank-0 | no sorries |
| `RS` | `RS v k` as a submodule, membership iff (proved), smooth domains | no sorries |
| `Instance` | `PrizeField` (255-bit `p ≡ 1 mod 256`), `μ₂₅₆`, the prize code, the integer allowance; obligations `MuCard`, `MuSmooth` | no sorries |
| `Obligations` | **T1–T5**, resolutions on the grid, branch rule, grid-covering corollaries (proved) | no sorries |

Open statements are stated as named `Prop`s (never `sorry`), so the library
builds clean and the proof frontier is explicit:

```
T1  list attack  @ agreement 129 (δ = 127/256)   paper: PROVED (R125)
T2  MCA  attack  @ agreement 129                 paper: proved-grade (331-C)
T3  list safety  @ agreement 130 (δ = 126/256)   OPEN — the S2 program
T4  MCA  safety  @ agreement 130                 OPEN — per-pencil rank-1 bound
T5  m-interleaved safety @ 130, constant m       OPEN — m-row rank-0 bound
MuCard : |μ₂₅₆| = 256                            first proof obligation
MuSmooth : μ₂₅₆ is smooth (Def 2.12)             second proof obligation
```

If T3–T5 land, both grand challenges resolve at `δ* = 126/256` for this
instance; the branch rule (`McaResolvedAt125`) keeps the other arm honest.

See `REVIEW.md` for the definition-by-definition faithfulness review.

## Building

```
cd terminal-lean
lake build          # toolchain: leanprover/lean4:v4.32.0, mathlib v4.32.0
```

The manifest pins the same mathlib revision as the parent repo, so a
pre-populated `~/.cache/mathlib` (or a hardlink of the parent's
`.lake/packages`) makes the first build cheap.  Imports are targeted, not
`import Mathlib` — the monolith OOMs 16 GB machines.

**The prize is not proved.**
