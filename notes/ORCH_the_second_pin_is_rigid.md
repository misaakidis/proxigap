# **SUPERSEDED IN PART (`ORCH_the_tower_theorem.md`): the measured level-2 record `32` was an
# artifact of `q ≈ u` (all measurements sat at `u=16, q=17`, where `C/u²` and `C/(uq)` coincide).
# Sweeping `q` at fixed `u` collapses the maximum to `7 = C(8,3)/8` for every `q ≥ 257` — the
# rung-8 shell count — and the collapse is now a theorem, not a measurement: level-2 at rung `u`
# equals the level-1 shell at rung `u/2`, attained on lifts. The "monomial surprise" of §1 is
# explained and retired: that family is 100% mod-`p` accident (Theorem A parity) and reads `0` at
# every `p ≥ 97`. §3's candidate `δ*` is unaffected and better supported.**
#
# THE SECOND PIN IS RIGID, AND `δ*` ACQUIRES A SHARP CANDIDATE: **`δ* = 520191/2^{20}
# = 0.49609375 − 2^{−20}` — one lattice step below the 256-rung.** The level-2 measurement is
# decisive: exhaustive over all 17 192 3-sparse classes at `u = 16`, **the two-pin (level-2) maximum
# is 32 ≈ the crystal count `C(7,4) = 35` — 15.6× BELOW the one-pin shell `C(16,6)/16 = 500.5`.**
# The product pin is free, the sum pin is Lam–Leung-rigid, exactly as derived — so the interval
# `(1/2−1/128, 1/2−1/256)` fills only at crystal scale (`≈ 2^{123}` at the prize, under budget), and
# the shell at the 256-rung is the first crossing. My own toy measurement adds the two joints: **the
# lifted gap word admits ZERO words above the shell radius** (partial-fibre exactness holds upward at
# `(16,8,2)`), and — owned honestly — **9 ≠ 7 words AT the shell radius**: two non-aligned words
# coexist with the seven lifts. The lift bound is a lower bound with an O(1) correction, not the
# count. Plus one structural surprise from the agent: **at level 2 the optimum is attained by a pure
# monomial (`x^{10}`)** — the second pin removes exactly the freedom the first pin exploited.

*Adjudication of `EXPT_the_second_pin_is_rigid.md` (bc968d4) + my lift-exactness measurement this
round. **[M-x]** agent's, **[M]** mine, **[P]** proved earlier.*

---

## 1. THE LEVEL-2 RESULT — banked

At `(n,k,q) = (16,8,17)`, exhaustive over all 3-sparse syndrome classes: **level-2 max
(agreement exactly `k+2`) = 32**, with the level-1 control in the same run reproducing `715` exactly
(so the 15.6× collapse is real, not normalisation). **[M-x]** Against the derivation
(`ORCH_the_product_pin.md` §3-adjacent, `ORCH_the_orbit_transversal.md`): level-2 imposes product
AND sum pins; product free (group), sum rigid (Lam–Leung). Predicted crystal scale ≈ `C(7,4) = 35`;
measured `32`. The argmax supports are **antipodal-heavy but not saturated** (27/32 with ≥1 pair,
max 3 never achieved) — vanishing sums *generated* by pairs without being *forced* onto them, the
correct Lam–Leung signature at composite length. **[M-x]**

**The monomial surprise.** The level-2 optimum is attained by the 1-sparse syndrome `x^{10}` (tied
by the three-monomial family — the extra parameters buy nothing), the opposite of level 1 where the
2-sparse pin strictly beats every monomial (`715` vs `672`). Reading: the second pin consumes
exactly the angular freedom the first pin exploited; what remains is the monomial's evaluation-free
core. Worth a derivation — queued as an analytical item, not banked as understood.

## 2. THE LIFT JOINTS — my measurements

At `(n,u,h) = (16,8,2)`, `q = 97`, lifted gap word `F = αx^{14} + βx^8`: **[M]**

- **Words with agreement `≥ 11`: ZERO** (all 4368 11-subsets checked). No partial-fibre words above
  the shell radius — upward exactness holds at this cell.
- **Distinct words at agreement `≥ 10`: 9, not 7.** Two words agree on 10 points NOT arranged as
  five full fibres. **The lifted count `C(u,ρu+1)/u` is a strict lower bound at fold rungs; the true
  count carries a non-aligned correction (`9/7 ≈ 1.29` here).** No banked number moves (the
  refutation of the old `δ*` needed only the lower bound), but the extremal conjecture AT FOLD RUNGS
  must be stated with this correction — the exact-shell form is a base-scale (`h = 1`) statement.

## 3. THE SHARP CANDIDATE

Assembling: at the prize instance, for `δ` in the bracket interior `(1/2−1/128, 1/2−1/256)`, words
need agreement in `(129g, 130g)` — partial-fibre configurations (measured absent at toy scale for
the shell word) or base-level-2 lifts (measured crystal-scale ⟹ `≈ 2^{123}` at `u = 256`, under
budget). At `δ = 1/2−1/256` the shell (`2^{243.66}`) crosses. Hence:

> **Candidate: `δ* = 520191/2^{20} = 0.4960927963256836`** — the largest `δ` with `Λ ≤ ε*|𝔽|`, one
> `1/n`-step below the 256-rung. Open joints, named: **(J1)** partial-fibre absence at scale — no
> family exceeds `2^{128}` at agreement `129g + r`, `0 < r < g` (toy evidence: zero such words for
> the shell word; two-sided proof needed over ALL words); **(J2)** the level-`j` ladder stays under
> budget through the interval (level-2 measured rigid; levels `3..` more pins, more rigidity,
> plausible but unproven); **(J3)** the O(1) non-aligned correction at the rung does not compound
> with `u`.

The two-sided challenge's answer, if J1–J3 hold: `δ*` is pinned to the unit, and the remaining
mathematics is the shell upper bound (PAIRS ≤ MISSES) plus the three joints.

## 4. Standing

**BIT-GAIN 0.0000.** No banked number moves; the bracket `[1/2−1/128, 1/2−1/256)` sharpens to a
unit-precision candidate at its top, conditional on J1–J3.

Owned: the adjudication; the two lift-joint measurements including the honest `9 ≠ 7`; the sharp
candidate with its three named joints; the monomial surprise flagged for derivation. **Not
claimed:** the candidate as a result (J1–J3 open); level-`j ≥ 3` rigidity; the non-aligned
correction's `u`-scaling; any derivation of the level-2 monomial optimum.

**Dispatched (reused experimentalist):** (1) items 2–3 of the prior brief (pairs/misses tables via
`fast_lam.wd` + the 715-orbit enumeration, degenerate-stem census); (2) NEW: the structure of the
two non-aligned agreement-10 words at `(16,8,2)` — syndrome class, orbit position, and whether they
generalise (count non-aligned words at `(32,16,2)` for the lifted shell word — decides J3's
direction); (3) the J1 probe at `(32,16,2)`: any words with agreement `9·2+1 = 19`..`> 18` for the
lifted word — the partial-fibre absence one cell up.
