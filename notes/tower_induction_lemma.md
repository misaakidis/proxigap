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

---

## 8. Wide + matched-band sampling: the mean holds, the **max does not**

*Follow-up to §7's own scope warning. `experiments/tower_lifting_wide.py` plus a
matched-band run. Statistic: `ENH2 := excess_v·p / (64·[excess_1(s/2) + E_ℂ(s/2)])`
— the two-channel form of §4, which has no infinities since `E_ℂ > 0`.*

### 8.1 Matched band `[0.5s², 2s²]` — the prize band, same width at every level

| `s` | primes | zero | mean | q90 | **max** | running max |
|---|---|---|---|---|---|---|
| 16 | 8 | 6 | 0.088 | 0.257 | 0.592 | flat `0.59` |
| 32 | 13 | 8 | 0.324 | 0.817 | 1.640 | `0.64 → 1.64` at `n=10` |
| 64 | 22 | 6 | **0.989** | 1.266 | **10.249** | `1.54` at `n=20` → **`10.25` at `n=22`** |
| 128 | 30 | 4 | 0.675 | 1.038 | 1.642 | `1.64` at `n=10`, flat to `n=30` |

> **Mean and `q90` stabilise near 1** (`mean`: `0.09, 0.32, 0.99, 0.68`; `q90`:
> `0.26, 0.82, 1.27, 1.04`). **The distributional form of the lemma is
> supported.**

### 8.2 The plateau trap fired inside this very measurement

At `s = 64` the running max was `1.54` through `n = 20` and jumped to **`10.25`
on the last two primes**. Had I stopped at 20 — a perfectly normal sample size
for this session — I would have reported `max ≈ 1.5` uniformly across all levels.

> **`s=128`'s flat `1.64` over 30 primes therefore proves nothing.** It is exactly
> the pattern `s=64` displayed (`1.10` from `n=5` to `n=10`, `1.54` through
> `n=20`) immediately before jumping 6.7×. **The maximum is not established as
> bounded at any level.**

**I also introduced a confound in the first wide run** (§8's predecessor): window
widths `24, 16, 8, 3 × s²` differing per level, which made the cross-`s`
comparison meaningless. §8.1 is the matched-band correction.

### 8.3 The threshold that matters — and why the max is not a detail

A uniform bound `ENH2 ≤ C` compounding over `log₂ s` levels contributes
`C^{log₂ s} = s^{log₂ C}`. For the induction to stay inside the `o(s³)` budget,
**`C` must be well below 8**; and if the per-level base scale is `Θ(s²)` the
requirement tightens toward `C < 2`.

> **The observed max at `s = 64` is already `10.25`.** A uniform-`C` induction
> with that constant yields `s^{3.36}` — *worse* than the `s³` it is meant to
> beat. So the max is not a cosmetic caveat: **the uniform form of the lemma is
> in trouble at the observed constants**, while the mean form is fine.

### 8.4 A structural reason the uniform form may be the wrong shape

Two findings already in hand suggest the compounding should not be worst-case:

1. **Levels are largely independent** — §13.1 of the findings doc: 91% of the
   lower level's excess is native, not inherited. So `ENH2` at different levels
   for the same `p` are close to independent draws, and a *product* of
   near-independent factors with mean `≈1` is controlled by large deviations, not
   by `C^{log₂ s}`.
2. **The levels are not even in the same regime.** `p` is fixed while `s` halves
   down the tower, so the ratio `p/s_v²` *grows* as one descends. By the
   two-component law (`targetE_tail_law.md`), lower levels sit in the `p ≫ s²`
   regime where the **algebraic** component dominates, while the top level sits
   where the **birthday** component does. **A single constant `C` is being asked
   to cover two different mechanisms.**

> **Revised ask**: not `ENH2 ≤ C` uniformly, but a bound on the *product* down
> the tower — a multiplicative/large-deviation statement across levels, with the
> regime change at `p ≈ s_v²` made explicit. That is a different lemma, and the
> data supports it where it does not support the uniform one.

### 8.5 Status

| claim | status |
|---|---|
| `ENH2` mean and `q90` `≈ 1`, stable across levels | **`[MEASURED]`** — 4 levels, matched band |
| `ENH2 ≤ C` uniformly | **`[NOT SUPPORTED]`** — max `10.25` at `s=64`, and no max is established |
| uniform `C` would suffice for `o(s³)` | **`[NO]`** at observed constants — needs `C ≪ 8`, observed `10.25` |
| product-over-levels form | **`[PROPOSED]`** §8.4 — fits the independence and regime findings |
| the first wide run's cross-`s` comparison | **`[WITHDRAWN]`** — unmatched windows |


---

## 9. `hstep` is REFUTED outright — and the corpus already has the right shape

*Prompted by the appearance of `Proxigap/TowerInduction.lean` (a Lean scaffold for
§14.3's induction) and a pointer to `Proxigap/PowerSumRigidity.lean`. Corpus sweep
plus one decisive measurement.*

### 9.1 The multiplicative step lemma is false for every finite `C`

`TowerInduction.lean` carries the §14.3 step as `hstep : ∀ v, E (v+1) ≤ C * E v`.
Searching 24 primes with `s = 64`:

> **12 of 24 have `E(s=32) = 0` while `E(s=64) > 0`** — e.g. `p = 7937` with
> `E = 73728`, and `p = 3329, 3457, 4481, 4673, 4801, 5441, 5953, 6337, 6977,
> 7489, 7873`. Every one has `E(s=16) = 0` too.

A hypothesis whose right side is `0` where its left side is positive **cannot hold
for any `C`**. So `tower_excess_le`, `tower_excess_poly` and
`tower_growing_rate_superpoly` are all true theorems with a **vacuous hypothesis**
for this `E`. This is §3's `ℂ`-match channel, which does not scale with `E v`.

### 9.2 The affine replacement, machine-checked

Added to `TowerInduction.lean` (builds, **zero `sorry`**):

- `tower_excess_affine` — `E (v+1) ≤ C·E v + A` gives
  `E v ≤ C^v·B + A·∑_{i<v} C^i`.
- `tower_excess_affine_log` — **if `C ≤ 1` then `E v ≤ B + A·v`**, i.e.
  `E ≤ B + A·log₂ s`: *logarithmic*, not polynomial, accumulation.

Also fixed two build errors in the scaffold as it stood (an `ℝ` instance failure
in `tower_growing_rate_superpoly`, and `Finset.geom_sum_succ` → `geom_sum_succ`);
**the file did not compile before**.

> §8.1 measured the per-level rate as having mean and `q90` near **1**. So
> `tower_excess_affine_log` — not `tower_excess_poly` — is the corollary the data
> points at, and it is a far stronger conclusion.

### 9.3 The corpus already runs this induction, with `C = 1`

`rung_theorem.md` §"(a) B ⟹ A (rung induction)":

    Λ_a(n) ≤ Λ^int_{⌈(a−s₀)/2⌉}(n/2) + T(s₀),
    iterating:  Λ_a(n) ≤ Λ_base + Σ_{i≤j} T_i(s₀^{(i)}).

**That is exactly `tower_excess_affine_log`**: level-halving, homogeneous
coefficient `1`, inhomogeneous per-level term, accumulation a plain sum. The
descent ledger (`descent_certificate_roadmap.md`) runs the same base +
per-rung-certificate structure over ~16 rungs, and `Proxigap/Rung.lean:328`
(`rung_agr`) already formalises a two-channel rung identity.

> **The tower induction should be modelled on the rung induction, which the
> program has already validated, rather than on a fresh multiplicative scaffold.**
> The multiplicative form was never the corpus's shape; it was imported with the
> §14.3 phrasing "`C^{log₂ s}`".

### 9.4 What `PowerSumRigidity` supplies — and the gap it localises

`psum_determines_esymm` / `esymm_eq_of_psum_eq_le` prove the Newton correspondence
`(p_1,…,p_w) ↔ (e_1,…,e_w)` under the hypothesis
`∀ k, 1 ≤ k ≤ w → (k : F) ≠ 0` — **only `1..w` invertible, so it holds in
characteristic `p` for `p > w`, not just over `ℂ`.**

That is precisely the first half of `route1a_char0_theorem.md` §3's proof, and it
is *characteristic-free*. Consequence:

> **The `p₁,p₂ ↔ e₁,e₂` reduction holds identically mod `p`.** So the entire
> excess is attributable to the *second* step — the self-inversive relations
> `conj(e_1) = e_2/e_3`, which need `|aᵢ| = 1` as a complex condition and have no
> mod-`p` analogue. The gap is now localised to one step, and the other step is
> already machine-checked.

**Two housekeeping findings from the sweep** (worth acting on separately):

1. `PowerSumRigidity` is an isolated leaf — used only by `FiberInjective`. And
   `NewtonBridge.lean` is a **second, disjoint** Newton development (ℂ-valued,
   for the interior bound) that never meets it. **Two Newton tracks that do not
   talk**, which is a duplication risk.
2. `core_object.md:20` asserts the `(e_1,…,e_w) ↔ (p_1,…,p_w)` bijection with
   **no characteristic hypothesis**. Everywhere else the corpus says "char `0` or
   `> w`". That line should be tightened.

### 9.5 Status

| claim | status |
|---|---|
| multiplicative `hstep` | **`[REFUTED]`** — 12/24 counterexamples (§9.1) |
| `tower_excess_le/_poly/_superpoly` | true but **vacuous** for this `E` |
| affine recursion | **`[THM, Lean]`** `tower_excess_affine` |
| `C ≤ 1 ⟹ logarithmic` accumulation | **`[THM, Lean]`** `tower_excess_affine_log` |
| this is the corpus's rung shape | **`[CONFIRMED]`** §9.3 |
| Newton half is char-free and proved | **`[THM, Lean]`** `PowerSumRigidity` |
| self-inversive step is the sole gap | **`[ARGUED]`** §9.4 |

---

## 10. `C ≤ 1` is REFUTED — and §8.1's favourable reading was a lumping artifact

*Wide, matched-band re-measurement (`experiments/tower_C_bound.py`). Strided
across the full band rather than truncated, so windows stay matched; running max
reported in seeded random order so it measures sampling depth, not drift in
`p/s²`. Reproduces §8.1's numbers exactly as a sanity check.*

### 10.1 Uniform `C ≤ 1` is false by direct counterexample

Prize band `p ∈ [0.5, 2]s²`, every prime:

| `s` | #p | `exc=0` | **`ENH2 ≤ 1`** | med | q75 | q90 | mean | max |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 0.75 | 1.00 | 0.000 | 0.028 | 0.257 | 0.088 | 0.592 |
| 32 | 13 | 0.62 | 0.92 | 0.000 | 0.640 | 0.817 | 0.324 | 1.640 |
| 64 | 22 | 0.27 | 0.73 | 0.508 | 1.001 | 1.266 | 0.989 | 10.249 |
| 128 | 40 | 0.17 | 0.75 | 0.795 | 1.002 | 1.633 | 0.822 | 3.829 |
| 256 | 68 | 0.15 | 0.70 | 0.718 | 1.020 | 1.333 | 0.754 | 2.940 |

**25–30% of prize-band primes exceed 1** at every `s ≥ 32`. So
`tower_excess_affine_log`'s hypothesis — which is per-level and deterministic —
**cannot be discharged as stated.** The mean/median form survives (mean `0.75–0.99`,
`q75` pinned at `1.000 / 1.002 / 1.020`), but the Lean lemma does not consume a mean.

### 10.2 The load-bearing correction: `ENH2` lumps two channels

`ENH2 ≤ 1` charges coefficient `1` to *both* channels. But in
`E(v+1) ≤ C·E(v) + A` the characteristic-zero channel belongs in `A`. Separating

    Cexc := excess_v·p / (64·excess_1)      -- the actual homogeneous C
    K    := excess_v·p / (64·E_ℂ)           -- the inhomogeneous coefficient

| `s` | worst `p` | `ENH2` | **`Cexc`** | `K` |
|---|---|---|---|---|
| 32 | 1217 | 1.64 | **30.43** | 1.73 |
| 64 | 7937 | 10.25 | **20.53** | 20.47 |
| 128 | 31873 | 3.83 | **13.51** | 5.34 |
| 256 | 65537 | 2.94 | **3.71** | 14.22 |

> **`Cexc` is 3–30 across the board — the homogeneous coefficient alone is nowhere
> near 1.** `ENH2` only looks close to 1 because `E_ℂ` sits in its denominator and
> is large. **§8.1's "mean and q90 stabilise near 1, the distributional form is
> supported" was therefore reporting an artifact of lumping**, and my summary of it
> to that effect is withdrawn.

The one encouraging trend: `Cexc` declines with `s` (`30 → 20 → 13.5 → 3.7`).
On four points.

### 10.3 The plateau trap fired a third time

Wide band, running max in random order:

    s= 64: n=20:0.58 → n=40:10.74 → n=160:24.58     (still climbing)
    s=128: n=1:0.47  → n=10:29.13
    s=256: n=20:2.59 → n=40:7.15

**`s=64`'s max went `10.25` (22 primes, §8.1) → `24.58` (199 primes).** Every
plateau recorded in §8 was later broken.

A second sampling artifact, self-caught: striding `s=256` to 60 of 68 primes gave
max `2.343`; the full 68 gave **`2.94`**, because striding skipped `p = 65537`.
**An 88%-complete matched sample understated the max by 25%.**

### 10.4 One thing that got *better*

**0 primes** have `excess_v > 0` with `excess_1 = 0` in the prize band at
`s = 64, 128, 256` (1 of 5 at `s=32`). So §9.1's `hstep`-refuting configurations
are a **small-`s` / wide-band phenomenon, not a prize-band one** — the `ℂ`-channel
gap is real but does not bite where the prize lives.

### 10.5 Where this leaves the shape

The defensible statement is **not** `C ≤ 1` but an affine bound with an enlarged
inhomogeneous term:

> `excess_v ≤ (64/p)·excess_1 + K·(64/p)·E_ℂ`

with `K ≈ 20` at `s=64` and `≈14` at `s=256`. **`K` is not established as bounded
either** — measuring its distribution is the next experiment, since it is exactly
what `tower_excess_affine_log` would consume at `C = 1`.

### 10.6 Not established

- No finite uniform `C` at any level; the running max was still rising at `n=160`.
- `mean ≤ 1` is not established — `0.989` at `s=64` is one prime from exceeding it.
- Cross-band mean comparisons are invalid (wide-band means diluted by 80–97% zeros).
- Nothing about `s > 256`, or `p` outside `[0.5, 16]s²`. **The biggest maxima
  (`24.6`, `29.1`) both come from `p/s² ∈ [8,16)`** — the tail lives *away* from the
  prize point, which matters because `p` is fixed while `s` halves down the tower,
  so the induction descends into exactly that regime.
- `E_ℂ(s)` is a `min` over 6 large primes — a heuristic, and every `ENH2` depends on it.
