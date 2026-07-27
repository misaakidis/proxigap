# (V) Step 2 run — the k=3 and k=4 twist spectra

> **Read the final section first.** The two readings in the body were both over-read;
> the corrected result is `p^{k-1+1/2}`, which is a PASS at k=3 and extends to k=4.

*2026-07-26. The checkpoint `STATE.md` set as the "NEXT ACTION" and never ran. Scripts:
`notes/verify_monodromy_w2_twist.py` (the base, now stdlib-only), `experiments/v_k3_twist_exponent.py`.
First execution.*

---

## The checkpoint, as it was set

> *"**Step 2 = pin the `k=3` twist-isotypic `H^•_c` weights to `p^{5/2}`.** … the claim is each
> contributes `≤ p^{5/2}` (one √ below the pointwise Weil `p³`). If it holds and extends, big
> monodromy / (V) follows; **if a component sits at `p³`, (V) fails and there is an accidental
> family.**"*

`k ≤ w = 2` is pure twist-pairing combinatorics; `k = 3` is the first cohomological stratum. The
matching variety in `(𝔽_p^×)^6` has dimension 4, paired `j`-tuples carry the main term, and the
**non-paired sum-resonant** tuples are pure error. The object is

```text
    F(j;k) = p^{-2} · Σ_ξ  T_{j₁}T_{j₂}T_{j₃} · conj(T_{k₁}T_{k₂}T_{k₃}) .
```

**Q1–Q4 all PASS** at both original domains (`p=41,s=20` and `p=97,s=32`): the Gauss closed form
for `T₀`, orthogonality giving `R₁ = s`, the fourth-order formula assembling `R₂ = 2s²−s` exactly,
and the `Σj = Σj'` torus selection rule.

---

## The answer: a sharp dichotomy on `3 ∣ s`

> **The `k=3` non-paired components show square-root cancellation — `p²`, exactly as Weil II
> predicts — whenever `3 ∤ s`. When `3 ∣ s` a component sits at `≈ 0.3·p³`, which is exactly the
> failure mode the checkpoint named. The accidental family is `μ₃ ⊂ μ_s`.**

| ladder | primes | max-over-components exponent | reading |
|---|---|---|---|
| `d = 2` | 8 (`p ≤ 587`) | **2.007** | clean `p²` |
| `d = 3`, **`3 ∤ s`** | 7 | **1.980** | clean `p²` |
| `d = 3`, **`3 ∣ s`** (i.e. `9 ∣ p−1`) | 9 (`p ≤ 379`) | **2.850** | `p³` |

For the `3 ∣ s` ladder, `max/p³` is bounded and non-monotone across nine primes —
`0.281, 0.386, 0.460, 0.347, 0.156, 0.412, 0.337, 0.147, 0.394` — i.e. genuinely `Θ(p³)`, not a
drift. For `3 ∤ s`, `max/p²` is flat with no trend: `53.6, 17.7, 21.7, 18.3, 62.1, 27.5, 28.9`.

### Why this matters for us: our domain is always in the good class

`s` is the order of the multiplicative subgroup — our `n`. **The prize domain is `n = 2^v`, so
`3 ∤ s` always.** The accidental family requires `μ₃ ⊂ μ_s`, which `2`-power domains cannot host.

> **(V)'s `k=3` checkpoint passes on our domain, with square-root cancellation, and the exceptional
> locus is identified and provably disjoint from it.**

### And it is the same arithmetic as Theorem D

The switch is `μ₃ ⊆ μ_s` — cube roots of unity inside the subgroup. That is *exactly* the condition
in Theorem D (`z = (0,0)` is attained iff `3 ∣ n`, fibre `{t, tω, tω²}`, `Exc(0,0) = 4n²−12n`), and
the same disc-`(−3)` / Eisenstein structure that governs the `3∣n` excess in the ladder run. Two
independent threads — the `m=3` fibre count and the `k=3` twist spectrum — put their exceptional
locus at the same place, from opposite directions.

---

## How the first answer was wrong, and what caught it

The naive run said **"a component at `p^3.15` — (V) FAILS"**, and at `d=3` with all primes pooled
the per-component fit gave `MAX = 4.589`. Both are artifacts.

Printing the trajectory of the worst component instead of its fitted slope:

```text
  |F|/p²  at p = 97, 151, 193, 241, 307, 373, 433, 487
          0.05  0.03  0.03  0.02  3.02  0.01  3.01  3.01
```

Not a power law — an **on/off switch**. The `≈3.01` primes are `307, 433, 487` (`s = 102, 144, 162`,
all divisible by 3); the `≈0` primes are `97, 151, 193, 241, 373` (`s = 32, 50, 64, 80, 124`, none
divisible by 3). Log-log fitting a bimodal `0`/`3` sequence measures where the `3`s happen to fall,
not a growth rate.

The null confirms the pooled fit was meaningless: with the observed log-residual spread
(`sd = 0.65`), 8-point fits of a true exponent `2` scatter with `sd = 0.45` and a max over 150
components around `3.12` — so `MAX = 3.15` from the first run was **inside the noise**, and the
`4.589` was the bimodality.

**Method note worth keeping:** the fitted exponent was the wrong statistic twice over — once for
pooling an arithmetic switch, once for taking a max over a component set whose size depends on `d`
(12 at `d=2` versus 150 at `d=3`). What settled it was printing the trajectory. Per-component fits
also stay noise-dominated for the small components (`3∤s` gives per-component median `2.251` while
the max-over-components — the statistic a bound actually needs — is `1.980`); quote the latter.

---

## Status

| claim | tag |
|---|---|
| Q1–Q4 (Gauss form, `R₁ = s`, `R₂ = 2s²−s`, torus selection rule) | **[THM, verified]** both domains |
| `k=3` non-paired components are `Θ(p²)` when `3 ∤ s` | **[MEASURED]** `d=2`: 8 primes, exp `2.007`; `d=3`: 7 primes, exp `1.980` |
| a component sits at `Θ(p³)` when `3 ∣ s` | **[MEASURED]** 9 primes, `max/p³ ∈ [0.147, 0.460]`, no trend |
| the accidental family is `μ₃ ⊂ μ_s` | **[DERIV]** from the switch location |
| **our domain `n = 2^v` has `3 ∤ s`, so (V)'s `k=3` checkpoint passes there** | **[MEASURED]** |
| "a component at `p^3.15` ⟹ (V) fails" (first run) | **[REFUTED]** — bimodality artifact, inside the null |

**Limits, stated.** `p ≤ 587` (`d=2`) and `p ≤ 379` (`d=3`); 7–9 primes per ladder. This does not
prove (V) — it passes the falsification test the campaign designed for it, on our parameters, and
locates the exceptional family. Extending `k` beyond 3 is the next checkpoint and is untouched.

---

## `[REVISED — k=4 run, and I over-read the k=3 data twice. This section supersedes the two readings above.]`

### The measurement, done properly

The product `Π_{j∈J} T_j` depends only on the **multiset** `J`, so the spectrum is a Gram matrix
over `C(d+k−1, k)` product-arrays — not a loop over `d^{2k}` ordered tuples. That is both far
cheaper and the reason the earlier run showed several "components" with byte-identical
trajectories: they were one multiset pair counted with multiplicity. **Report multiset pairs.**

Method validation: the paired main term comes out at `6.05–6.10` against the predicted `p^{2k−2} = p⁶`
at `k=4`, and `4.05–4.06` against `p⁴` at `k=3`, on every ladder. The instrument is sound.

### The answer: `p^{k−1+1/2}`, stable in `d` and in `k`

Non-paired excess over the *naive* square-root exponent `k−1`, median over multiset pairs, `k=3`:

| `d` | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| #pairs | 4 | 24 | 80 | 210 | 468 | 1680 |
| median exponent | 2.063 | 2.433 | 2.500 | 2.436 | 2.508 | 2.542 |
| **excess over `k−1`** | +0.06 | **+0.43** | **+0.50** | **+0.44** | **+0.51** | **+0.54** |

And at `k = 4` (target `k−1 = 3`): `d=2` median `3.014`; `d=3`, `3∤s` median `3.468`; `d=3`, `3∣s`
median `3.596`. Same `+0.5`.

> **The components sit at `p^{k−1+1/2}` — `p^{5/2}` at `k=3` and `p^{7/2}` at `k=4` — with the
> `+1/2` offset stable across `d = 3…8` and across both `k`. `d=2` is the degenerate outlier
> (only 4 non-paired pairs) and is the only ladder at the naive `p^{k−1}`.**

### That is a PASS, and it vindicates the original measurement

`STATE.md` recorded `k=3` as *"measured ∼ p^{5/2} (between naive p² and Weil p³)"*, and set the
criterion: *"the claim is each contributes ≤ p^{5/2} (one √ below the pointwise Weil p³) … if a
component sits at `p³`, (V) fails."*

Measured `k=3` max exponent across `d = 2…8`: `2.11, 2.76, 2.56, 2.53, 2.63, 2.54`. **At `p^{5/2}`,
well below `p³`.** The checkpoint passes as originally specified — and it now **extends to `k=4`**,
which was the condition for big monodromy / (V) to follow.

### Two readings I got wrong, and the same mistake both times

1. **"A component at `p^3.15` ⟹ (V) FAILS."** Artifact: pooled primes across an arithmetic switch,
   and took a max over a `d`-dependent component set. Caught by printing the trajectory.
2. **"`3∤s` gives clean `p²`, so (V) passes on our domain; `3∣s` carries a `p³` accidental
   family."** Also wrong. That rested on a 7-prime ladder giving `1.980`; extending it moves the
   same number to `2.478`. The truth is `≈p^{5/2}` on **both** classes, with `3∣s` enhanced only
   modestly (`+0.6` vs `+0.5`), and the "clean `p²`" I read was the `d=2` degenerate case, not a
   property of `3∤s`.

Both errors are the same failure: **fitting an exponent on a short ladder and reading the fit as a
verdict.** It is the failure mode `corpus/views/TIMELINE.md` identifies as this corpus's
signature — a statistic promoted to a mechanism before the null is stress-tested — and I
reproduced it twice in one sitting. What worked, both times, was *plotting the quantity against
the prediction* rather than fitting a slope to it, and *varying the parameter the claim is
supposed to be uniform in* (`d`).

### The scoping caveat that actually limits this

Our regime has `d = (p−1)/n ∈ [n, 4n]` — `d` is **large**, of order `n`. The ladders run here are
`d ≤ 8`. The `+1/2` excess **plateaus** over `d = 3…8`, which is the encouraging direction, but
`8 ≪ n` and nothing here establishes uniformity in `d`. That is the honest limit of the run.

| claim | tag |
|---|---|
| paired main term `= p^{2k−2}` at `k=3,4` | **[MEASURED]** exponents `4.05–4.06`, `6.05–6.10` |
| non-paired components at `p^{k−1+1/2}` | **[MEASURED]** `d=3…8`, `k=3,4` |
| the `+1/2` offset is stable in `d` and `k` | **[MEASURED]** `+0.43 … +0.54` |
| **checkpoint passes at `k=3` and extends to `k=4`** | **[MEASURED]** — `≤ p^{5/2}`, `≤ p^{7/2}`, both well below the pointwise Weil bound |
| "(V) fails / accidental family at `3∣s`" | **[REFUTED]** — my own reading, twice; `3∣s` is `+0.6` against `+0.5` |
| uniformity in `d` up to `d ≈ n` | **[NOT ESTABLISHED]** — ladders reach `d = 8` |

---

## `[d PUSHED — uniformity in d, the limit the fixed-d ladders left open]`

The fixed-`d` runs reached `d ≤ 8` while our regime has `d = (p−1)/n ∈ [n, 4n]` and `s = n`, i.e.
`s ~ d ~ √p`. So the question is whether the `p^{k−1+1/2}` law is **uniform in `d`**.

**Design change, deliberately.** Instead of fitting another exponent on another short ladder — the
move that produced two wrong readings above — **fix `p` and vary `d` over the divisors of `p−1`**.
Then `p^{k−1+1/2}` is a constant, and any trend in `|F| / p^{k−1+1/2}` is *pure `d`-dependence with
no exponent fitted anywhere*. Script: `experiments/v_twist_uniformity_in_d.py`.

| | `p = 421` (`d = 3…70`) | `p = 601` (`d = 3…60`) |
|---|---|---|
| median `\|F\|/p^{5/2}` | `0.922 → 0.742`, scales **`d^{−0.090}`** | `1.130 → 0.668`, scales **`d^{−0.135}`** |
| sampled max `\|F\|/p^{5/2}` | range **`[3.05, 4.94]`**, `d^{−0.076}` | range **`[3.11, 6.74]`**, `d^{−0.202}` |
| paired `/p^{2k−2}` | `0.988` flat | `0.992` flat |

> **No growth in `d`. The normalised spectrum is flat-to-mildly-decaying across `d = 3…70`, at
> both primes, on the median and on a fixed-size sample of the max. The `p^{k−1+1/2}` law shows no
> `d`-dependence over a 23-fold range of `d`.**

The paired main term stays pinned at `p^{2k−2}` (`0.988`, `0.992`) throughout — the instrument is
stable across the whole sweep.

### `d = 2` is degenerate and it set the sign

At `d = 2` there are only `C(4,3) = 4` multisets and **2** samplable non-paired pairs, and it sits
far below every other `d` (`0.178` and `0.068` against `≈0.9`). Including it flips both fits
positive (`+0.093`, `+0.187` — which is what the raw run printed); excluding it gives `−0.090`,
`−0.135`. **The exclusion is now in the script with the reason stated**, not applied silently.
This is also the third time in this thread that one degenerate point drove a headline, and it is
the same point (`d=2`) that produced the false "clean `p²`" reading earlier.

### Honest limit of this sweep

At large `d` only **300** pairs are sampled out of up to `≈5×10⁷`, so **the true max over all
components at large `d` is not measured** — only the median (unbiased) and a fixed-sample max.
A max over exponentially more components can grow even when the distribution does not. What is
established is that the *distribution* of `|F|/p^{5/2}` does not drift with `d`.

| claim | tag |
|---|---|
| median `\|F\|/p^{k−1+1/2}` flat-to-decaying over `d = 3…70`, two primes | **[MEASURED]** `d^{−0.09}`, `d^{−0.135}` |
| fixed-sample max bounded in `[3.05, 6.74]`, no upward trend | **[MEASURED]** |
| paired main term pinned at `p^{2k−2}` across the sweep | **[MEASURED]** `0.988`, `0.992` |
| `d = 2` is degenerate and sign-setting | **[MEASURED]** 4 multisets, 2 pairs |
| true max over all components at large `d` | **[NOT MEASURED]** — 300 of `~5×10⁷` sampled |
| uniformity in `d` at `d ≈ n` for deployed `n` | **[NOT ESTABLISHED]** — sweep reaches `d = 70` |

---

# `[k PUSHED]` The law holds to `k = 8` — and the checkpoint's threshold was set half a power too low

*Script: `experiments/v_k_high_twist.py` (one ladder for every `k`, plus a null for the
max-over-components effect and a bias calibration off the paired term).*

## Why push `k` rather than add primes

The two hypotheses separate as `k` grows: the measured law is `p^{k−1+1/2}` and the
accidental-family alternative is the main term `p^{2k−2}`, so the gap between them is
`k − 3/2`. At `k = 3` that is one and a half powers of `p`; at `k = 8` it is six and a half.
Pushing `k` sharpens the test four-fold; adding primes only shrinks the error bars.

## Two controls, because this thread has produced two over-reads already

**The null.** The number of non-paired multiset pairs grows fast in `k` (`24` at `k=3`,
`630` at `k=8` for `d=3`), and a max over more components fits a higher exponent even when
every component obeys the law exactly. The script fits a synthetic ensemble — true exponent
`k−1/2`, lognormal scatter matched to the observed residuals, same ladder, same component
count — and prints the expected inflation before the verdict. The **median** component
exponent, which is immune to the effect, is the statistic quoted.

**The bias calibration.** The paired components are known *exactly* (`2k−2`), so they
calibrate the fitting procedure itself: the paired fit comes out at `(2k−2)(1+β)` with
`β ≈ 0.01`, and dividing the non-paired median by the same `(1+β)` removes it. This is a
control the earlier runs did not have — the instrument reports its own bias.

## The ladder `[MEASURED]`

`d = 3` fixed; **one** ladder for every `k`: `p = 31, 43, 61, 79, 103, 139, 181, 241, 313,
409, 541, 709, 937, 1231`.

| `k` | `#pairs` | law `k−1/2` | median | calibrated | **excess over `p^{k−1}`** | worst | null 95% | paired fit |
|---|---|---|---|---|---|---|---|---|
| 3 | 24 | 2.5 | 2.432 | 2.410 | **+0.410** | 2.618 | 3.085 | 4.035 / 4 |
| 4 | 60 | 3.5 | 3.472 | 3.438 | **+0.438** | 3.854 | 3.980 | 6.059 / 6 |
| 5 | 126 | 4.5 | 4.480 | 4.439 | **+0.439** | 4.713 | 4.996 | 8.074 / 8 |
| 6 | 234 | 5.5 | 5.468 | 5.420 | **+0.420** | 6.127 | 6.077 | 10.088 / 10 |
| 7 | 396 | 6.5 | 6.488 | 6.433 | **+0.433** | 7.153 | 7.122 | 12.103 / 12 |
| 8 | 630 | 7.5 | 7.519 | 7.456 | **+0.456** | 8.190 | 8.180 | 14.118 / 14 |

> ### `[FINDING]` The excess over square-root cancellation is a **constant**, `+0.43 ± 0.02`,
> **independent of `k` over `k = 3…8`.** It does not compound. The worst single component
> sits inside the null at every `k` — no individual component beats the law.

Cross-checks at other `d`, `k = 4…6` (shorter range, same design): excess `+0.45, +0.47, +0.49`
at `d = 4`; `+0.48, +0.53, +0.56` at `d = 5`; `+0.62, +0.74` at `d = 7` on a ladder that stops
at `p ≈ 460`, where the calibration itself is least reliable (its paired bias is `+1.6%`
against `+1.0%` at `d = 3`). **The `d`-trend in this column is not clean and is not claimed;**
the `d`-uniformity result stands on the fixed-`p` sweep above, which fits no exponent at all.

## `[THM]` Why it is `+1/2`, exactly, and why the threshold was wrong

Fourier inversion in `ξ` turns the definition inside out — verified to `10^{−15}` relative,
two independent computational routes, in `experiments/v_matching_variety_identity.py`:

```text
   F(J;K)  =  Sum_{(a,b) in V}  rho( Prod a_i^{J_i} / Prod b_i^{K_i} ),
   V = { (a,b) in (F_p^x)^{2k} : Sum a_i = Sum b_i , Sum a_i^2 = Sum b_i^2 },   dim V = 2k-2.
```

Fibring `V` over the matched pair `(u,v) = (Σa, Σa²)` and writing
`A_J(u,v) = Σ_{Σa=u, Σa²=v} ρ^J(a)` gives `F(J;K) = Σ_{(u,v)} A_J conj(A_K)`.

> **Lemma (scaling equivariance).** `A_J(cu, c²v) = ρ^{‖J‖}(c) · A_J(u,v)` for every
> `c ∈ F_p^×`, where `‖J‖ = Σ_i J_i`.
>
> *Proof.* `a ↦ ca` is a bijection of the fibre over `(u,v)` onto the fibre over `(cu, c²v)`,
> and `ρ^J(ca) = ρ^{‖J‖}(c) ρ^J(a)`. ∎

Two corollaries, both verified to machine precision in `experiments/v_scaling_orbit_law.py`:

**(i) The selection rule, from symmetry.** `Φ(u,v) := A_J conj(A_K)` satisfies
`Φ(cu,c²v) = ρ^{‖J‖−‖K‖}(c)Φ(u,v)`; summing over `F_p²` (which `σ_c` permutes) gives
`F = ρ^{‖J‖−‖K‖}(c)F` for all `c`, so `F = 0` unless `‖J‖ ≡ ‖K‖ (mod d)`. This is the
selection rule the runs had been imposing by hand, now a two-line consequence.

**(ii) One dimension carries no cancellation.** On the selection rule, `Φ` is **constant on
the orbits** of `σ_c(u,v) = (cu, c²v)`. Those orbits are: `{(0,0)}`, two orbits of size
`(p−1)/2` on `u = 0`, and `p` orbits of size `p−1` indexed by the invariant `τ = v/u²`.
Orbit count `= p + 3` exactly — measured `34, 46, 64, 100, 142` at `p = 31, 43, 61, 97, 139`.

Equivalently on `V` itself: `c·(a,b) = (ca,cb)` preserves `V`, acts freely, and fixes
`χ_{J,K}` under the selection rule. So cancellation lives on `V/F_p^×`, of dimension `2k−3`:

```text
   |F(J;K)|  ~  (p-1) * p^{(2k-3)/2}  =  p^{k-1+1/2}
```

**which is the measured law.** The campaign's checkpoint threshold `p^{k−1}` treated `V` as
`(2k−2)`-dimensional with full cancellation and forgot the scaling orbit; reaching `p^{k−1}`
would require the `τ`-sum to cancel *below* square-root, which Weil II does not give and
nothing should.

> ### `[CORRECTION]` The `+1/2` is **not a deficit**. It is square-root cancellation,
> correctly accounted on the quotient. `(V)`'s `k`-checkpoint does not merely "pass with a
> half-power to spare" — **it passes exactly**, at `k = 3` through `8`.

The prediction is tested with **no exponent fitted**: `|F| / ((p−1)·p^{k−3/2})` should be
`O(1)` and flat.

| `d, k` | `p` ladder | median of `\|F\|/((p−1)p^{k−3/2})` |
|---|---|---|
| `3, 3` | 31…139 | `1.17, 1.15, 0.98, 1.03, 0.86` |
| `5, 3` | 31…101 | `0.93, 1.03, 0.88` |
| `3, 4` | 31…61 | `1.71, 4.21, 3.24` |

Control: orbit-constancy **fails** off the selection rule, by `10³`–`10⁵`, so the test is
not vacuous.

| claim | tag |
|---|---|
| the law extends to `k = 8`, excess `+0.43 ± 0.02` constant in `k` | **[MEASURED]** 14 primes, one ladder |
| no component beats the law (worst inside the null at every `k`) | **[MEASURED]** |
| `F(J;K) = Σ_V χ_{J,K}` | **[THM]** verified `10^{−15}`, two routes |
| scaling equivariance and the `p+3` orbit count | **[THM]** verified `10^{−13}` |
| the selection rule as a corollary of the symmetry | **[THM]** |
| `p^{k−1}` was the wrong threshold; `p^{k−1/2}` is square-root cancellation | **[DERIV]** |
| square-root cancellation on `V/F_p^×` **proved** (vs. predicted) | **[NOT ESTABLISHED]** — Weil II on the quotient is not carried out here |
| the `d`-trend in the calibrated excess at `d = 5, 7` | **[NOT CLAIMED]** — shortest ladders, largest bias |
