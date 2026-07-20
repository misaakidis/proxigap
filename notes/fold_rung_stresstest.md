# Stress test: "each rung is loss-free at the diagonal"

*2026-07-20. `targetE_w2_to_wn_transfer.md` collapses the whole smooth-domain
prize onto `w = 2` via a `log n`-rung fold, each rung "exact and loss-free at the
diagonal (the `2^κ` is bookkeeping), so the tower reproduces `D_κ` exactly and
only the excess propagates." The entire collapse rests on this. Tested.*

---

## What needed testing

"Loss-free at the diagonal" is a statement about `D_κ`. But the tower has
`log n` rungs, so what governs the collapse is the **excess** `R/D − 1`: a
per-rung factor `f > 1` compounds to `f^{log n} = n^{log f}`. So: **does the
excess contract, stay flat, or grow, per rung?**

## The first attempt was vacuous — and that is itself a finding

Testing the chain `(8,64) → (4,32) → (2,16)` gave `R = D` **exactly at all three
levels**: excess `0`, rung factor `0/0`. The harness rejected the run.

Two independent causes, and the second matters:

1. `w ≥ κ` is **Newton-trivial by theorem** (`fold_moment_recursion.md` §11.1) —
   `w = 8, 4` against `κ = 3` are forced to `R = D`.
2. At the bottom, `A = n³/p² ≈ 0.007`: the domain cannot host excess.

> **Structural consequence.** An informative test needs `κ > w` at *every* level.
> The rung halves `w`, so a chain topped at `w = 2^j` needs `κ > 2^j`. The prize
> has `w = Θ(n)`, hence `κ = Θ(n)` — exactly §12.3's unreachable band
> (`p^{Θ(n)}` to tabulate). **Only the bottom rung of the tower is testable at
> accessible parameters.**

## The bottom rung `(w=2) → (w=1)`, `κ = 3`, `A ≳ 1`

| rung | `p` | `A = n³/p²` | `exc(2,n)` | `exc(1,n/2)` | **factor** |
|---|---|---|---|---|---|
| (2,64)→(1,32) | 193 | 7.04 | 1.0346 | 28.971 | **0.036** |
| (2,64)→(1,32) | 257 | 3.97 | 0.6100 | 23.178 | **0.026** |
| (2,32)→(1,16) | 97 | 3.48 | 0.4628 | 7.582 | **0.061** |
| (2,64)→(1,32) | 449 | 1.30 | 0.1845 | 14.370 | **0.013** |
| (2,32)→(1,16) | 193 | 0.88 | 0.1311 | 3.692 | **0.035** |
| (2,128)→(1,64) | 769 | 3.55 | 0.5443 | 58.337 | **0.009** |

> **The excess CONTRACTS by 16–110× across the rung**, at every point tested,
> over `A ∈ [0.88, 7.04]`.

The direction is the favourable one. The transfer reasons *upward* — bound the
base (`w = 2`), conclude for the target (`w = Θ(n)`) — and excess at larger `w`
is **smaller**, because more conditions means more overdetermined. That matches
`targetE_w2_to_wn_transfer.md`'s own measurement that "(V) is not harder for
large `w` — more overdetermined", now confirmed as a *per-rung* statement rather
than an endpoint comparison.

## Verdict

**The claim survives its only testable rung, comfortably.** Nothing here suggests
compounding loss; the opposite.

**But the endorsement is narrow, and the reason is structural.** Rungs above the
bottom cannot be tested at any reachable parameter — informativeness demands
`κ > w`, and the tower's upper rungs have `w` large by construction. So
"each rung is loss-free" is verified at `w=2→1` and is **untested, not
confirmed, at `w = 2^j → 2^{j−1}` for `j ≥ 2`**.

That is the same shape as every other fence in this corpus (§12.3, §5 of
`condensate_findings.md`): the accessible regime and the load-bearing regime are
disjoint. Here it is milder — the tested rung is a genuine instance of the
mechanism, not a degenerate corner — but the extrapolation across `log n` rungs
rests on one measured rung plus the overdetermination heuristic.

*Reproduction:* `experiments/fold_rung_excess_stresstest.py`. The vacuous first
configuration is retained in the file's docstring as the record of why the
obvious test does not work.
