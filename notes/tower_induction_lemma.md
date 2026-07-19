# Tower induction: the lifting enhancement, measured — shape survives, one channel missing

*2026-07-19. Executes the first experiment of the revised proof shape (findings
§14): measure the per-level lifting enhancement across many primes and several
levels, as a **distribution**, with order-statistic discipline.
`experiments/tower_lifting_enhancement.py`.*

---

## 1. The quantity

With `φ: μ_s → μ_{s/2}`, each folded pair has `8·8 = 64` preimages and `y ≡ 0`
holds exactly when the fold matches, so `#{(A,B) : y ≡ 0} = 64·E_first(p, s/2)`.
Restricting to the excess on both sides:

> ### `ENH(p,s) := excess_v(p,s) · p / ( 64 · excess_1(p, s/2) )`

`ENH = 1` means the lifting rate is exactly its expectation. **The proposed lemma
asks for `ENH ≤ C` uniformly in `p` and `s`.**

*(This is a different normalisation from `targetEprime.md` §9.3's "6.4", which
counted folded **pairs** rather than tuples. `ENH` is the quantity the induction
needs, since it is what compounds.)*

## 2. Result: `ENH` **decreases** with `s` — favourable

| `s` | primes | both `>0` | **`inf`** | zero | median | q75 | q90 | max |
|---|---|---|---|---|---|---|---|---|
| 32 | 13 | 4 | **1** | 8 | **9.25** | 19.32 | 25.98 | 30.43 |
| 64 | 22 | 16 | 0 | 6 | **3.26** | 5.38 | 7.38 | 20.53 |
| 128 | 12 | 11 | 0 | 1 | **1.47** | 1.60 | 1.65 | 2.94 |

> **The enhancement shrinks toward 1 as `s` grows** — median `9.25 → 3.26 → 1.47`,
> max `30.4 → 20.5 → 2.94`. It is **not** growing with `s`, which is the outcome
> that would have killed the shape cheaply. **The induction shape survives its
> first real test.**

Reported as a distribution, per the discipline; the `max` column is included but
is the least trustworthy entry (12–22 primes).

## 3. The one `inf` — a real gap, diagnosed

At `s = 32`, `p = 2017`: `excess_v = 1152` while `excess_1(s=16) = 0`. A level-`v`
excess with **no** level-`(v−1)` excess to have lifted from would break the
induction outright. Its two collision orbits:

    A_logs=(0,0,8)   B_logs=(3,16,27)   →  A² = (0,0,8),  B² = (0,3,11)
    A_logs=(0,11,19) B_logs=(16,16,24)  →  A² = (0,3,11), B² = (0,0,8)

In `μ_16`: `A² = {1, 1, −1}` sums to `1`; `B² = {1, ζ³, ζ¹¹ = −ζ³}` sums to `1`.

> **The two sums are equal in characteristic zero** (verified exactly). So the
> level-`(v−1)` match is a **`ℂ`-match, not an excess** — the level-`v` excess was
> produced by lifting a *characteristic-zero* lower-level match, with only the
> level-`v` condition degenerating mod `p`.

**This is the same family that refuted `targetEprime.md` §7.2** — the `{w, −w}`
cancellation making the lower condition hold identically. It reappears here as the
thing the induction forgets.

## 4. The corrected lemma

The proposed step covers *"lifting of excess pairs from level `v−1`"*. It must
also cover lifting of **characteristic-zero** lower-level matches, which needs only
**one** condition to degenerate, hence has rate `1/p` rather than `1/p²`:

> ### `excess_v ≤ ENH · (64/p)·excess_1(s/2)  +  (64/p)·E_ℂ(s/2)`
>
> — an excess channel **and** a characteristic-zero channel.

## 5. The missing channel is quantifiable, and asymptotically negligible

`E_ℂ(s) ≈ 12s³` (measured: `50560, 446720, 3865600` at `s = 16, 32, 64`; ratios
`8.8, 8.65 ≈ 2³`). So the second channel contributes `≈ 64·12(s/2)³/p = 96s³/p`,
which at `p ≈ s²` is `≈ 96s`. Against `N_3 ≈ s²`:

| `s` | `p` | char-0 channel | `N_3` | ratio |
|---|---|---|---|---|
| 32 | 2017 | 1604 | 264 | **6.08** |
| 64 | 7937 | 3602 | 1091 | **3.30** |
| 128 | 9473 | 26116 | 49010 | **0.53** |

> **The char-0 channel is `Θ(s)`, the birthday channel `Θ(s²)`** — so the extra
> term is **lower order for large `s`**, crossing over near `s ≈ 96`. That is
> exactly why the `inf` appears at `s = 32` and not at `s = 64, 128`, and why
> `ENH` looked large at small `s`: **at small `s` the wrong channel dominated the
> statistic.**

At `p = 2017` the channel predicts `1604` against an observed `1152` — same order,
so it accounts for that prime's entire excess.

## 6. Status

| claim | status |
|---|---|
| `ENH` bounded, not growing in `s` | **`[MEASURED, favourable]`** — median `9.25 → 1.47` |
| lemma as stated covers all lifting | **`[REFUTED]`** — misses the `ℂ`-match channel (§3) |
| corrected two-channel form | **`[PROPOSED]`** §4 |
| char-0 channel is `Θ(s)`, hence negligible | **`[MEASURED]`** §5, 3 points + a scaling argument |
| `ENH → 1` | **`[OPEN]`** — suggested by 3 levels; needs more, and `max` is thinly sampled |

**Net**: the shape survives and is *improved* by the failure — the induction needs
two channels, the second is explicitly computable and asymptotically harmless, and
its dominance at small `s` explains the inflated small-`s` statistics that this
session repeatedly mis-read. **The first test did what it was designed to do:
it found the gap cheaply rather than after a proof attempt.**

## 7. Scope

- 12–22 primes per level, 3 levels. The `max` column especially is thin.
- §5's `E_ℂ(s) ≈ 12s³` is fitted from 3 values; the `2³` ratio is clean but it is
  a fit.
- `ENH` conditions on `excess_1 > 0`; the `zero` column (8/13 at `s=32`) is large,
  so the `s=32` row rests on 4 primes.
