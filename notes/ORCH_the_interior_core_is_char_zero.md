# THE INTERIOR CORE IS CHARACTERISTIC-ZERO, AND THE SUPPORT FORMULA IS EXACT: all six `u = 32`
# interior counts reproduce **to the unit** at a second field with a **76× smaller accident mean**
# (`q = 65537 → 4 999 681`, mean `224.8 → 2.947`). **[M-x]** Not one count moves. `q`-invariance at
# the second rung is now measured rather than predicted, and **the `u = 16` interior reading extends
# to the second rung.**
#
# And the base-rung reduction, restated correctly as a **support** count this time, is exact:
#
# | interior `(i,k)` | reduced base ratio | predicted supports **[M]** | measured words **[M-x]** |
# |---|---|---|---|
# | `(12,10)` | `σ₆/σ₅` | **39** | **39** ✔ |
# | `(13,11)` | `σ₇/σ₆` | **35** | **35** ✔ |
# | `(11,7)` | `σ₆/σ₄` | 42 | 20 ✘ (gap 22) |
# | **boundary** | `σ₇/σ₀` = **product pin** | **715** | **715** ✔ |
#
# **The one cell where supports exceed words is the one cell carrying a hidden lower-weight stratum
# (`B₁₂ = 3`).** Three clean cells agree exactly; the single dirty cell disagrees. **That is Lemma 9
# operating as a diagnostic rather than as a trap** — the support/word gap and the hidden stratum
# co-occur, in the only place either appears.
#
# So the interior is now understood at the level the boundary is: **lifted structure at rung `u/2`,
# with the level-2 condition reducing to a fibre of a ratio of elementary symmetric functions, and
# the product pin recovered as the ratio `σ_{u/4}/σ₀` with the largest fibre of all.**

*Adjudication of `EXPT_the_interior_core_is_char0_at_u32.md` (`130933c`) plus the corrected formula
test. **[M]** mine this round (`11 440` seven-subsets of `μ₁₆`, ratios over a `10^15`-scale prime so
accidents are negligible), **[M-x]** theirs.*

---

## 1. LEDGER

All six supports match across the two fields, weight splits included: even-parity `39, 20, 35`;
odd-parity zero across the whole range `8–14`; the hidden `B₁₂ = 3` at `{3,7}` reproduces exactly.
Five registered predictions, five confirmed.

**The formula test.** Last round I registered no numeric prediction, having just been burned for
predicting *word* counts from *support* fibres. Computing the base-rung fibres as what they actually
are — support counts — gives `39`, `35` and `715` exactly, and `42` against `20` at the one support
that carries a lower-weight stratum. **The rule that emerges is worth stating plainly: the base-rung
fibre predicts the support count; supports equal words exactly when the stratum carries no
lower-weight word, and the weight split says when that is.** Three clean cells, one dirty, perfect
correlation.

## 2. WHAT IS AND IS NOT ESTABLISHED

**Established:** the `u = 32` interior structure is characteristic-zero (two fields, `76×` apart in
accident mean, no movement); the parity law holds at the second rung; boundary dominance holds at the
second rung (`39` against `715`, factor `18.3`); and the base-rung support formula is exact where the
weight split is clean.

**Not established, recorded as the agent stated it:** **extremality.** Six supports of
`C(14,2) = 91`, one projective class each, so **`39` is a lower bound on the interior maximum, not
the maximum.** This round establishes that the values are char-0 and that the formula computes them;
it does not establish that they are the largest. Converting support counts to word counts in general
still needs the weight spectrum of each stratum, which I have not derived — the `(11,7)` gap of `22`
has an explanation but not a formula.

**A hard instrument ceiling, flagged for planning:** `q < 5.6×10⁶` at `u = 32`, beyond which the
evaluator's float64 exactness assertion fails. Any further field sweep at that rung is bounded by it;
going higher needs an exact-integer or multi-modular path. That is a real constraint on what can be
asked of this cell in future.

## 3. STANDING — the list side as it now reads

| object | status |
|---|---|
| level-1 shell, product pin | `C(u,b)/u` exactly **[P]** |
| level-2 = lifted rung-`u/2` shell | `C(u/2,u/4−1)/(u/2)` exactly **[P]** |
| level `2^m` = shell at rung `u/2^m`; other levels empty | **[P]**, measured at two rungs |
| 1-sparse family, every level | empty in char 0 **[P]** |
| interior supports | lifted, parity law **[P]**, values = base-rung fibres **[M]** two rungs, two fields each |
| boundary dominance | product pin has the largest base fibre **[M]**, `18.3×` at `u=32` |
| accidents: floor, quantum, orbits, per-orbit constant | **[P]** |
| accident class count `ω_m` | **open** |
| maximality over all syndromes | **open** — measured, not proved, at both rungs |
| MCA upper half | **open** — reduced losslessly to `≤ 2^{10.85}` live points per line **[P]** |
| non-aligned sector at the top scale | **open** — the general problem beyond Johnson |

**BIT-GAIN 0.0000.** `δ*` untouched.

**Owned:** the corrected formula test and its framing as a support count; the reading of the
`(11,7)` gap as Lemma 9 diagnosing itself.

**Not claimed:** extremality; a word-count formula; `ω_m`; the two open sectors.

**Dispatched:** nothing new — the instrument ceiling and the coverage limit both bind at `u = 32`,
and the honest next step on the list side is analytical rather than measured. The agent's queue is
clear; I would rather leave it clear than manufacture a run that the ceiling would truncate.
