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

## 11. K's distribution, measured

`experiments/tower_K_bound.py`. `K(p,s) := excess_v(p,s)·p / (64·E_ℂ(s/2))` — the
inhomogeneous coefficient in `excess_v ≤ (64/p)·excess_1 + K·(64/p)·E_ℂ`, which is
what `Proxigap.tower_excess_affine_log` consumes at `C = 1`. Every prime `≡ 1 mod s`
in the band; no striding; running max in seeded random order.

### 11.1 The numbers

Prize band `p ∈ [0.5, 2]s²`:

| `s` | `#p` | `exc=0` | med | q75 | q90 | q99 | mean | **max** |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 0.75 | 0.00 | 0.03 | 0.26 | 0.56 | 0.09 | 0.59 |
| 32 | 13 | 0.62 | 0.00 | 0.72 | 0.88 | 1.63 | 0.36 | 1.73 |
| 64 | 22 | 0.27 | 0.91 | 1.25 | 1.75 | 16.57 | 1.70 | **20.47** |
| 128 | 40 | 0.17 | 1.50 | 2.18 | 2.79 | 4.71 | 1.57 | 5.34 |

Wide band `p ∈ [0.5, 16]s²`:

| `s` | `#p` | `exc=0` | med | q75 | q90 | q99 | mean | **max** |
|---|---|---|---|---|---|---|---|---|
| 16 | 63 | 0.97 | 0.00 | 0.00 | 0.00 | 0.30 | 0.01 | 0.59 |
| 32 | 118 | 0.90 | 0.00 | 0.00 | 0.14 | 2.74 | 0.17 | 3.56 |
| 64 | 199 | 0.82 | 0.00 | 0.00 | 1.74 | 20.57 | 0.99 | **27.33** |

Tail fractions:

| `s` | band | `K>1` | `K>3` | `K>8` | `K>32` |
|---|---|---|---|---|---|
| 16 | prize | 0.00 | 0.00 | 0.00 | 0.00 |
| 32 | prize | 0.08 | 0.00 | 0.00 | 0.00 |
| 64 | prize | 0.50 | 0.05 | 0.05 | 0.00 |
| 128 | prize | 0.70 | 0.10 | 0.00 | 0.00 |
| 64 | wide | 0.15 | 0.08 | 0.05 | 0.00 |

### 11.2 What this says

1. **`K` is not small.** The bulk is `O(1)` — median `0.9–1.5`, q90 under `2.8` —
   but the max is `20–27`, and no sample anywhere exceeded `32`. So `K ≤ 32` is
   consistent with everything measured; `K ≤ 1` is dead, and so is `K ≤ 8`.
2. **Bulk and tail move in opposite directions.** From `s=64` to `s=128` the
   *median* rises (`0.91 → 1.50`) while the *max* falls (`20.5 → 5.3`). The 20.5
   is one prime, `p = 7937` — the `q99` of `16.6` at `s=64` versus `q90` of `1.75`
   is a single point. The distribution is bulk-plus-spike, not a shifting bulk.
3. **The spike is not a sampling artifact.** Running max in random order at
   `s=64` prize band: `0.8, 1.6, 1.8, 20.5, 20.5` at `n = 1,5,10,20,22`. It
   appears late because it is rare, not because the band was undersampled — the
   band was enumerated exhaustively.
4. **The median's growth is the real worry, not the max.** Medians `0.00, 0.00,
   0.91, 1.50` across `s = 16..128` in the prize band. If that is genuine growth
   rather than the `exc=0` fraction draining (`0.75 → 0.17`, which mechanically
   lifts the median off zero), then no constant `K` survives. **The two are not
   separated by this data** and separating them is the next experiment: condition
   on `exc > 0` and re-read the median.
5. **The worst primes are all `≡ 1 mod s` with `p/s²` at the top of the band**
   (`7937` at `1.94`; wide-band worst `48449` at `11.83`, `63361` at `15.47`).
   Consistent with §10.6 — the tail lives away from the prize point, and the
   induction descends into that regime as `s` halves with `p` fixed.

### 11.3 Not established

- Boundedness of `K`. `K ≤ 32` is *unfalsified*, not proved, and rests on ≤ 199
  primes per level and `s ≤ 128`.
- Whether the median growth in 11.2(4) is real. This is the load-bearing unknown.
- `s = 256` was not run in the prize band here (`#p` and `excess_and_types` cost);
  §10.5's `K ≈ 14` at `s=256` came from worst-prime probing, not a full band.
- Everything still inherits the `E_ℂ(s)` heuristic (§10.6).

## 12. Separating the two explanations of 11.2(4) — the median growth is REAL

§11.2(4) left open whether the rising median of `K` was genuine growth or an
artifact of the `exc = 0` fraction draining (`0.75 → 0.17`), which mechanically
lifts a median off zero. Conditioning on `excess > 0` separates them.

Prize band `p ∈ [0.5, 2]s²`:

| `s` | `#p` | `#pos` | med(all) | **med(`K>0`)** | q75(`K>0`) | mean(`K>0`) |
|---|---|---|---|---|---|---|
| 16 | 8 | 2 | 0.00 | 0.35 | 0.47 | 0.35 |
| 32 | 13 | 5 | 0.00 | 0.82 | 0.89 | 0.92 |
| 64 | 22 | 16 | 0.91 | 1.07 | 1.64 | 2.34 |
| 128 | 40 | 33 | 1.50 | **1.75** | 2.27 | 1.90 |

**The draining explanation is refuted.** The conditional median grows too:
`0.35 → 0.82 → 1.07 → 1.75` over `s = 16..128`, a factor of `5` for `8×` in `s`,
i.e. roughly `K ≍ s^0.7` (step-wise exponents `1.23, 0.39, 0.71` — noisy, and the
`s=16` row rests on 2 primes).

### 12.1 Why this is worse than the max

The `20.5` spike of §11.2(2) is a single prime and could be absorbed by any
`K ≤ 32`. A growing *bulk* cannot: it says **no constant `K` exists**, and
therefore `tower_excess_affine_log` at `C = 1` with constant `K` does not close
the tower. The lemma is proved in Lean and remains correct; what is now in doubt
is whether its hypothesis is ever satisfiable uniformly in `s`.

### 12.2 The dimensional count says it should have been `O(1)`

`E_ℂ(s) ≍ s^3.1` empirically (`446720 → 3865600` from `s=32` to `64`, ratio
`8.65`). In the prize band `p ≍ s²`, and the birthday channel gives
`excess ≍ s⁵/p² ≍ s`. So

    K = excess·p / (64·E_ℂ(s/2))  ≍  s·s² / (s/2)³  =  O(1).

The measurement disagrees with this count. **One of the two is wrong**, and which
one is the live question. Candidates, in order of suspicion:

1. The algebraic channel (not the birthday one) dominates the conditional bulk at
   these `s`, and it does not scale like `s⁵/p²`.
2. `E_ℂ(s) ≍ s^3.1` is read off two points and the true exponent is larger.
3. `s ≤ 128` is pre-asymptotic and the exponent is drifting down toward `0`
   (step-wise exponents `1.23, 0.39, 0.71` are not inconsistent with noise around
   a decaying trend).

### 12.3 Not established

- The exponent `0.7`. Three usable rows, `#pos` of `5, 16, 33`; the `s=16` row is
  2 primes and should carry no weight.
- That `K` is unbounded. Growth over `16 ≤ s ≤ 128` is not an asymptotic claim,
  and (3) above is a live alternative. `s = 256` is the discriminating run.
- Any of §11.3's caveats are lifted by this — they all still apply.

## 13. `s = 256` — the growth is LOGARITHMIC, not a power

§12 measured `K ≍ s^0.7` over `s = 16..128` and named `s = 256` the
discriminating run. It came back:

| `s` | `#p` | `#pos` | med(all) | **med(`K>0`)** | q75(`K>0`) | max |
|---|---|---|---|---|---|---|
| 256 | 73 | 63 | 2.08 | **2.21** | 3.55 | 14.22 |

The full conditional-median series, prize band `p ∈ [0.5, 2]s²`:

| `s` | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| med(`K>0`) | 0.35 | 0.82 | 1.07 | 1.75 | 2.21 |
| `#pos` | 2 | 5 | 16 | 33 | 63 |

### 13.1 The two models

Weighted by `√#pos`:

| model | fit | weighted `R²` |
|---|---|---|
| `K ≍ s^a` | `a = 0.53` | 0.9757 |
| `K ≍ a·log₂ s + b` | `a = 0.503`, `b = −1.81` | **0.9862** |

**The logarithmic model wins**, and the stepwise power-law exponents decide it
more clearly than the `R²` does: `1.23, 0.38, 0.71, 0.34` across the four steps.
A genuine power law holds them constant at `0.53`. Logarithmic growth predicts
them decaying like `a/(K·ln2)` — `0.23` at `s=256` against the observed `0.34`.
They are decaying.

So §12's headline `s^0.7` was **an artifact of stopping at `s = 128`**, and §12.2
alternative (3) — pre-asymptotic drift — is the one that survived. Alternatives
(1) and (2) are not thereby refuted; they were never separated from (3) and are
now simply not needed.

### 13.2 What that changes

The clean statement is

    K(s)  ≈  ½·log₂ s  −  1.8      (conditional bulk, prize band)

`K` is **unbounded, but only logarithmically**. This is a materially different
situation from §12.1:

- No constant `K` exists — §12.1's conclusion stands, and `tower_excess_affine_log`
  with a *constant* `K` still does not close the tower.
- But the tower has `log₂ s` levels, so a per-level `K ≍ log₂ s` costs a factor
  `log² s` overall, not a power of `s`. That is a **polylog loss**, and (V) has
  poly slack (per the `k`-scan strategy correction, commit `b880aa8`). It fits.
- The right lemma shape is therefore not `K` constant but `K ≤ c·log₂ s`, with
  `c ≈ 1/2` measured and `c = 1` a comfortable margin.

The max behaves consistently: `0.6, 1.7, 20.5, 5.3, 14.2` — no trend, spikes at
`s=64` and `s=256`, all under `32`.

### 13.3 Not established

- `c = 1/2`. Five points, `#pos` from `2` to `63`; the `s=16` point (2 primes)
  carries no weight and dropping it barely moves the fit.
- That the log model is *right* rather than merely better-fitting than one
  alternative over `16 ≤ s ≤ 512`. `s = 512` is the next discriminator, and a
  power with `a ≈ 0.3` is not excluded by this data.
- Anything about the **max**, which is what a worst-case lemma would consume.
  `K ≤ 32` is still only unfalsified (§11.2), and the max shows no growth model
  at all — a spike-driven statistic on ≤ 73 primes per level.
- All of §11.3 and §12.3 still apply, including the `E_ℂ(s)` heuristic.

## 14. Writing the sum down: §13.2's `log²` is wrong, and the tower is EMPTY

§13.2 asserted "a per-level `K ≍ log₂ s` over `log₂ s` levels costs a factor
`log² s`". Idea 4 was to stop asserting it and prove it against
`tower_excess_affine_log`. Doing so produced two corrections, the second serious.

### 14.1 `A` is not level-independent, so the accumulation is not `log²`

`tower_excess_affine_log` takes a *constant* `A`. Here `A = K·(64/p)·E_ℂ(s/2)`,
and `E_ℂ` grows geometrically:

| `s` | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| `E_ℂ(s)` | 400 | 5120 | 50560 | 446720 | 3865600 | 34019840 | 314798080 |
| ratio | — | 12.80 | 9.88 | 8.84 | 8.65 | 8.80 | 9.25 |

`≍ s^3.1`, i.e. `≈ 9×` per level. The `log²` arithmetic assumed `v` levels each
contributing `≍ v`; they do not. New Lean, in `Proxigap/TowerInduction.lean`:

    tower_excess_affine_var    C ≤ 1 → E v ≤ B + ∑_{i<v} A i      (level-dependent A)
    geom_sum_le_inv_one_sub    ∑_{i<n} r^i ≤ 1/(1-r)
    sum_le_of_geom_decay       A i ≤ M·r^(v-1-i) → ∑ A i ≤ M/(1-r)
    tower_excess_top_dominated the two combined
    sum_le_of_linear_growth    A i ≤ a(i+1) → ∑ ≤ a·v(v+1)/2      (the log² shape,
                                                                   for contrast)

The decay hypothesis holds on the measured data with margin — backward ratios
`A_i/A_{i+1}` of `0.043, 0.087, 0.071, 0.090`, all under `1/8`:

    ∑ A_i / A_top  =  1.097        (theorem's bound at r = 1/8:  8/7 = 1.143)

So the accumulation costs a **constant factor ≈ 1.1**, not `log² s`. The `log`
from `K` is paid once, at the top level. `sum_le_of_linear_growth` is the
theorem §13.2 implicitly invoked — true, but its hypothesis is false here.

### 14.2 Top-domination is not good news — the bound is vacuous

`K` is defined (§10.2) as `excess_v·p/(64·E_ℂ)`, with the **whole** left-hand
side in the numerator; `Cexc` is calibrated the same way. So

    A v  =  K·(64/p)·E_ℂ(s/2)  =  excess_v(s)  =  the LHS itself.

The affine step `E(v+1) ≤ C·E(v) + A(v)` therefore holds with `C = 0`, and
`tower_excess_top_dominated` returns `E v ≤ B + (8/7)·excess_v` — a restatement
of the top-level excess, not a bound on it. **The tower accumulation asserts
nothing.**

### 14.3 It is not a calibration artifact

The obvious repair is to recalibrate `K` on the *residual* after the homogeneous
channel. Measuring the homogeneous channel's share `(64/p)·excess_v(s/2) /
excess_v(s)` over the prize band, on primes with `excess_v > 0`:

| `s` | `#p (ev>0)` | median share | q90 | max |
|---|---|---|---|---|
| 32 | 5 | 0.00000 | 0.00000 | 0.00000 |
| 64 | 16 | 0.00000 | 0.00507 | 0.00641 |
| 128 | 33 | 0.00000 | 0.00057 | 0.00139 |

**The homogeneous channel is a median of exactly zero, and never above 0.6%.**
Recalibration changes `K` by under a percent. The level-`v` excess is essentially
**native, not inherited** — which §9 already suspected (*"the lower level's
excess is native, not inherited"*) but did not measure.

So the tower recursion transports nothing between levels. It reduces "bound the
excess at level `v`" to "bound the native excess at level `v`" — to itself.

### 14.4 What this costs, and what survives

- **The whole `C`/`Cexc`/`ENH2`/`K` line of measurement (§8-13) is measuring
  coefficients of a recursion that carries no information.** The numbers are
  correct; the recursion is empty. This subsumes the §10 and §12 retractions —
  the issue was never the value of the constant.
- The Lean theorems (§14.1, plus `tower_excess_affine*`) are correct and general.
  They are simply not applicable to anything yet.
- **What survives is `E_ℂ`.** With the homogeneous channel at zero, the excess is
  the inhomogeneous term outright, so the live problem is a direct bound on
  native excess at a single level — i.e. on `E_ℂ` and the algebraic channel. The
  tower was scaffolding around that question and can be dropped.

### 14.5 Not established

- That no *other* recursion transports information. This measures one specific
  homogeneous channel, `(64/p)·excess_v(s/2)`, in the prize band for `s ≤ 128`.
- The `E_ℂ` heuristic is now *more* load-bearing, not less, and is still a `min`
  over 6 large primes. Idea 1 (validating `E_ℂ`'s exponent) is now the priority.
- `#p (ev>0)` is `5, 16, 33` — small. The medians of exactly `0` are robust, but
  the `max` column rests on few primes.
