# THE PAIR LEMMA SPLITS: the RAW form is REFUTED by measurement, the EXACT form survives untested —
# and the confusion was MY specification error. The evaluation pin hits all 715 orbits (misses ≡ 0)
# with 4290 pairs: **on raw subset counts, PAIRS ≤ MISSES is false**, and 5/100 random spread-7
# syndromes fail too. But the evaluation pin's 4290 paired incidences collapse to ONE word of
# agreement 15 — the incidence identity says its LEVEL-EXACT pair count is zero — and my brief asked
# for raw `m_O` tables while my conjecture (`ORCH_the_orbit_transversal.md` §5) was stated for
# level-exact strata. **The wrong object was measured because I specified the wrong object.**
# Meanwhile: **the spread theorem is confirmed at 0 violations across the full 715-orbit
# transversal**, its hypothesis `(c_1, c_{b+1}) ≠ (0,0)` proven NECESSARY by the `t={4,5}` witness
# (`m_O = 16` full orbits exactly when both endpoints die), and the product pin measured as a
# **perfect transversal** (`m_O ≡ 1` on all 715 orbits). And **W₂ > 0 is generic** (200/200 random
# syndromes, typically tens), refuting my confinement prediction — the stem route holds only on the
# gap class, and the spread theorem, which supersedes it, carries the sector bound alone.
# **`δ* = 520191/2^{20}` is unaffected: it rests on the spread theorem's budget bound, not on the
# Pair Lemma, which was only ever the route to the SHARP shell value.**

*Adjudication of `EXPT_spread_holds_pair_lemma_fails.md` (214e043). **[M-x]** the agent's exact
tables. Banner patches to two of my notes included in this commit.*

---

## 1. THE SPREAD THEOREM: CONFIRMED, AND ITS HYPOTHESIS IS EXACT

Full 715-orbit transversal at `(u,q) = (16,17)`: `m_O ≤ spread(c)` in every row and in 100/100
random syndromes, with the ceiling ATTAINED (6 at spread 6, 7 at spread 7) — the theorem is sharp
and correctly implemented on both sides. **[M-x]** The instructive row: adjacent 2-sparse at
`t = {4,5}` has `c_1 = c_8 = 0` and realizes `m_O = 16` (full orbits) on the joint-vanishing
stratum `λ_3 = λ_4 = 0` — while `t = {1,2}` cannot, because `λ_b = ±∏B ≠ 0`. **The endpoint
hypothesis is not a convenience: it is exactly the condition forbidding the degenerate stratum, at
every spread.** The agent's formulation is banked verbatim. Also banked: the product pin measured
as a perfect transversal (`m_O ≡ 1`, 715/715 — the theorem's uniqueness mechanism made visible),
and the near-transversality of `t={1,2}` (`673 = 715 − 42` hit, zero pairs — transversal minus
vanishing strata, as the orbit analysis predicts).

## 2. THE PAIR LEMMA: WHAT DIED AND WHAT DIDN'T

**Died: the raw-count form.** On subset incidences, `PAIRS ≤ MISSES` fails — the evaluation pin
(715 hit, 0 missed, 4290 paired) and 5/100 random spread-7 syndromes are counterexamples. **[M-x]**
My dispatch predicted it would hold "in every row"; that prediction was wrong, and wrong for a
reason I already knew: the incidence identity (`N = Σ_w C(a_w,a)`) says raw incidences pile
multiplicity onto deep words — the evaluation pin's 4290 pairs are ONE word counted `C(15,·)`
ways. **Owned: I specified raw tables for a conjecture stated on level-exact strata.**

**Survived, untested: the exact-count form.** The conjecture that matters
(`ORCH_the_orbit_transversal.md` §5) is on level-exact words, where multiplicity is 1 and the
orbit bound applies to words directly. For the evaluation pin the exact level-1 count is zero (the
one word is deep); whether the 5 failing random syndromes also fail AFTER the exactness filter is
the actual open question and the next measurable.

**Status of consequences:** `δ* = 520191/2^{20}` never depended on the Pair Lemma — the budget
statements rest on the spread theorem (`≤ b·C(u,b)/u`, 4.87 bits under budget at rung 128) and the
ladder derivation. The Pair Lemma was the route to the SHARP shell value `C(u,b)/u`; its raw form
dying returns the sharp extremal conjecture to fully-open, exact-form-only.

## 3. W₂ IS GENERIC: the stem route narrows

Degenerate stems: gap syndromes `0` (as proved), evaluation `3003` (as expected), but **random
dense syndromes carry `W₂ > 0` in 200/200, typically 40–90.** **[M-x]** My confinement prediction
(essentially only near low-weight-error syndromes) is refuted. Consequence: the stem bound
`N ≤ C(u,b−1)/b + W₂(u−b+1)` is quantitatively useful only on stem-free classes (the gap class,
proved); as a generic tool it is superseded by the spread theorem, which needs no stem hypothesis.
The stem dichotomy itself (Möbius-linear completions) remains true and remains the right local
lemma; its global hypothesis does not hold broadly. Banner added to
`ORCH_the_spread_theorem.md` §5's stem-census prediction.

## 4. THE STATE OF THE UPPER HALF, RESTATED CLEANLY

| statement | status |
|---|---|
| `Λ ≤ spread(c)·C(u,b)/u`, endpoints live | **PROVED + measured sharp; hypothesis proved necessary** |
| rung-128 budget bound `Λ ≤ 2^{123.13} < 2^{128}` (main sector, base scale) | **stands on the spread theorem alone** |
| sharp shell value `Λ_max = C(u,b)/u` | **open; exact-form pair analysis is the route; raw form dead** |
| stem bound as generic tool | **retired (W₂ generic); valid on gap class** |
| `δ* = 520191/2^{20}` | **unaffected**; rests on spread theorem + ladder + joints J1–J3 |

## 5. Standing

**BIT-GAIN 0.0000.** No banked number moves. One proved theorem hardens with its hypothesis shown
exact; one conjectured lemma dies in the form measured — through my own specification error, owned —
and survives in the form that matters; one auxiliary route retires.

**Dispatched (reused experimentalist, one item):** re-run the pairs/misses table WITH the level-
exactness filter (a word counts only at its exact agreement level; `fast_lam.wd` already returns
levels): the evaluation row's exact-pairs should read 0, and the decisive cells are the 5 failing
random spread-7 syndromes — do their pairs survive exactness? Any exact-form violation refutes the
sharp shell conjecture itself and outranks everything. The 2-adic pair-direction profile (deferred
last round) rides along at one line of code.
