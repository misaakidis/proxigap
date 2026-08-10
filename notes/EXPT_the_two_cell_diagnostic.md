# **⚠ SUB-SUPPORT DOES NOT EXPLAIN `6 → 2`. The missing four words are not counted at a lower
# weight — they do not exist.** At `u=16`, level 2, supports `\{2,6\}` `(i,k)=(4,0)` and
# `\{1,5\}` `(i,k)=(5,1)`, at both `q = 769` and `q = 2081`, the argmax class has
# **exactly `2` consistent `6`-subsets, ALL of full support, `0` proper-subset cases, and
# `B_5 = B_4 = 0`.** There is no reservoir of deeper words to account for the gap.
# **So the reduction's overshoot at these two cells is not a level-accounting artefact, and the
# mechanism is wrong somewhere else** — which is the outcome the brief named as the more
# interesting one.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, full `8008`-subset
enumeration per class.*

## 1. The measurement

For each support, the projective class attaining the level-2 maximum was located with the `L2`
scanner, then **all `\binom{16}{6} = 8008` six-subsets** were tested against that class's syndrome
by exact Gaussian elimination over `𝔽_q`, and split by whether the solved error has full support
(weight exactly `6`, i.e. level 2) or a proper subset (weight `< 6`, i.e. a deeper level).

| `q` | support | `(i,k)` | **full support (level 2)** | **proper subset (deeper)** | total consistent | `B_5` | `B_4` |
|---|---|---|---|---|---|---|---|
| `769` | `\{2,6\}` | `(4,0)` | **`2`** | **`0`** | `2` | `0` | `0` |
| `769` | `\{1,5\}` | `(5,1)` | **`2`** | **`0`** | `2` | `0` | `0` |
| `2081` | `\{2,6\}` | `(4,0)` | **`2`** | **`0`** | `2` | `0` | `0` |
| `2081` | `\{1,5\}` | `(5,1)` | **`2`** | **`0`** | `2` | `0` | `0` |

> **Every consistent subset is a genuine level-2 word. Nothing is hiding at lower weight — the
> coset carries no words of weight `5` or `4` at all.** The predicted `6` is not `2` counted plus
> `4` misattributed; it is `2`, full stop, at both fields.

## 2. What this rules out and what it leaves

- **Ruled out:** the guess in the brief, that the missing `4` are words counted at lower weight.
  `B_5 = B_4 = 0` and the proper-subset column is `0` at all four cells.
- **Ruled out:** an accident explanation. The `2` is `q`-invariant across `769` and `2081`, exactly
  as in the previous round's table, so both the measured value and the shortfall are char-0 facts.
- **Left open:** why `\{2,6\}` and `\{1,5\}` reduce to base fibres of size `6` when only `2` lifts
  materialise. Note both are the cells with `k ∈ \{0,1\}`, i.e. the ones where the minor's second
  index sits at the very bottom of the window — `σ_{k+1}` is `σ_1` or `σ_2` there. Whatever fails,
  it fails at the low end of the window, not at the high end where the four correctly-predicted
  cells (`σ_1`, `σ_2/σ_1` twice, `σ_3/σ_2`) live. **That is a hint about where to look, not a
  diagnosis, and I am not proposing one.**

## 3. Item (2) not run

The `u=32` interior scan at `q=65537` — the parity-law test — was not reached. Two earlier
formulations of this diagnostic timed out (the naive version scans every projective class rather
than just the argmax, which is `q+1` times too much work), and locating the argmax first was what
made it affordable. **The `u=32` scan stands as the next measurement, unchanged**, and its
registered predictions — zero at odd `i−k`, `q`-invariance, interior maximum below `715` — are
untouched by this result.

## 4. Standing

**BIT-GAIN 0.0000.** One proposed explanation eliminated.

Owned: the **two-cell diagnostic** at `u=16`, level 2, supports `\{2,6\}` and `\{1,5\}`, at
`q = 769` and `2081` — `2` consistent `6`-subsets in every cell, **all of full support, none at
proper subsets, and no words at weight `5` or `4`** — establishing that the reduction's `6 → 2`
overshoot is not a level-accounting artefact.

**Not claimed:** any explanation for the overshoot; anything at `u=32`; that the two cells behave
the same way as each other for the same reason — they agree numerically, and both have small `k`,
but I have not tested whether that is causal.
