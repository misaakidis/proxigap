# The guessed prize proof: a conductor descent whose loss saturates — and the tower that exhibits it

*2026-09-18, branch `claude/prize-proof-continuation-itiwt2`. Harness
`experiments/ns1003fu_tower.py` (`PASS U1–U8`, 45 s, stdlib, exact integer arithmetic; `--long` re-derives the `h = 2048` rung in ~6 min).
Asked to guess the prize proof and backtrack. Yesterday's round refuted `(DEPTH2)` (`v < 3h`) with a
witness at `h = 128` and left the obvious question open: **if not 3, what?** While guessing I found
that the witness is not an isolated point. It is rung `k = 7` of a self-similar tower with an exact
closed-form law, and the law answers the question.*

## 1. The tower

Lift the refuting witness by its own shape — `V_h = [0,h) ∖ \{0, h/2\}`,
`F_h = \{h/8,\ 3h/8\} ∪ \{v \text{ odd} : h/2 ≤ v < h\}`, layer `j = h/2 − 1`. Every member is
pair-free, at an interior layer, with a **nonzero** record. Exactly:

| `h` | `k` | `v` | `v/h` | trunk `h(k−1)/2` | residual `13h/4 − 12` | branch |
|---|---|---|---|---|---|---|
| 8 | 3 | 8 | 1.0000 | **8** | 14 | trunk |
| 16 | 4 | 24 | 1.5000 | **24** | 40 | trunk |
| 32 | 5 | 64 | 2.0000 | **64** | 92 | trunk |
| 64 | 6 | 160 | 2.5000 | **160** | 196 | trunk |
| 128 | 7 | 384 | 3.0000 | **384** | 404 | trunk |
| 256 | 8 | 820 | 3.2031 | 896 | **820** | residual |
| 512 | 9 | 1652 | 3.2266 | 2048 | **1652** | residual |
| 1024 | 10 | 3316 | 3.2383 | 4608 | **3316** | residual |
| **2048** | 11 | **6644** | 3.2441 | 10240 | **6644** | residual — **predicted, then measured** |

> ### `v \;=\; \min\bigl(\,h(k−1)/2,\ \ 13h/4 − 12\,\bigr)` — exact at all **nine** conductors, `h = 8 … 2048`.

Two branches: a **trunk** linear in the number of folds, and a **residual** affine in `h`, with the
minimum deciding and the crossover between `k = 7` and `k = 8`. That is §104's trunk-versus-residual
crossing — *"the two cross at depth 5 — that is why the fifth fold — and from depth 6 the residual
decides"* — now at the level of the whole record rather than the band.

At `h = 256` the valuation is confirmed by two independent methods: the `π`-adic routine gives
`820`, and coefficient divisibility gives `2^3 ∥ e_j` — i.e. `⌊v/h⌋ = 3` — agreeing.

### `[X]` The trunk branch is already in the repository — and was wrongly retracted

`THE_ONE_OPEN_PROBLEM_20260916.md:78-81` states the trunk law and marks it **refuted**:

> *"`[X]` The first four points fit `v_max = h(k−1)/2 = (h/2)(\log_2 h − 1)` **exactly** — 8, 24, 64,
> 160. That law predicts `384` at `h = 128`, i.e. depth 3 … The measured value is `324`.
> **Refuted**, and recorded rather than deleted. Four points and a perfect fit are not evidence."*

The tower reproduces `8, 24, 64, 160` exactly — and at `h = 128` it gives **`384`, the very value the
law predicted**. The `324` that refuted it was a **one-start greedy climb**, i.e. a lower bound; the
same note concedes this at `:93` (*"the single `k = 7` point that broke it was a one-start greedy
lower bound"*). The climb missed the maximum by `60`, and §106(d) had the `384` witness nine days
earlier.

> **The `[X]` at `:78-81` is itself wrong. The trunk law stands for `k = 3 … 7` and must be
> un-retracted.**

**What §3a got right.** It asked whether the law *resumes* at `k = 8`, where it would give
`896 = 3.5h`, and concluded it does not. Correct — the tower gives `820`. The **residual** branch is
what takes over. That also answers §3's own worry that the law *"would have made the depth grow like
`\log h`"*: the trunk would; the residual caps it at `13/4`, so **the depth does not grow like
`\log h`**.

### Why this explains yesterday's refutation

The trunk branch reaches **exactly `3h` at `k = 7`**: `128 · 6/2 = 384 = 3 · 128`. And `k = 7` is the
conductor where the refuting witness lives. `(DEPTH2)` guessed the constant is `3`; `h = 128` is the
unique conductor at which the trunk law touches `3`. It did not fail there by accident — it failed
at the first conductor where it *could*.

### These are new records

Every general search banked in the repository is a greedy climb topping out near `2.53h`. The tower
is deeper at four conductors:

| `h` | banked climb | tower | gain | banked `v/h` | tower `v/h` |
|---|---|---|---|---|---|
| 128 | `324` | `384` | `+18.5 %` | 2.5312 | 3.0000 |
| 256 | `644` | `820` | `+27.3 %` | 2.5156 | 3.2031 |
| 512 | `1284` | `1652` | `+28.7 %` | 2.5078 | 3.2266 |
| 1024 | `2564` | `3316` | `+29.3 %` | 2.5039 | 3.2383 |

Climbs cited from `THE_ONE_OPEN_PROBLEM_20260916.md:122-124, :137-138` and
`LITERATURE_AND_GEXPANSION_20260916.md:197-198`, not re-derived. Outside §106(d)'s `h = 128`
enumeration these are **the only `v ≥ 3h` values known in the repository**.

## 2. `[X]` `(D)` — this section is WRONG, and corrected in `DERIVING_THE_TOWER_LAW_20260918.md`

> **`[X]` Withdrawn the same day.** This section claimed *"`(D)` is attained with equality at four
> consecutive conductors"* and concluded `(D)` **cannot be improved**. Both halves are wrong. The
> table below tests the recursion `v_h = 2v_{h/2} + h/2` between consecutive **tower members**;
> `(D)`'s right-hand side uses the **even-class factor `A`**, a different set (the tower member at
> `h/2` carries the odd flips, `A` does not). They agree at `h = 32, 64` and diverge at `h = 128`
> (`A` gives `154`, the tower member `160`). And **`(D)` is not tight — it is FALSE**: violated by
> `12` at `h = 128` and by exactly `h/4` at `h = 256, 512, 1024`
> (`experiments/ns1003fv_derivation.py`, V4). Ledger #33 is now a refutation, not an open problem.
> The recursion below stands as measured; only its identification with `(D)`, and the "tight"
> conclusion, are withdrawn.

## 2. The tower-to-tower recursion ~~— `(D)` is attained~~

> **`(D)`** `v_h ≤ 2·v_{h/2} + h/2` — `DESCENT_INEQUALITY_CONJUGATION_20260912.md:16`

`THE_OCTAVE_CHAIN:2920` records it as *"`33 668` confirming sections and **no mechanism**"*, with the
obvious dominance derivation `[X]` retracted at `:2913`. On the tower:

| `h` | `v_h` | `2v_{h/2} + h/2` | slack |
|---|---|---|---|
| 16 | `24` | `24` | **0 — equality** |
| 32 | `64` | `64` | **0 — equality** |
| 64 | `160` | `160` | **0 — equality** |
| 128 | `384` | `384` | **0 — equality** |
| 256 | `820` | `896` | 76 |
| 512 | `1652` | `1896` | 244 |
| 1024 | `3316` | `3816` | 500 |

> The tower's own step is exactly `+h/2` at four consecutive conductors (`k = 4,5,6,7`).
> `[X]` This is **not** a statement about `(D)`; see the banner above.

`[X]` *The paragraph that stood here concluded that `(D)` cannot be improved. Withdrawn — see the
banner. What `:2913`'s retraction of the "obvious derivation" was really pointing at is now clear:
the record is set by **cancellation among the deepest terms**, not by domination, and that is also
why `(D)` itself fails.*

## 3. The loss saturates — this is the guessed mechanism

`c(h) = v_h − 2v_{h/2}`, the actual loss per octave, against `(D)`'s allowance `h/2`:

| `h` | `c(h)` | `(D)` allows `h/2` | `c(h)/h` |
|---|---|---|---|
| 16 | `8` | 8 | 0.5000 |
| 32 | `16` | 16 | 0.5000 |
| 64 | `32` | 32 | 0.5000 |
| 128 | `64` | 64 | 0.5000 |
| 256 | `52` | 128 | 0.2031 |
| 512 | **`12`** | 256 | 0.0234 |
| 1024 | **`12`** | 512 | 0.0117 |
| **2048** | **`12`** | 1024 | 0.0059 |

The loss rides `(D)`'s ceiling exactly while the trunk decides, then collapses to a constant. And the
gap to `13h/4` is **exactly `12`** at all three residual-branch conductors. If `c` stays at `12`, then
`v = 13h/4 − 12` for every `h` in that branch, so `v/h → 13/4` **from below** and `v < 13h/4 < 4h`
always.

## 4. The guess, and the backtrack

> ### The prize proof is a conductor descent whose loss saturates.
> **(G1)** the tower-to-tower recursion `v_h ≤ 2v_{h/2} + h/2` — `[X]` **not** `(D)`, which is false.
> **(G2)** it is an equality at `k = 4,5,6,7`, and then the loss **saturates**.
> **(G3)** A constant loss makes the increments summable, so `v/h → 13/4` and `v < 4h`.
> **(G4)** `v < ∞ ⟹ e_j(T) ≠ 0`, which is `(K1)`.

**The corrected keystone replacing `(DEPTH2)` is `v(e_j(T)) < 4h`** — it carries `(K1)` by exactly
the argument `(DEPTH2)` was going to use, and unlike `(DEPTH2)` it is consistent with every
measurement in the repository.

| link | status |
|---|---|
| **(L1)** `(D)` itself | **`[X]` REFUTED** the same day — violated by `12` at `h = 128` and by `h/4` at `h = 256, 512, 1024` (`ns1003fv`, V4). Its six sub-lemmas in `DESCENT_INEQUALITY_CONJUGATION_20260912` are untouched; the inequality they were reducing is false |
| **(L2)** the closed-form law | trunk **banked and wrongly `[X]`-ed**, un-retracted here; residual **new**; the pair exact at nine conductors |
| **(L3)** ~~`(D)` is tight~~ | **`[X]` WITHDRAWN** — the test was of the tower-to-tower recursion, not of `(D)` |
| **(L4)** the loss saturates | **THE GAP** — three data points (`c = 12` at `h = 512, 1024, 2048`), one of them a prediction made in advance and then confirmed |
| **(L5)** the tower is **not** the maximum | **Established against the guess** — see §5 |
| **(L6)** `(T)` transversality | §106(c) `:2598`'s named gap, unchanged: *"a system of forms of full rank can still have a common zero … a proof of (T) in general is the missing structural piece"* |

**What the backtrack buys.** On this family `(K1)` reduces to *one bounded quantity* — the descent
loss `c(h)`. That is a far smaller brief than "prove `(K1)`".

**The prediction, made and then tested.** At `h = 2048` the residual branch predicts
`v = 13·2048/4 − 12 = 6644`, i.e. loss `c = 12` again. Computed from scratch in exact arithmetic
(353 s): **`v = 6644`. Confirmed**, with `c = 12` for the third consecutive octave. So (G2)'s
saturation now has three confirmations, not two, and the law holds at four residual-branch
conductors (`256, 512, 1024, 2048`).

## 5. Scope — the tower is not the maximum

This must not be blurred, and the harness asserts it against the guess rather than for it:

- **At `h = 16` the global maximum is `30 = 1.875h`**, over all `14 348 906` fold-injective `T` and
  every layer, **exhaustively** (`THE_ONE_OPEN_PROBLEM_20260916.md:147-154`). The tower gives `24`.
- **At `h = 128` §106(d) sampled valuations `384…406`.** The tower gives `384` — the *bottom* of that
  band.

So `13h/4` is **this tower's limit, not a proved bound on `v`**. Nothing here claims a global maximum
at any conductor, and (G3) is a statement about the tower until someone shows the tower is extremal.

## 6. `[X]` Corrections owed — three mine, one the repo's

**Mine, `notes/DEPTH2_IS_FALSE_20260917.md` (yesterday):**

- **`:125` cites "§103(b)". It is §106(b)** — `PRIZE_PROOF_NS1003_20260907.md:2596`. §103 is a
  different section (residual cancellation and the prime).
- **"the missing input is rank accumulation across rungs" names the wrong half.** §106(c) `:2598`
  splits it explicitly: the rank law is *"the provable half"*; the gap is **`(T)` transversality** —
  *"at the exhausting rung the accumulated conditions have no common zero … Rank exhaustion makes
  this generic … **but not a theorem**."* I named the provable half as the gap.
- §106(c) also already says *"the antipodal pair shows that rungs 1–2 alone do not exhaust"* — it had
  flagged the family that went on to refute `(DEPTH2)`.

**The repo's, corrected in place** — `THE_ONE_OPEN_PROBLEM_20260916.md:78-81`: the `[X]` on the
trunk law is withdrawn, per §1 above. Its `k = 7` prediction of `384` is right; the `324` that
refuted it was a greedy lower bound.

**Mine, `notes/THE_CASCADE_CEILING_20260917.md` §2:** the "observed max `v` (cited)" column gives
`9, 16, 30, 72, 160` at `h = 4, 8, 16, 32, 64`, attributed to `THE_ONE_OPEN_PROBLEM §3`. That note
gives `3, 8, 24, 64, 160` as the maxima and `9, 16, 24, 32, 32` as the **slack to `3h`**. **I read
across two rows**: `9` and `16` are slack values, not maxima, and `72` at `h = 32` appears nowhere.
The octave column derived from them is wrong.

**The repo's, flagged not fixed** (the `corpus/` hold is on): `(D)`'s confirming-section count is
**`33 868`** in `corpus/graph/claims/padic.json:781` and `corpus/views/ATLAS.md:1071`, but
**`33 668`** in `THE_OCTAVE_CHAIN.md:2329, :2938`.

## Fence

U1–U8 are **exact integer arithmetic** on **one family** at nine conductors; `h = 256` is
cross-checked by two independent valuation methods, and `h = 2048` is recorded from a separate
353 s run of the same code path, re-derivable with `--long`. The closed-form law of §1 is **measured, not
proved** — seven points, one family, no derivation. §2's equality is three data points. §3's
saturation is **three data points**, one of them predicted in advance and then confirmed. §5 is a limitation **established
against** the guess: the tower is not extremal at `h = 16` (exhaustive) nor even within its own fold
at `h = 128` (§106(d)'s sample), so `13h/4` bounds nothing yet. The banked climbs in §1 and the
`(D)`, §104, §106(b), §106(c) quotations are **cited from the given lines, not re-derived**. Nothing
here proves `(K1)`, `(D)`, `(2D)`, `(T)` or the corrected keystone `v < 4h`; nothing touches `δ*`;
nothing is banked in `corpus/` — the count discrepancy in §6 is **flagged, not corrected**. Per the
standing caveat (`UP_LOCUS_REFUTED_20260915` §3(c)), even `(K1)` would not by itself finish prize
safety.

**The prize is not proved.**

---

## Addendum, same day

`notes/DERIVING_THE_TOWER_LAW_20260918.md` **derives** the residual branch of §1's law:
`v = 2(5h/4 − 6) + h/2 + h/4 = 13h/4 − 12` — twice §84's ground state one conductor down, plus
`D3`'s unique shallow index of the rigid odd factor, plus an excess of `h/4` which is the one term
still only measured. It also refutes `(D)` and withdraws §2 above.
