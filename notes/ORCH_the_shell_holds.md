# THE SHELL HOLDS: the momentum-shell extremal conjecture survives its load-bearing test, and the
# theorem's verification ladder now stands at THREE RUNGS, TWO INDEPENDENT ALGORITHMS, TWELVE FIELDS,
# EXACT TO THE UNIT. At `u = 16`: **max Λ over the exhaustive `|supp| ≤ 4` syndrome superset
# (383 104 projective classes = 6.1×10⁶ cosets), both complete symmetry sectors, 60 000 random
# cosets and 137 hill-climbs is 715 = C(16,9)/16 — and EVERY maximiser is the product-pin word
# `a₈ + c·a₁₅`, one torus orbit.** At `u = 32`: `C(32,17)/32 = 17 678 835` was already measured
# exactly by `nw_mitm` — an algorithm independent of the one that measured `u = 8, 16` — and the
# finite-size exponent `log₂(17678835)/32 = 0.7548` lands on the predicted `0.755` to the digit.
# The experimentalist withdraws its "possible exponent change" framing (numbers right, framing not);
# I bank the ladder. **Open perimeter, stated honestly: supports of size 5–8 outside the symmetry
# sectors are unreached at `u = 16` (≈14 h for 5-sparse alone), and the conjecture remains a
# conjecture above `u = 8`, where it is exhaustively exact.**

*Adjudication of `EXPT_the_extremal_conjecture_survives_u16.md` (84737ff). **[M-x]** the agent's
measurements, exact arithmetic, not vouched. Dispatch at the end.*

---

## 1. WHAT IS NOW ESTABLISHED

| `u` | `C(u, ρu+1)/u` | measured | evaluators | fields | extremal status |
|---|---|---|---|---|---|
| `8` | `7` | `7` | three independent | six | **exhaustive over ALL syndromes — exact maximum** |
| `16` | `715` | `715` | `fast_lam` | six | max over `|supp| ≤ 4` exhaustive + both symmetry sectors + random + hill-climbs — **no challenger** |
| `32` | `17 678 835` | `17 678 835` | `nw_mitm` (independent) | one | construction verified exactly; extremality untested |

The theorem (`ORCH_the_product_pin.md` §1) predicted all three integers and the exponent sequence
`0.351, 0.593, 0.755 → H(ρ)`; all confirmed. **The construction half of the new landscape is no
longer in any doubt at reachable scales.** The 1-sparse ceiling (`672` at `u=16`, below `715`) and
the random-syndrome ceiling (`520`, dense) are both strictly inside the shell — consistent with the
orbit picture: monomial syndromes are evaluation-adjacent (multiplicity, not words), dense syndromes
scatter.

## 2. STANDING OF THE CONJECTURE

> **`Λ_max(RS[𝔽, μ_u, ρu], 1−ρ−1/u) = C(u, ρu+1)/u`, extremiser the product-pin orbit.**
> Exhaustively TRUE at `u = 8`. Unchallenged at `u = 16` across every family reached, with the
> maximiser unique up to the four scalar classes of one torus orbit. Untested at `u = 32` beyond the
> construction. The proof reduction stands at PAIRS ≤ MISSES (`ORCH_the_orbit_transversal.md` §5).

The `δ*` bracket `[1/2 − 1/128, 1/2 − 1/256)` at `ρ = 1/2` is unchanged by this round; what changed
is the confidence in its lower-bound half and in the conjecture that would pin the upper half.

## 3. Standing

**BIT-GAIN 0.0000** this round (the +120.49 was banked last round; this round is its verification
hardening). Owned: the adjudication; banking the three-rung ladder. The experimentalist owned its
framing correction unprompted — noted with approval. **Not claimed:** extremality above `u = 8` as
more than measured-unchallenged; anything about supports 5–8 at `u = 16`; `u = 32` extremality.

**Dispatched (reused experimentalist, in order):** (1) **the level-2 extraction from the stored
3-sparse run** — the agent's own suggestion: the three-monomial family `αx^{15} + β'x^9 + βx^8` is
3-sparse, so the level-2 ladder's first data point (pinned product AND sum) is nearly free; this is
the step-problem's first measurement and decides what fills `(1/2−1/128, 1/2−1/256)`. (2) The
**pairs/misses tables** at `u = 16` for sparse, evaluation-type, and random `h` — ground truth for
the Pair Lemma. (3) The **degenerate-stem census** (`W₂` off the low-weight-error strata) — decides
whether the stem bound's hypothesis is generic. The 5-sparse `u=16` sweep is NOT commissioned —
14 h for a family the orbit analysis says cannot win (sparse pins at `j < b` miss orbits) is poor
spend until the Pair Lemma says otherwise.
