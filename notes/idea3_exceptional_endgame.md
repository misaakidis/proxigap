# Idea 3: the Serre-exceptional endgame — sparsity tested

*2026-07-19. Tests the premise the proposed architecture rests on: an explicitly
enumerable exceptional-prime set, `δ*` by census on it, asymptotic theorem off it.
That is only a dichotomy if the set is **thin**.
`experiments/targetE_exceptional_set.py`.*

---

## 1. Which definition of "exceptional"?

Two readings differ enormously:

- **(a)** `excess > 0` — any collision beyond characteristic zero;
- **(b)** `excess > k·N_3` — excess exceeds the annealed scale `N_3 = s^6/p²`.

**(b) is the reading the theorem actually needs**: `R_3 = (1+o(1))(D_3+N_3)`
already *budgets* for `N_3`, and the measured mean excess is `≍ N_3`
(`targetE_excess.md` §6.3). Excess at the typical scale is not an anomaly, it is
the annealed term.

## 2. Measurement — fraction of prize-window primes that are exceptional

| `s` | #primes | **(a)** `k=0` | `k=1` | `k=3` | **`k=10`** | `k=30` | `max/N_3` |
|---|---|---|---|---|---|---|---|
| 16 | 8 | 0.25 | 0.12 | 0.12 | **0.00** | 0.00 | 3.9 |
| 24 | 13 | 0.23 | 0.08 | 0.00 | **0.00** | 0.00 | 1.7 |
| 32 | 13 | 0.38 | 0.31 | 0.23 | **0.00** | 0.00 | 6.4 |
| 40 | 17 | 0.41 | 0.35 | 0.24 | **0.00** | 0.00 | 6.3 |
| 48 | 27 | 0.41 | 0.30 | 0.15 | **0.00** | 0.00 | 5.8 |
| 56 | 22 | 0.50 | 0.32 | 0.14 | **0.00** | 0.00 | 3.5 |
| 64 | 22 | **0.73** | 0.59 | 0.27 | **0.05** | 0.05 | **67.6** |

### 2.1 Definition (a) is refuted as a basis for the architecture

> **`excess > 0` is a constant — indeed a *rising* — fraction**: `0.25, 0.23,
> 0.38, 0.41, 0.41, 0.50, 0.73` as `s` goes `16 → 64`. On this reading a majority
> of prize-window primes are "exceptional" at `s = 64`, and the trend is upward.
> **"Finite certification on the list" is not finite in any useful sense.**

### 2.2 Definition (b) at `k ≥ 10` is sparse — and that rescues the architecture

`0.00` at every level but `s = 64` (`0.05`). So the primes carrying a *large*
excess are rare.

> **Idea 3's architecture survives, but only under reading (b).** The dichotomy
> must be
>
> - **off the list**: `excess = O(N_3) = O(s²)` — an *asymptotic bound*, **not**
>   `excess = 0`;
> - **on the list**: `excess ≫ N_3`, sparse, certified by census.

### 2.3 A constraint idea 3 did not specify

§2.1's rising `k=0` fraction implies that **asymptotically almost every prime has
*some* excess**. So the off-list theorem cannot be "no exceptional collisions"; it
must be a *size* statement tolerating the annealed term. That is a real shape
constraint on the final theorem, and it was not part of the proposal.

## 3. Honest scope — two caveats that matter

1. **The `0.00` entries are weak evidence.** With 8–27 primes per row, `0.00`
   means "none in this sample", i.e. `< 1/n` — at `s = 24` that is only `< 7.7%`.
   **Sparsity at `k = 10` is suggested, not established**; it needs windows an
   order of magnitude wider, which is exactly the sampling lesson this session
   already learned the hard way (`targetE_spikes_are_a_tail.md` §6).
2. **The whole spike phenomenon leans on one point.** `max/N_3` is `1.7 – 6.4`
   at every level except `s = 64`, where it is `67.6` — the `p = 7937` point that
   §§8–11 of `targetEprime.md` dissect. Wider windows do show others
   (`s = 96, p = 5857`), but within *this* window the effect is essentially one
   prime. **Much of this session's spike analysis rests on a single data point**,
   and that should be said plainly.

## 4. What was **not** tested: enumerability

Idea 3's other half — that the exceptional set is *explicitly enumerable* as the
primes dividing a listed poly-size family of resonance invariants — is
**untested**. Testing it needs the forward direction: enumerate all weight-6
invariants with `|N(x)| ≤ H` at a given `s` *a priori*, take the primes dividing
those norms, and check that the observed bad primes all appear. I did not do this;
at `s = 16` it is `≈ 10⁶` orbits each needing a degree-8 resultant, which is the
cheapest case and still substantial.

**That forward test is the decisive one for idea 3**, and it is the natural next
experiment. §11.5 of `targetEprime.md` supplies the shape of what would be
listed: at `p = 7937` the dominant object is a *single* element whose unit orbit
covers 10 of 34 collision orbits.

## 5. Verdict

| component of idea 3 | status |
|---|---|
| exceptional set thin under `excess > 0` | **refuted** — rising fraction, `0.73` at `s=64` |
| exceptional set thin under `excess ≫ N_3` | **supported, weakly** — `0.00`–`0.05`, small samples |
| dichotomy architecture is viable | **yes, under reading (b)** |
| off-list theorem must be `O(N_3)`, not `excess = 0` | **new constraint** (§2.3) |
| exceptional set explicitly enumerable | **`[UNTESTED]`** — the decisive check (§4) |

**Net**: the architecture is coherent and the sparsity premise survives under the
right definition, with the caveat that the evidence is thin and one data point is
doing a lot of work. The enumerability half — the part that would actually make it
a *decidable* dichotomy — remains unexamined.

---

## 6. The forward test, attempted — and a correction to my own §8.1

*`experiments/targetE_forward_test.py`, `s = 16` (degree 8, the only feasible
level).*

### 6.1 What the enumeration showed

All weight-6 invariants at `s = 16` were enumerated exactly: `29953` distinct
coefficient vectors (as multiset pairs `A, B ∈ μ_16³`, deduplicated after reducing
`ζ^{j+8} = −ζ^j`). Then:

| norm bound `H` | invariants with `\|N(x)\| ≲ H` |
|---|---|
| `10⁵` | 29904 / 29953 — **99.8%** |
| `2000` | 17408 / 29953 — **58%** |

> **Small norms are the rule, not the exception.** The forward test as posed
> degenerates: a norm cut that keeps most of the family cannot produce a sparse
> prime list.

### 6.2 Why — and where my §8.1 argument was sloppy

`targetEprime.md` §8.1 argued the spike invariants are exceptional because
`|N(x)| ≤ 6^{φ(s)}` while the observed norms were tiny. **That compares against
the maximum, which is the wrong baseline.** Each conjugate `σ_k(x)` is itself a
sum of six roots of unity, of *typical* modulus `√6`, so

    typical |N(x)| ≈ 6^{φ(s)/2},   not  6^{φ(s)}.

Re-running the comparison against the right baseline:

| `s` | max `6^{φ(s)}` | **typical `6^{φ(s)/2}`** | observed | **obs / typical** |
|---|---|---|---|---|
| 16 | `1.7·10⁶` | `1.3·10³` | `1.08·10⁴` | **8.3 — ABOVE typical** |
| 32 | `2.8·10¹²` | `1.7·10⁶` | `2.95·10⁵` | 0.18 |
| 64 | `8.0·10²⁴` | `2.8·10¹²` | `3.17·10⁴` | **1.1·10⁻⁸** |

> **§8.1's conclusion survives at `s = 64`** — the resonance norms are eight
> orders of magnitude below *typical*, which is a genuine anomaly and does not
> depend on the sloppy baseline. **But the same reasoning applied at `s = 16`
> gives the wrong answer**: there the bad prime's invariant has norm *above*
> typical. The "exceptionally small norm" signature is a **large-`s`
> phenomenon**, not a universal one, and §8.1 should have said so.

### 6.3 Consequence: the forward test is feasible only where it is uninformative

- At `s = 16` there is **no norm separation** to exploit (§6.1–6.2), so the
  enumerable-list premise has nothing to bite on.
- At `s = 64`, where the separation is real (`10⁻⁸` of typical), enumeration means
  `~10¹⁰` weight-6 invariants of degree 32 — **out of reach here**.

> **The forward test is uninformative where it is feasible and infeasible where it
> is informative.** That is a genuine methodological obstruction, not a scheduling
> problem, and it is the honest outcome of attempting idea 3's decisive check.

### 6.4 The asymptotic reading is favourable, though

Resonance norms scale like `2^k·p ≈ s²`, while typical norms scale like
`6^{φ(s)/2} = 6^{s/4}`. **The gap grows super-exponentially in `s`.** So the
small-norm family really should become vanishingly sparse for large `s` — which is
what idea 3 needs — while being invisible at the small `s` that are computable.

**This is testable in principle at `s = 32`** (degree 16, `obs/typical = 0.18` —
separation beginning to appear), which is the natural next step and was not
attempted here.

## 7. Revised verdict on idea 3

| component | status |
|---|---|
| thin under `excess > 0` | **refuted** (§2.1) |
| thin under `excess ≫ N_3` | **supported, weakly** (§2.2) |
| off-list theorem must be `O(N_3)` | **new constraint** (§2.3) |
| small-norm signature is universal | **refuted** — large-`s` only (§6.2) |
| forward test / explicit enumerability | **`[BLOCKED]`** — §6.3 |
| asymptotic separation grows | **`[PLAUSIBLE]`** — `s²` vs `6^{s/4}` (§6.4) |

---

## 8. The `s = 32` probe: §6.4's prediction is **REFUTED**

*`experiments/targetE_s32_probe.py`. `s = 32` is the largest level where the full
family is enumerable, and §6.4 predicted separation would "just be appearing"
there. It is not.*

### 8.1 The family, exactly

Reducing `ζ^{L+16} = −ζ^L`, each of the six terms of `x = Σ₃ζ^a − Σ₃ζ^b`
contributes `±e_j` **independently** (the `a`/`b` choice and the `L ≥ 16` choice
each flip a sign, both free). So the family is *exactly*

    { c ∈ ℤ¹⁶ : |c|₁ ≤ 6, |c|₁ even }  —  **1,594,368 elements**,

with no realizability check needed. All `1,594,368` norms computed exactly
(negacyclic determinants, batched).

### 8.2 The observed "resonance" is the **median**

| quantile | q1 | q10 | q25 | **q50** | q75 | q90 | q99 |
|---|---|---|---|---|---|---|---|
| `\|N(x)\|` | `1.9·10²` | `5.5·10³` | `5.0·10⁴` | **`3.06·10⁵`** | `2.3·10⁶` | `1.9·10⁷` | `8.3·10⁸` |

The invariant at the `s = 32` worst prime (`p = 577`) has `|N| = 295424`.

> **Fraction of the family with `|N| ≤ 295424`: 0.4889.** The observed invariant
> sits at the **49th percentile** — it is a *completely typical* element.
> **There is no small-norm anomaly at `s = 32` whatsoever.**

### 8.3 My `6^{φ(s)/2}` heuristic was also wrong

§6.2 estimated typical `|N| ≈ 6^{φ(s)/2} = 1.68·10⁶` at `s = 32`. The measured
median is `3.06·10⁵` — **5× smaller**, and `71.8%` of the family lies below the
heuristic value. The heuristic is a poor baseline; **empirical medians are the
right one**, and I should have measured before extrapolating.

### 8.4 Recomputed against empirical medians

Fitting `median ≈ C^{φ(s)}` from the two measured levels (`1.8·10³` at `s=16`,
`3.06·10⁵` at `s=32`) gives `C ≈ 1.90`, hence an *extrapolated* median
`≈ 8.9·10⁹` at `s = 64`:

| `s` | median | observed | **obs / median** |
|---|---|---|---|
| 16 | `1.8·10³` | `1.08·10⁴` | **6.0** — above |
| 32 | `3.06·10⁵` *(measured)* | `2.95·10⁵` | **0.96** — *at* the median |
| 64 | `8.9·10⁹` *(extrapolated)* | `3.17·10⁴` | **3.6·10⁻⁶** |

> **The separation appears between `s = 32` and `s = 64`, not at `s = 32`.** At
> `s = 16` and `s = 32` the worst prime's invariant is typical; only at `s = 64`
> is it anomalous, by ~5–6 orders of magnitude.

### 8.5 What survives, and a new caveat

- **`targetEprime.md` §8.1's `s = 64` anomaly survives** — it is robust to the
  baseline correction (`10⁻⁸` of the heuristic, `10⁻⁶` of the extrapolated
  median). The *conclusion* has now been checked against three different
  baselines and holds each time.
- **§6.4's "s = 32 is where separation begins" is refuted**, and with it the
  hope that `s = 32` offers a cheap window onto the phenomenon.
- **New caveat**: the `s = 64` comparison now rests on an **extrapolated** median
  (`C ≈ 1.90` fitted from two points), not a measured one. The anomaly is `10⁻⁶`,
  so it survives even a large extrapolation error — but it is no longer a purely
  measured statement, and the fit has two points.

### 8.6 Consequence for idea 3

The enumerable-list premise needs a norm cut that is *both* sparse and contains
the bad primes' invariants. §8.2 shows that at every enumerable level the
invariants are typical, so **no such cut exists where we can compute**, and at
`s = 64` where the cut would exist, the family is `~10¹⁰`.

> **§6.3's obstruction is confirmed and sharpened**: it is not that `s = 32` was
> merely too small — `s = 32` shows *zero* separation, so the crossover is
> abrupt and lies above the computable range entirely.

---

## 9. Measured medians at `s = 48, 64, 96` — and a measure ambiguity I had missed

*`experiments/targetE_median_sampled.py`. `|N(x)| = ∏_{k coprime to s} |x(ζ^k)|`
computed straight from the **exponents**, so no cyclotomic reduction is needed and
any `s` works — including `s = 48`, where `Φ_48 = t¹⁶ − t⁸ + 1` and the
coefficient-vector description of §8.1 fails outright.*

### 9.1 The validation failed, and that is the finding

The run was designed to reproduce §8.2's exact `s = 32` median of `3.06·10⁵`.
**It gave `3.58·10⁴` — a factor 8.5 off.** Neither is wrong; they measure
different things:

| measure | `s=32` median | what it weights |
|---|---|---|
| §8.2, exact enumeration | `3.06·10⁵` | uniform over **distinct** `x` |
| §9, sampling | `3.58·10⁴` | uniform over **`(A,B)` pairs** |

Small-support `x` arise from more `(A,B)` pairs *and* have smaller norms, so
multiplicity-weighting pulls the median down. **The `(A,B)` measure is the correct
one here**: `excess` counts pairs, and the observed invariants came from actual
collision pairs. §8.2 used the other one.

> §8.2's *conclusion* survives — under the `(A,B)` measure the `s=32` observed
> invariant sits at `8.2×` the median, i.e. just above `q75 = 2.74·10⁵`. Still
> typical, still no anomaly. **But "the 49th percentile" was computed against the
> wrong reference distribution** and should read "roughly the 76th".

### 9.2 The answer at `s = 48`: the median is governed by `φ(s)`, not `s`

| `s` | `φ(s)` | **median `\|N\|`** | q25 | q75 |
|---|---|---|---|---|
| 16 | 8 | `1.96·10²` | `3.4·10¹` | `8.7·10²` |
| **32** | **16** | **`3.58·10⁴`** | `2.69·10³` | `2.74·10⁵` |
| **48** | **16** | **`3.27·10⁴`** | `2.69·10³` | `2.64·10⁵` |
| **64** | **32** | **`8.70·10⁸`** | `2.17·10⁷` | `1.35·10¹⁰` |
| **96** | **32** | **`7.76·10⁸`** | `2.58·10⁷` | `1.51·10¹⁰` |

> **`s = 32` vs `s = 48` (both `φ = 16`): `3.58·10⁴` vs `3.27·10⁴` — within 10%,
> with matching quartiles. `s = 64` vs `s = 96` (both `φ = 32`): `8.70·10⁸` vs
> `7.76·10⁸` — within 12%.**
>
> **The norm distribution depends only on the degree `φ(s)`, not on `s`.**

Hence a clean law — `ln(median)/φ` is `0.660, 0.655, 0.643` across `φ = 8,16,32`:

    median |N(x)| ≈ 1.92^{φ(s)}.

**Note for the record**: `s = 48` therefore does *not* interpolate the gap to
`s = 64`, since `φ(48) = φ(32) = 16`. The degree gap `16 → 32` is untouched by it.
What it does buy is §9.2's structural fact, which is arguably more useful.

### 9.3 The `s = 64` extrapolation is replaced by measurement — and it was 10× off

§8.4 extrapolated `median(64) ≈ 8.9·10⁹` from two points. **Measured: `8.70·10⁸`
— an order of magnitude lower.** The caveat flagged in §8.5 was justified.

Recomputing the anomaly against measured baselines under the correct measure:

| `s` | median (measured) | observed | **obs / median** |
|---|---|---|---|
| 16 | `1.96·10²` | `1.08·10⁴` | **55** — far above |
| 32 | `3.58·10⁴` | `2.95·10⁵` | **8.2** — above |
| 64 | `8.70·10⁸` | `3.17·10⁴` | **3.7·10⁻⁵** |

> **The `s = 64` anomaly survives on a fully measured baseline** — `3.7·10⁻⁵`,
> about four and a half orders below the median. It has now been checked against
> four independent baselines (max `6^{φ}`, the `6^{φ/2}` heuristic, an
> extrapolated median, and a measured `(A,B)`-weighted median) and holds in every
> one. **And `s = 16, 32` remain non-anomalous — indeed *above* median.**

### 9.4 Status

| claim | status |
|---|---|
| median depends on `φ(s)` only | **`[MEASURED]`** — 2 independent pairs, ≤12% |
| `median ≈ 1.92^{φ(s)}` | **`[MEASURED]`** — `ln/φ` flat to 3% over `φ = 8→32` |
| `s = 64` anomaly | **robust** — four baselines, now including a measured one |
| §8.2's "49th percentile" | **corrected to ~76th** (wrong reference measure) |
| §8.4's extrapolated median | **superseded** — was 10× high |
| the abrupt `φ=16 → φ=32` crossover | **`[OPEN]`** — unexplained, and now sharper: it is a *degree* crossover, not an `s` crossover |

---

## 10. Probing `φ = 64` (`s = 128, 192`): the crossover is **not** an artifact

*`experiments/targetE_s128_probe.py`. §9.4 flagged the `φ=16 → φ=32` crossover as
unexplained, and I noted the risk that "the anomaly" was really a property of the
single point `(s=64, p=7937)` this session leaned on throughout. This tests that.*

### 10.1 The median law at `φ = 64` — holds, but the exponent drifts

| `s` | `φ` | median | `ln(median)/φ` |
|---|---|---|---|
| 16 | 8 | `1.96·10²` | 0.660 |
| 32 | 16 | `3.58·10⁴` | 0.655 |
| 64 | 32 | `8.70·10⁸` | 0.643 |
| **128** | **64** | **`5.06·10¹⁷`** | **0.637** |
| **192** | **64** | **`4.03·10¹⁷`** | **0.633** |

- **`φ`-only law**: `s=128` vs `s=192` agree to **20%** — supportive but looser
  than the ≤12% at `φ ≤ 32`. On 60k samples rather than 200k, so partly noise.
- **The exponent is not constant.** `ln(median)/φ` drifts `0.660 → 0.633`, i.e.
  `median ≈ C^{φ}` with `C` decreasing `1.934 → 1.884`. **§9.2's `1.92^{φ}` fit
  over-predicts `φ=64` by 2.7×** (`1.35·10¹⁸` vs `5.06·10¹⁷`). The law is a good
  description, not an extrapolation tool — the third time this session that a
  fitted extrapolation in this line has been off by a factor.

### 10.2 The anomaly persists — and that settles the artifact worry

Worst prime at `s = 128`: `p = 9473`, excess `69120`, **16** free collision
orbits. Their invariant norms against the measured median `5.06·10¹⁷`:

    6.0e-06, 6.0e-06, 1.18e-01, 5.21e-01, 7.07e-01, 7.07e-01, 4.01e+00, 3.28e+02

| `φ` | `s` | **min obs / median** |
|---|---|---|
| 8 | 16 | **55** — above median |
| 16 | 32 | **8.2** — above median |
| 32 | 64 | **1.8·10⁻⁵** |
| **64** | **128** | **6.0·10⁻⁶** |

> **The crossover is confirmed at an independent level.** `φ = 64` shows the same
> signature as `φ = 32` — indeed a smaller minimum — while `φ = 8, 16` show none.
> **The anomaly is not an artifact of `(s=64, p=7937)`**, which was the specific
> worry. The `φ=16 → φ=32` crossover is a real feature.

### 10.3 But the *fraction* of anomalous invariants falls sharply

| `s` | orbits at worst prime | anomalously small (`≪` median) | fraction |
|---|---|---|---|
| 64 | 34 | 18 (the three `2^k·p` classes) | **53%** |
| 128 | 16 | 2 | **12.5%** |

At `s = 128` most invariants at the worst prime are *typical* (ratios `0.12` to
`328`); only two are anomalous. **So the resonance structure is present at
`φ = 64` but no longer dominant** — the `s = 64` picture (§11.5 of
`targetEprime.md`: one class of 10 covering 29% of the spike) does not repeat in
that form.

### 10.4 Net

| claim | status |
|---|---|
| median depends on `φ(s)` only | **holds at `φ=64`**, 20% (looser) |
| `median ≈ 1.92^{φ}` | **drifts** — `C: 1.934 → 1.884`; over-predicts `φ=64` by 2.7× |
| the `φ=16 → φ=32` crossover is real | **`[CONFIRMED]`** at `φ=64` — *not* an artifact of one point |
| resonance structure dominates at the worst prime | **`[WEAKENED]`** — 53% at `s=64`, 12.5% at `s=128` |
| why the crossover happens | **`[OPEN]`** — unchanged |

**The load-bearing worry is resolved in the favourable direction, and a secondary
claim weakened in the unfavourable one.** That combination — the structural fact
survives, the quantitative dominance does not — is the same shape as most of this
session's results.

---

## 11. The crossover is **ORDER STATISTICS** — deflating §§8–10 and much of `targetEprime.md` §§8–11

*`experiments/targetE_crossover_explained.py`. Asked why the crossover sits at
`φ=32`; tested the deflationary hypothesis before accepting a structural one.*

### 11.1 The test

`ln|N(x)|` is a sum over `φ(s)` conjugates, so it has substantial spread, and the
minimum over `k` collision orbits sits near the `1/(k+1)` quantile. If the
observed minima sit at their order-statistic percentiles, **no structure is
needed**.

| `s` | `φ` | `k` orbits | obs min `\|N\|` | obs/median | **obs percentile** | **`1/(k+1)`** |
|---|---|---|---|---|---|---|
| 16 | 8 | 2 | `1.08·10⁴` | `55` | **0.977** | 0.333 |
| 32 | 16 | 4 | `2.95·10⁵` | `8.3` | **0.756** | 0.200 |
| **64** | **32** | **34** | `1.59·10⁴` | `1.8·10⁻⁵` | **0.0208** | **0.0286** |
| **128** | **64** | **16** | `3.04·10¹²` | `6.1·10⁻⁶` | **0.0705** | **0.0588** |

> **At `φ = 32` and `φ = 64` the observed minimum sits essentially exactly where
> the minimum of `k` independent draws should**: `0.0208` vs `0.0286`, and
> `0.0705` vs `0.0588`. At `φ = 8, 16` the observed minima are *above* the
> order-statistic prediction — i.e. if anything the collision invariants there are
> unusually **large**, and with 2 and 4 draws that is noise.

**The `obs/median` column falls six orders of magnitude while the *percentile*
stays in the same ballpark.** The crossover is entirely (a) the widening of the
norm distribution with `φ` and (b) the growth in the number of collision orbits.
**There is no phase transition and no small-norm anomaly.**

### 11.2 What this deflates — my own claims, in order

- **`targetEprime.md` §8.1, "the spike invariants have exceptionally small
  norm": DEFLATED.** They sit at the 2nd percentile, which is exactly where the
  minimum of 34 draws belongs. I compared against the maximum (corrected in §6.2),
  then the heuristic, then the median — and never against the *order statistic*,
  which is the right comparison and the one that dissolves the effect.
- **The "resonance form `N = 2^k·p`": largely DEFLATED too.** Given `|N|` at the
  2nd percentile (`≈1.6·10⁴`) and `p | N` with `p = 7937`, the cofactor `N/p` is
  forced to be tiny — `2, 4, 8` are the only options available. The factorisation
  is a *consequence* of the size plus divisibility, not an independent signature.
- **`targetEprime.md` §11's "one associate class of 10": largely DEFLATED.** If
  ten invariants all have `N = 4p` exactly and all lie in `𝔭`, their ideal is
  forced to be `π²𝔭` (unique factorisation, `N(π)=2`), so they *must* be
  associates. The associate test confirmed a fact that the norm value already
  implied.
- **Idea 4's confirmation (§8): substantially weakened.** I credited it as
  "confirmed, more strongly than §8 credited" — that was wrong.
- **§10.2's "crossover confirmed at an independent level": correct but
  misleading.** `φ=64` does reproduce `φ=32`; both are order statistics.

### 11.3 What survives

- **The excess and the spikes themselves** — measured, real, unaffected.
- **The two-component law** (`targetE_tail_law.md`) — unaffected.
- **The FRI-tower structure** — `x ∈ ℤ[ζ_s]`, `y ∈ ℤ[ζ_{s/2}]`, `R_3` as
  consecutive-level first-moment matching (`targetEprime.md` §§6.1, 7.1). These
  are theorems about the *conditions*, not about norm sizes.
- **`R_3(ℂ)` closed form and the Lam–Leung/FRI identification** — theorems,
  untouched.
- **Idea 2's low class-concentration**, but *reinterpreted*: few classes share `𝔭`
  because small norms force determined ideals, not because of a privacy mechanism.

### 11.4 The methodological point

The right null for "is this quantity anomalously small?" is not the maximum, nor a
heuristic scale, nor even the median — it is **the order statistic for the number
of draws that produced it**. I used the first three across §§8–10 and reached a
structural conclusion each time; the fourth dissolves it. **Four baselines agreed
with each other and were all the wrong comparison.**

> Agreement among several wrong baselines is not corroboration.
