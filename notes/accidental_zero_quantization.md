# The quantized accidental-zero distribution — reproduced, given a mechanism, and deflated

Instrument note. Commission item 1, following R222 (`ccce663`), which registered — with
**no mechanism offered** — that at (n=16, t=6, q=2, p=97) the sporadic differences'
count of accidental syndrome zeros is

> `{0: 128, 1: 16, 3: 64, 4: 32, 6: 24}` — the values **2 and 5 absent entirely**

against a smoothly decaying null. "A distribution with holes in it is structure."

**Measurement, not adjudication.** No `corpus/`, `ROUTES` or `DEEP` edits; nothing here is
a claim. Files:

- `experiments/accidental_zero_quantization.py` — the instrument (~9 min)
- `experiments/accidental_zero_quantization_out.txt` — the full run
- `experiments/accidental_zero_quantization_manifest.json` — every statistic tagged
  `exact | lift_dependent | sampled`, every forward number `[G]`/`[O]`

```bash
cd experiments && python3 accidental_zero_quantization.py > accidental_zero_quantization_out.txt
```

---

## 0. Feasibility and pre-registration, both before any result

**Exhaustive and exact**: every colliding difference at every n = 16 cell, at **all 105
windows**, by bucketing all `sum_s C(16,s) = 39 203` subset syndromes and pairing the
disjoint ones. Every syndrome is exact `F_p`; every cyclotomic divisibility is exact
integer arithmetic; every orbit is an exact canonical form. **Nothing at n = 16 is sampled.**

**Sliced, stated first**: `(32,8,2,193)` is enumerated to half-support `s = |A∖B| ≤ 6`
(difference support ≤ 12) — 1 149 017 subset syndromes, 3 036 064 colliding differences.
`s = 7, 8` are **not delivered** (3.4e6 and 1.05e7 subsets). The predecessor's reach at this
cell was `s ≤ 5`; this run extends it by one. The n = 32 window null is 12 **sampled**
windows at `s ≤ 5`.

**Pre-registered dichotomy** (docstring, before any number): do the **holes persist**
across cells and primes (structure), or are they a **one-cell accident** (the null's own
verdict)? Either answer is the result.

**Pre-registered orbit sub-question**: are the holes orbit-size arithmetic, or do they
survive at the orbit level as real spectral quantization?

**Pre-registered three-way** (the mid-run addendum's candidate): holes explained by the
fold-degeneracy cascade / holes survive the cascade accounting / mixed.

---

## 1. Validation — printed first, all pass

| # | check | result |
|---|---|---|
| V1 | the published classifier gate at (16,6,2,97) | **168 block / 4520 sporadic — AGREE** |
| V2 | R222's distribution over distinct sporadic δ | `{0:128, 1:16, 3:64, 4:32, 6:24}` — **exact match** |
| V3 | (16,8,2,97) distinct sporadic δ | 288 — agrees with the banked count |
| V4 | two independent syndrome implementations | 0 disagreements |
| V5 | **the identity the sweep rests on** | `{aperiodic colliding balanced ternary, supp ≤ 2t}` = `{distinct sporadic differences}` — **identical sets, 264 = 264** |
| V6 | fast negacyclic `τ` vs exact polynomial division | 0 disagreements |

Pair-weighted, R222's statistic is `{0:1472, 1:96, 3:2128, 4:544, 6:280}` over 4520 pairs.

---

## 2. The invariance group — and a correction to the inherited one

Proved before use, then verified:

| map | effect on syndrome row r | fixes the accidental count? |
|---|---|---|
| translation `δ(x) → δ(x−1)` | `S_r ↦ z^r S_r` | **yes, row by row** — 0 failures / 4224 tests |
| sign `δ → −δ` | `S_r ↦ −S_r` | **yes, row by row** — 0 failures / 264 |
| unit twist `δ(x) → δ(c⁻¹x)` | `S_r ↦ S_{rc}` — rows **permuted** | **no** |

**The predecessor's group is the wrong group for this statistic.** `unit_part_distribution.md`
uses translation × twist × sign because those fix the *norm* `N_0`, which is twist-stable
(Galois permutes conjugates). The accidental-zero count is **window-relative**, and the twist
carries the window `{1..q}` to `{c, 2c, …, qc}`. Measured: **1848 of 1848** twisted images of
the 264 sporadic δ leave the sporadic set entirely, and all 1848 change the count.

What the twist *does* do is exact and is used: it carries a difference colliding on window
`W` to one colliding on `c⁻¹W` **with the same accidental count** (320/320 verified). That is
what identifies which of the 105 windows are copies of `{1,2}` — there are 8, and all share
the true window's hole set.

**So the sampling unit is the translation × sign orbit, of order dividing 2n.**

---

## 3. The mechanism — R222 offered none

### The shell law

A row `r` vanishes iff `z^r` is a root of the **integer** polynomial `δ̂(X) = Σ δ_x X^x`
mod p. The n-th roots of unity partition into **shells** by exact order,
`shell(e) = {r : n/gcd(r,n) = e}`, of size `φ(e)`. If the rational cyclotomic factor `Φ_e`
divides `δ̂` **over ℤ**, every row of `shell(e)` dies at once, in every characteristic. Put

> **`τ(δ) = { e | n, e > 1 : Φ_e | δ̂ over ℤ }`** — the char-0 kernel type

> **accidental zeros = `Σ_{e ∈ τ(δ)} |shell(e) ∖ window|`**

**Tested exhaustively on all 297 colliding balanced ternary differences at (16, q=2, p=97),
every support: 0 mismatches, and 0 individual zero rows outside the window that are not
char-0.** At n = 16, **every "accidental" zero is a characteristic-zero vanishing** — the
name is a misnomer there, and the only char-p-only vanishing in the whole population is the
collision itself. (Section 4e shows this is a fact about *this cell*, not a theorem.)

At n = 16 the shells are `{0}, {8}, {4,12}, {2,6,10,14}, odd`, so with window `{1,2}` the
addends are `1, 2, 3` and (for sporadics) the odd shell is forbidden:

| τ | accidental zeros | count (all 297) |
|---|---|---|
| `{}` | 0 | 144 |
| `{2}` | 1 | 16 |
| `{8}` | 3 | 64 |
| `{2,8}` | 4 | 32 |
| `{2,4,8}` | 6 | 32 |
| `{8,16}`, `{2,8,16}`, `{4,8,16}` | 10, 11, 12 | 4, 4, 1 — **all block** |

Two consequences, generated before measurement, **0 failures of 297** each:

- **(i)** `Φ_n | δ̂ ⟺ δ has period dividing n/2 ⟺ δ is BLOCK.` The top shell — the odd rows,
  and the largest — is available to the block class and **forbidden to sporadics**.
- **(ii)** at n = 16, `τ ⊇ {2,4,8} ⟺ X⁸−1 | δ̂ ⟺ the fold δ_x + δ_{x+8} vanishes identically`.

A **partial height theorem**, which is why part of this is forced rather than lucky:
`Res(δ̂, Φ_2) = δ̂(−1)` is an integer of absolute value at most `|supp δ| ≤ 16 < p`, so
`shell(2)` can *never* carry a char-p-only zero at any cell in this run. At p = 97,
`Res(δ̂, Φ_4) = (c₀−c₂)² + (c₁−c₃)² ≤ 128` and 97 is not a sum of two squares with both parts
≤ 8, so `shell(4)` is forced too. Shells 8 and 16 have **no** such bound.

### The same law in the fold basis — the commissioned candidate, confirmed

R159's level-`ℓ` object is `fold^ℓ(δ)`, whose norm is over `ℚ(ζ_m)`, `m = n/2^ℓ`. But
`fold^ℓ(δ)` is `δ` reduced mod `X^m − 1` and `Φ_m | X^m − 1`, so

> **level-ℓ norm = 0 ⟺ `Φ_{n/2^ℓ} | δ̂` ⟺ `n/2^ℓ ∈ τ(δ)`** — 0 failures over 1188 tests

Hence the cascade's row prediction *is* the shell law: level-ℓ degeneracy kills the rows
`≡ 2^ℓ mod 2^{ℓ+1}`. At n = 16: level 1 → `{2,6,10,14}` → `+3` outside the window; level 2 →
`{4,12}` → `+2`; level 3 → `{8}` → `+1`; level 0 → the odd rows, **block only**.

**And R159's own published number falls straight out.** Sporadic pairs whose level-1 norm
vanishes, regenerated from `τ` alone: **2952 of 4520 — R159 published 2952 of 4520, exactly**.
Pair-weighted, those are precisely the classes with accidental count in `{3,4,6}`:
`2128 + 544 + 280 = 2952`.

### The addendum's three tests

**(a) Row-position histogram.** Every class has a **single** position set — the class is not
a count that several patterns share, it *is* the pattern:

| class | rows carrying the accidental zeros | count |
|---|---|---|
| 0 | `[]` | 144 |
| 1 | `[8]` | 16 |
| **3** | **`[6, 10, 14]`** — exactly as the candidate predicted | 64 |
| 4 | `[6, 8, 10, 14]` | 32 |
| 6 | `[4, 6, 8, 10, 12, 14]` (every even non-forced row) | 32 |
| 10 / 11 / 12 | odd rows + evens — **block only** | 4 / 4 / 1 |

**(b) Fold-degeneracy cross-tab.** The map is **exactly** deterministic — but its domain is a
**SET of levels, not a depth**: degeneracy is *not* nested downward.

| degenerate levels | accidental zeros | distinct δ |
|---|---|---|
| `[]` | 0 | 128 |
| `[3]` | 1 | 16 |
| `[1]` | 3 | 64 |
| `[1,3]` | 4 | 32 |
| `[1,2,3]` | 6 | 24 |

Level 1 occurs without level 2 (64 δ) and level 3 without level 1 (16 δ). So
"depth → count" is **not** a function; "level SET → count" is exactly one.

**(c) Odd-row accidentals.** Sporadic: **0**. Block: **63** (seven each — all eight odd rows
but the window's row 1). At n = 16 the sporadic zero is forced by consequence (i) plus the
cell-specific absence of char-p zeros. **Only the first clause generalises** — see 4e.

---

## 4. The sweep

### The commissioned null is degenerate, and that was checked before it was run

> **Theorem.** `δ` is a difference of two t-subsets in one fibre ⟺ `δ` is balanced ternary
> with support ≤ 2t and the q window rows vanish.
> (⇒) is the fibre's definition. (⇐) put `A' = {δ = +1}`, `B' = {δ = −1}`; balance gives
> `|A'| = |B'| = s ≤ t`; adjoin any common `C` of size `t − s`.

So **conditioning a matched-support balanced ternary vector on window-collision reproduces
the object under study.** Verified as V5 (264 = 264, identical sets). It was run anyway, as
commissioned, with acceptance counts:

| cell | draws | accepted | rate | `p^-q` | aperiodic | value set |
|---|---|---|---|---|---|---|
| (16,6,2,97) | 300 000 | 23 | 7.7e−05 | 1.06e−04 | 22 | ⊆ sporadic's |
| (16,8,2,97) | 300 000 | 42 | 1.4e−04 | 1.06e−04 | 22 | ⊆ sporadic's |
| (16,4,2,193) | 300 000 | 4 | 1.3e−05 | 2.68e−05 | 3 | ⊆ sporadic's |

Every accepted sample lands inside the sporadic set. **The null is the object.**

### The replacement: the random-window null, exhaustive over all 105 windows

Same n, p, q, support cap, aperiodicity filter, same exhaustive enumeration — colliding on a
**different** q-subset of the rows. Identical forced-row budget, so the count is taken over
the same `n−1−q` rows.

| cell | sporadic δ | orbits | value set | **hole set** | block δ (acc) |
|---|---|---|---|---|---|
| (16,6,2,97) | 264 | **18** | `[0,1,3,4,6]` | **`[2,5]`** | 6 (`{10:4, 11:2}`) |
| (16,8,2,97) | 288 | **20** | `[0,1,3,4,6]` | **`[2,5]`** | 9 (`{10:4, 11:4, 12:1}`) |
| (16,4,2,193) | 16 | **1** | `[4]` | `[0,1,2,3]` | 6 |
| (16,6,2,193) | 64 | **5** | `[3,4,6]` | `[0,1,2,5]` | 6 |
| **(32,8,2,193)** `s≤6` | **3 036 064** | **94 933** | `[0…15]` | **`[]` — none** | 412 |

The block class is a total separator at every n = 16 cell: its accidental counts (10, 11, 12)
are disjoint from the sporadic ones (0–6), because it owns the odd shell.

**The window null's verdict:**

| cell | windows with a nonempty sporadic set | **of those, with holes** | true window's holes |
|---|---|---|---|
| (16,6,2,97) | 101 | **77 (76.2 %)** | `[2,5]` |
| (16,8,2,97) | 101 | **77 (76.2 %)** | `[2,5]` |
| (16,4,2,193) | 77 | **77 (100 %)** | `[0,1,2,3]` |
| (16,6,2,193) | 93 | **81 (87.1 %)** | `[0,1,2,5]` |

At n = 32, 10 of 12 sampled windows have holes at `s ≤ 5`; the true window's `s ≤ 5` hole at
13 is **filled** by the `s = 6` objects.

### 4e. The char-p residual — where the shell law stops being exact

At n = 16 the shell law had 0 mismatches over 297 objects in **24 orbits**, where the annealed
expectation was only ~2.7 coincidences. At `(32,8,2,193)`:

| | |
|---|---|
| orbits | 94 933 |
| orbits carrying a char-p-only zero | **8 097 (8.5 %)** |
| char-p-only zero rows `[O]` | **8 508** |
| annealed prediction `[G]` = orbits·29/p | 14 265 (within 2×) |
| residual rows by shell | `{8: 625, 16: 568, 32: 7315}` |
| **of those on ODD rows (shell 32)** | **7 315** |

Shells 2 and 4 contribute **zero** — exactly as the height theorem forces. **The residual the
addendum reserved exists — at n = 32, not at n = 16 — and it is ordinary chance, measured
against the rate chance predicts.**

---

## 5. Orbit resolution

| cell | distinct δ | orbits | mean orbit size (2n) | gcd of δ-level counts |
|---|---|---|---|---|
| (16,6,2,97) | 264 | 18 | 14.67 (32) | **8** |
| (16,8,2,97) | 288 | 20 | 14.40 (32) | 16 |
| (16,4,2,193) | 16 | 1 | 16.00 (32) | 16 |
| (16,6,2,193) | 64 | 5 | 12.80 (32) | 16 |
| (32,8,2,193) | 3 036 064 | 94 933 | 31.98 (64) | 16 |

- **δ-level** `{0:128, 1:16, 3:64, 4:32, 6:24}` → **orbit-level** `{0:8, 1:1, 3:4, 4:2, 6:3}`.

**Answer to the orbit sub-question, both halves.** R222's flagged divisibility by 8 is
**orbit arithmetic and nothing else**: the counts are sums of orbit sizes, every orbit size
divides 2n, and the free orbits have size exactly 2n. But orbit arithmetic **cannot create or
destroy a value** — every member of an orbit carries the same count — so the *set* of realised
values is identical at both levels and the holes survive the collapse **trivially**. What the
collapse does is price them: **the sample size is 18–20 orbits, not 264–4520 differences.**

---

## 6. The verdict on the pre-registered dichotomy

> ### THE HOLES DO NOT PERSIST.

They are present at all four n = 16 cells at both primes, and they **close completely** at the
one cell with a large population: `(32,8,2,193)` at `s ≤ 6` realises **every** value 0–15 with
no hole anywhere, over 3 036 064 differences in 94 933 orbits. The same cell at `s ≤ 5`
(228 144 δ, 7 142 orbits) still has one hole, at 13, and that hole is filled by the `s = 6`
objects. **The holes shrink monotonically as the population grows** — the signature of a small
sample, not of a spectrum. And an exhaustively enumerated, matched, collision-conditioned null
produces holes in 76–100 % of windows.

Three things are nonetheless true, and separating them is the point:

1. **The coarse quantization is real and has an exact mechanism.** The count is
   `Σ_{e∈τ} |shell(e) ∖ window|`, a sum of a fixed small multiset of shell sizes. At
   `(16,·,2,·)` the addends are `1, 2, 3` and the odd shell is forbidden to sporadics, so the
   only reachable values are the subset sums of `{1,2,3}` = `{0,…,6}` — **half the 13-row
   range is unreachable by construction**. At n = 32 the addends are `{1,2,4,7}`, reaching 14,
   which is the second reason the holes close there.
2. **The shell law is exact at n = 16 and only approximate at n = 32** (4e). R222's word
   "accidental" is a misnomer at n = 16 and accurate at n = 32. The n = 32 value set even
   **exceeds** the char-0 achievable maximum (15 > 14) for exactly this reason.
3. **The specific holes at 2 and 5 are the two subset sums needing `Φ_4` without `Φ_2`.**
   Exact identity: for balanced δ, `Φ_4 | δ̂` forces `c₀ = c₂`, `c₁ = c₃` and `Σc_j = 0` for the
   residue sums `c_j = Σ_{x ≡ j mod 4} δ_x`, hence `c₁ = −c₀` and `δ̂(−1) = 4c₀`. So
   `Φ_2 | δ̂ ⟺ c₀ = 0`, and `τ = {4}`-without-`Φ_2` needs `c₀ = c₂ = −c₁ = −c₃ ≠ 0`. Realised
   by **1** object out of 297 at (16,2,97) — a block difference. With 18–20 orbits as the real
   sample size, its near-absence carries almost no information.

**Three-way verdict on the commissioned candidate: HOLES EXPLAINED BY THE CASCADE**, with one
honest exception. Said plainly, as the addendum asks: **the quantization deflates to R159's
fold absorption read row-wise.** Two corrections — the cascade is indexed by a *set* of levels
rather than a depth, and the odd-row residual it reserved is empty at n = 16 but **nonempty at
n = 32**, where it is chance at the annealed rate.

---

## 7. Forward-validation tables

**The wall, named.** Given an observed accidental-zero *count* there is no route back to the
difference: the count is `|union of shells ∖ window|`, so the fibre over a count is an entire
τ-class — 128 δ at the original cell's 0-class alone. Every law below is generated forward
from quantities that are **not** the syndrome zero pattern. **13 of 14 hold as generated.**

| law | generated from | `[G]` | `[O]` | |
|---|---|---|---|---|
| F1 | `τ(δ)` alone, never the syndrome | 297 | 297 | OK |
| F2 | the period of δ (block ⟺ `Φ_n \| δ̂`) | 297 | 297 | OK |
| F3 | the fold of δ (`τ ⊇ {2,4,8}`) | 297 | 297 | OK |
| F4 | the invariance theorem 2(a),2(b) | 4488 | 4488 | OK |
| **F5** | **R159's level-1 norm, published** | **2952** | **2952** | **OK** |
| F6 | shell(n) odd + no char-p ⟹ 0 odd (n=16) | 0 | 0 | OK |
| F6b | block carries 7 odd rows each | 63 | 63 | OK |
| F7 ×4 | char-0 achievable set, n = 16 cells | `[0…6]` | subsets | CONTAINED |
| **F7** | **char-0 achievable, (32,8,2,193)** | `[0…14]` | `[0…15]` | **EXCEEDED — the char-p residual** |
| F8 | orbit sizes divide 2n | 30 | 30 | OK |
| F9 | annealed char-p rate at n = 32 | 14 265 | 8 508 | within 2× |

F7's single failure is the run's most informative row: the observed value set at n = 32
**exceeds** what char-0 structure can produce, which is the residual of 4e stated as a law.

---

## 8. Feasibility limits — not delivered, named rather than approximated

(a) **n = 64 and beyond** — the `s ≤ 6` slice alone is 7.4e7 subsets.
(b) **q > 2** — every cell here has a 2-row window. The shell arithmetic *predicts* the
achievable value set for any window and that prediction is printed, but it is not measured.
(c) **The cells are nested, not independent.** At a fixed prime the only difference between t
values is the support cap, so (16,4) ⊂ (16,6) ⊂ (16,8). The p = 97 cells are **one** family.
(d) **The orbit count is the sample size** — 1 to 20 at n = 16. No distributional test over
seven possible values has power there. The verdict rests on the **mechanism** being exact, not
on a test.
(e) **Two primes only**, both ≡ 1 mod 16 as admissibility forces. Nothing is claimed about
primes where the n-th roots of unity are not all in `F_p` — there the shells would be Frobenius
orbits and the whole picture changes.
(f) **The n = 32 mechanism check is over orbit representatives**, which is complete because τ
and the zero-row set are orbit invariants (§2) — but it is a different statement from an
all-pairs check.
(g) **The annealed char-p rate of 4e is a heuristic, not a theorem.** It treats each non-window
row as an independent uniform draw in `F_p`, which the rows are not. Reported to an
order of magnitude and no finer.
(h) **No soundness, route or corpus consequence is drawn.**

### The one thing a future round might still want

`(32,8,2,193)` at `s = 7, 8`, and a third prime at n = 32. Everything in §6 that rests on the
n = 32 cell rests on a `s ≤ 6` slice of it. The slice is monotone — it removes whole objects
and never distorts one — so the *filled* value set can only stay filled; but the orbit counts
and the residual rate would both move.
