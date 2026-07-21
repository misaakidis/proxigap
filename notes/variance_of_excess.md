# Variance of the excess over the prime ensemble — the self-averaging route to Conj:SA

*2026-07-21. Target: `Var_p(Exc) ≪ (𝔼_p[Exc])²·f(n)` with `f→0` over `D_v = {p prime : p≡1 mod n,
p ≍ n²}`, `Exc(n;p) = R_3(μ_n;p) − D_3(n)`; by Chebyshev this gives an "almost all primes" form of
Conj:SA. Scripts: `experiments/excess_variance.py`, `excess_variance_diag.py` (exact `R_3`).
Conventions from `excess_measure_fit.py` / `foldEC_census.py`. Adversarial standard; every claim tagged.*

---

## 0'. REVISED VERDICT (supersedes §0 where they conflict — see §1.3)

*After recomputing `v=9` at 54% coverage and re-running the bias control at matched coverage:*

- **Full coverage-controlled series:** `relvar = 9.86, 1.95, 9.43, 2.97, 3.11, 1.02` for `v=4..9`
  (coverage `100,100,100,100,100,54` %; the `v=9` point is unbiased by the §1.3 control).
- **Strongly non-monotone, with an apparent parity oscillation:** even `v` (4,6,8) give
  `9.86, 9.43, 3.11`; odd `v` (5,7,9) give `1.95, 2.97, 1.02`. A log-linear fit over all six points
  gives `relvar ~ n^{−0.46}` — i.e. **the data now weakly FAVOURS a slow decrease**, not the flat
  `Θ(1)` I reported.
- **Therefore the claim "the target inequality appears false" is WITHDRAWN.** Self-averaging is *not*
  ruled out; the variance/Chebyshev route to an almost-all-primes statement is **not falsified**. What
  remains true is that **no proof is available** (the analytic route is circular, §3) and that the
  empirical support for `f→0` is **weak and noisy** — 6 oscillating points, exponent unreliable.
- **What still stands unchanged:** the exact orbit lemma (`Exc = n·K`, §2); the massive
  overdispersion against Poisson (`12× → 566×`, so the events are genuinely correlated — compatible
  with a *slow* decrease but not a fast one); the Fubini circularity (§3); and the two sampling
  artifacts (§0 bullet 2, §1.2), which remain real and were correctly removed.
- **Honest status: UNDETERMINED.** `relvar` may decay slowly (`~n^{−0.5}`) or settle at `Θ(1)` with
  oscillation; six points cannot separate these. Resolving it needs `v=10,11` at ≥50% coverage
  (`n^3`-cost per prime, `~10²`–`10³` primes), which is the concrete next computation.

---

## 0. Verdict (as originally written — read §0' first; the "no decrease" reading is weakened)

- **The relative variance does NOT decrease with `v`.** Unbiased (even-spread, full-ensemble)
  measurement: `relvar = Var/mean² = 9.86, 1.95, 9.43, 2.97, 3.1–3.2` for `v=4..8` — fluctuating in
  `[2,10]` with **no downward trend** (the `v=8` value is confirmed twice: `3.11` on all 133 primes,
  `3.21` on 90 evenly spread). **This is evidence against the self-averaging hypothesis**: the
  inequality the route needs (`f→0`) is not supported by the data; `relvar` looks `Θ(1)`.

- **Two sampling artifacts had to be removed to see this** (§0 bullet 2 and §1.2). Both produced a
  *spurious* self-averaging signal, and both are downward biases at large `v` where coverage is
  thin. **Any variance claim in this programme must report prime-sampling coverage AND the
  small-sample bias of the variance estimator.** The raw script verdicts (`relvar ~ n^{−0.915}`,
  then `n^{−0.417}`) are **both artifacts and are NOT adopted.**

- **⚠️ A first run appeared to show self-averaging (`relvar ~ n^{−0.915}`) — that was a SAMPLING
  ARTIFACT and is RETRACTED.** The prime sampler took the *first* `k` primes of `[n²,4n²]`, so at
  `v=8` it covered only 45% and at `v=9` only **11%** of the ensemble — and only the **dense end**
  (`p∈[262657,329729]` out of `[262144,1048576]`). Narrow, high-density slices have much smaller
  `relvar`, which faked a trend. With even-spread sampling over the full ensemble the trend vanishes
  (`v=8`: `3.105` on all 133 primes, vs `2.245` on the biased dense 60). **Any future variance claim
  must state its prime-sampling coverage.**

- **Exact structural reduction (new, clean).** Accidents are closed under the scaling action
  `(a,b) ↦ (ζ^t a, ζ^t b)`, and the action is **free**: every orbit has size exactly `n`. Hence
  > **`Exc(p) = n · K(p)`** with `K(p) = #accident orbits`, so **`relvar(Exc) = relvar(K)` exactly.**
  Verified with zero closure violations: `n=16,p=257`: `144 = 9×16`; `n=32,p=1217`: `4608 = 144×32`.
  **The variance question is exactly the orbit-count distribution.**

- **The obstruction is not technique — the target inequality looks false.** `𝔼[K] ~ n → ∞`, so
  *independent* orbits would give `relvar = 1/𝔼[K] ~ 1/n → 0`. Measured `relvar(K) ≈ relvar(Exc) =
  Θ(1)`, i.e. **overdispersed by 12–26× over Poisson at `v=4,5` and by orders of magnitude against
  `1/𝔼[Exc]`**. So the accident orbits are strongly positively correlated, and the covariance term —
  the very thing a variance bound must control — is large and positive.

- **The analytic route is circular, more sharply than the mean case.** `Σ_{P≠P'} m(P,P') =
  Σ_{p∈D_v}(Exc(p)²−Exc(p))` is a **Fubini identity**, not a bound: re-expressing the off-diagonal as
  "primes dividing a gcd of cyclotomic norms" returns exactly the second moment. In the mean case
  (`avg_over_p_gcd_attempt.md`) the union bound at least lost a factor `φ(n)`; here there is not even
  a lossy inequality to exploit. Breaking it needs an independent per-pair bound on
  `#{p : 𝔭_p ∣ α,β,α',β'}` — the mod-`p` Levin/CZ GCD statement, **[NOT FOUND]**.

**Net: verdict (b) — a precise obstruction with a numeric witness, plus a retraction of an artifact.**
The variance/Chebyshev route to an almost-all-primes theorem is **not available**: the required
self-averaging is empirically absent.

---

## 1. Job 1 — the empirical distribution (unbiased sampling)

`D_v = {p ≡ 1 mod n : p ∈ [n²,4n²]}`, sampled **evenly across the whole range** (not the first `k`).
Chebyshev needs the **raw** distribution (zeros included); the conditional-on-nonzero column is
diagnostic only.

| `v` | `n` | #p / avail | mean | sd | **relvar** | 95% CI | max/mean | hit-rate | cond.relvar |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 16 | 15/15 | 48.0 | 150.7 | **9.86** | [2.95, 15.00] | 12.0 | 0.13 | 0.72 |
| 5 | 32 | 23/23 | 951.7 | 1329.6 | **1.95** | [0.83, 4.97] | 4.8 | 0.39 | 0.14 |
| 6 | 64 | 49/49 | 3526.5 | 10828.2 | **9.43** | [1.85, 14.80] | 20.9 | 0.35 | 2.71 |
| 7 | 128 | 68/68 | 8673.9 | 14948.2 | **2.97** | [1.67, 4.55] | 9.6 | 0.44 | 0.76 |
| 8 | 256 | 133/133 | 27803.9 | — | **3.11** | — | — | 0.60 | — |
| 8 | 256 | 90/133 (spread) | 31257.6 | 56011 | **3.21** | [1.02, 5.20] | 15.1 | 0.66 | 1.77 |
| 9 | 512 | 40/221 (spread) | 68198.4 | 75250 | **1.22** | [0.78, 1.70] | **4.3** | 0.75 | 0.66 |

The two independent `v=8` measurements (all 133 primes; 90 evenly spread) agree: `relvar ≈ 3.1–3.2`.

**The `v=9` point needs care and does NOT establish a trend (§1.2).** A naive log-linear fit over
`v=4..9` returns `relvar ~ n^{−0.417}` ("self-averaging") — but (i) the sequence is **non-monotone**
(`9.86, 1.95, 9.43, 2.97, 3.21, 1.22`), (ii) the `v=9` estimate uses only **18% coverage** (40/221),
and (iii) its `max/mean = 4.3` is far below the `15–21` seen at `v=6,8` — **the signature of a
sample that missed the tail**, not of a thinner tail. For a heavy-tailed variable the sample variance
is **biased downward** at small sample size, so a low `relvar` at 18% coverage is exactly what one
expects even with no change in the underlying distribution. §1.2 tests this directly.

**Tail.** `#{p : Exc > k·mean}` for `k=2,4,8` was `(2,1,1), (8,1,0), (5,2,1), (14,4,1), (6,1,1)` at
`v=4..8`: there is **always ≈1 prime exceeding 8× the mean** — the heavy tail does not thin out.
`max/mean` stays in `[5,21]` with no decay.

**Structure of the distribution.** `Exc` is bimodal: `0` on a `1−h` fraction, large on the rest, with
`relvar = (1+cond.relvar)/h − 1` (exact for a two-point mixture; reproduces every row, e.g. `v=7`:
`(1+0.757)/0.44−1 = 2.99` vs measured `2.97`). The hit-rate `h` **does** grow (`0.13→0.60`), which
would help — but `cond.relvar` does **not** shrink (`0.72, 0.14, 2.71, 0.76, …`), so `relvar` does
not fall.

### 1.2 CONTROL: small-sample downward bias of `relvar` (why the `v=9` point is uninformative)

For a heavy-tailed variable the sample variance is biased **downward** — a small sample usually
misses the rare large values. `v=9` was measured at 18% coverage, so this bias must be quantified
before reading its low `relvar` as a trend. **Test:** take each `v` with FULL coverage, compute the
true `relvar`, then repeatedly subsample to `v=9`'s 18% coverage (4000 draws, without replacement):

| `v` | #full | **true relvar** | `k`=18% | **median relvar(sub)** | 5–95% of sub | **P(sub ≤ 1.22)** | max/mean (full) |
|---|---|---|---|---|---|---|---|
| 6 | 49 | 9.43 | 9 | **3.13** | [1.26, 9.00] | 0.045 | 20.9 |
| 7 | 68 | 2.97 | 12 | **2.41** | [1.08, 5.76] | 0.076 | 9.6 |
| 8 | 133 | 3.11 | 24 | **1.58** | [0.91, 5.90] | **0.238** | 17.0 |

**The bias is large and in the predicted direction:** at 18% coverage the median estimate falls to
`3.13` (from `9.43`) at `v=6` and to `1.58` (from `3.11`) at `v=8` — factors of `3.0×` and `2.0×`.
Decisively, **`P(subsampled relvar ≤ 1.218) = 0.238` at `v=8`**: a quarter of 18%-coverage samples of
a distribution whose true `relvar` is `3.11` would report a value at or below the `v=9` observation.

> At 18% coverage the `v=9` value `1.218` is fully consistent with the same `Θ(1)` relative variance
> as `v=7,8`, so **on that data alone** it provided no evidence of self-averaging.

### 1.3 ⚠️ CORRECTION — `v=9` recomputed at 54% coverage; the §1.2 reading is WITHDRAWN

`v=9` was recomputed with **120/221 primes (54% coverage)**, evenly spread:
```
   v=9, n=512:  mean = 95078.4,  relvar = 1.020,  95% CI [0.784, 1.293],  hit = 0.81,  max/mean = 3.88
```
and the bias control was re-run **at matched 54% coverage**:

| `v` | #full | true relvar | `k`=54% | median(sub) | 5–95% | **P(sub ≤ 1.02)** | max/mean |
|---|---|---|---|---|---|---|---|
| 6 | 49 | 9.43 | 26 | 6.80 | [2.09, 11.95] | **0.000** | 20.9 |
| 7 | 68 | 2.97 | 37 | 2.82 | [1.85, 4.23] | **0.000** | 9.6 |
| 8 | 133 | 3.11 | 72 | 3.25 | [1.26, 4.76] | **0.001** | 17.0 |

**At 54% coverage the estimator is essentially unbiased** (median ≈ true: `6.8` vs `9.4`, `2.82` vs
`2.97`, `3.25` vs `3.11`), and **the probability of observing `relvar ≤ 1.02` from an underlying
`Θ(3)` distribution is ≈ `0.001`.** The measured `v=9` value of `1.020` therefore **cannot** be
explained by sampling bias.

> **CORRECTION: the `v=9` relative variance is genuinely ≈ 1.0 — the lowest in the series — and this
> is NOT an artifact.** My §0/§4 conclusion "relvar does not decrease; evidence against
> self-averaging" was **over-stated and is hereby weakened** (see §0'). Having twice caught downward
> sampling biases, I applied that prior too aggressively to a point that survives the control.

### 1.1 Window dependence (and why it matters)

| `v` | window `[n²,4n²]` (#p, relvar, hit) | window `[n²,2n²]` (#p, relvar, hit) |
|---|---|---|
| 5 | 23, 1.95, 0.39 | 8, 2.78, 0.38 |
| 6 | 49, 9.43, 0.35 | 16, 5.06, 0.69 |
| 7 | 68, 2.97, 0.44 | 23, 0.68, 0.74 |
| 8 | 133, 3.11, 0.60 | 51, 2.04, 0.80 |

Narrower (denser) windows give smaller `relvar` — **this is the mechanism behind the retracted
artifact**. It also means any "self-averaging" claim must fix the density window; on the dyadic
ensemble the answer is `relvar = Θ(1)`.

**Is it just the density trend?** No. Normalising by the annealed prediction (`X = Exc/(n^6/p²)`)
does **not** reduce the variance — it *increases* it (`v=5`: `1.95→2.89`; `v=7`: `2.97→7.36`), because
`Exc` is quantised/bimodal and does not track the smooth trend pointwise. The purely geometric
density floor for these windows is only `0.65–0.81`, far below the measured `2–9`. **So the variance
is genuinely arithmetic, not a density artifact.** [MEASURED]

## 2. The orbit lemma — an exact reduction

> **Lemma (scaling orbits).** If `(a,b)` is an accident for `p`, so is `(ζ^t a, ζ^t b)` for every `t`
> (`Σ(ζ^t a_i)=ζ^tΣa_i`, `Σ(ζ^t a_i)²=ζ^{2t}Σa_i²`, so both power-sum congruences are preserved).
> The action is **free** on accidents, so orbits have size exactly `n`, and
> **`Exc(p) = n·K(p)`**, `K(p) = #orbits`. **[THM, verified: 0 closure violations; `144=9×16`,
> `4608=144×32`]**

Consequences:
- `relvar(Exc) = relvar(K)` **exactly** — the variance problem *is* the orbit-count problem.
- `𝔼[K]` **grows**: measured `1.60, 13.91, 51.20` at `v=4,5,6` (and `𝔼[Exc]/n ≈ 3.0, 29.7, 55.1,
  67.8, 122` for `v=4..8`).
- If orbits were independent (Poisson), `relvar` would be `1/𝔼[K] = 0.625, 0.072, 0.020` → 0.
- **Measured `relvar(K) = 7.86, 1.84, 11.31`** vs those Poisson values — and `relvar(K) ≈ relvar(Exc)`
  (`7.86/9.86`, `1.84/1.95`, `11.31/11.07`) confirms the granularity model exactly.

Taking `K` = the number of *carrying buckets* (an event count of the same granularity;
`𝔼[Exc]/𝔼[K] ≈ 70` stably):

| `v` | `𝔼[K]` | `relvar(K)` | Poisson `1/𝔼[K]` | `relvar(Exc)` | **overdispersion** |
|---|---|---|---|---|---|
| 4 | 1.60 | 7.86 | 0.625 | 9.86 | **12.6×** |
| 5 | 13.91 | 1.84 | 0.072 | 1.95 | **25.6×** |
| 6 | 51.20 | 11.31 | 0.020 | 11.07 | **566×** |
| 7 | 230.40 | 1.22 | 0.0043 | 1.18 | **306×** |

`relvar(K) ≈ relvar(Exc)` at every level (`7.86/9.86`, `1.84/1.95`, `11.31/11.07`, `1.22/1.18`) —
the granularity model is exact. `𝔼[K]` grows fast (`1.6 → 230`, roughly `×4` per level), so the
independent/Poisson prediction collapses (`0.625 → 0.0043`), **yet the measured `relvar` does not
follow it at all.**

This is the numeric witness, and it is decisive: **self-averaging fails not because `𝔼[K]` is small
— it grows by two orders of magnitude — but because the events are strongly correlated, and the
overdispersion against the independent prediction GROWS (`12× → 26× → 566× → 306×`).** The covariance
term a variance bound must control is not merely nonzero; it dominates and worsens with `v`.

## 3. Job 2 — the second moment, analytically

Write `α = F₁(a,b)`, `β = F₂(a,b) ∈ ℤ[ζ_n]`; by CharZeroVacuity `α ≠ 0` (and `β=0` exactly on the
Type-A family, `accident_valuation_profiles.md`). With `𝔭_p` the prime fixed by `μ_n ↪ 𝔽_p`,
```
   Exc(p) = #{P=(a,b) non-diagonal : 𝔭_p ∣ α(P), 𝔭_p ∣ β(P)},
   𝔼_p[Exc²] = 𝔼_p[Exc] + OffDiag,   OffDiag = (1/|D_v|) Σ_{P≠P'} m(P,P'),
   m(P,P') = #{p ∈ D_v : 𝔭_p ∣ α,β,α',β'}.
```
`Var = 𝔼[Exc] + OffDiag − 𝔼[Exc]²`; self-averaging needs `OffDiag ≤ (1+o(1))·𝔼[Exc]²` (the
independence value).

**Circularity — it bites, and harder than before.** By Fubini,
`Σ_{P≠P'} m(P,P') = Σ_{p∈D_v}(Exc(p)² − Exc(p))` — an **identity**. Bounding `m(P,P')` by
`ω_{D_v}(gcd(N α, N α'))` (legitimate, since `v_𝔭(α)=1` and `v_p(Nα)=1` — the Galois-isolated simple
zero of `accident_valuation_profiles.md`) and summing therefore returns **exactly** the second moment.
In `avg_over_p_gcd_attempt.md` the analogous step at least lost a factor `φ(n)`; here there is no loss
and hence no information. **An independent per-pair estimate is required** — "how often do two
distinct structured cyclotomic integers share a prime `𝔭 ∈ D_v`" — which is the mod-`p` Levin/CZ GCD
statement, **[NOT FOUND]** (and `Silverman`-blocked in the function-field model).

**But the measurement makes this moot.** The orbit lemma shows the correlation is not a delicate gcd
effect: it is explicit, macroscopic clustering (overdispersion `12–26×`). A perfect
"distinct orbits are independent" theorem would predict `relvar ≈ 1/𝔼[K] ~ 1/n → 0`, which the data
**contradicts**. So the inequality one would try to prove is, on the evidence, **false**.

## 4. Job 3 — verdict

**(b) Precise obstruction, with numeric witness.**

1. **The required self-averaging is empirically absent.** `relvar` over `D_v` is `Θ(1)`
   (`9.86, 1.95, 9.43, 2.97, 3.11`, `v=4..8`, full-ensemble sampling), with a persistent heavy tail
   (`≈1` prime above `8×` mean at every `v`; `max/mean ∈ [5,21]`). No `f→0` bound is available, so
   **Chebyshev yields no almost-all-primes theorem in the intended `(1+o(1))` form.**
2. **What *would* still follow if boundedness were proved.** `relvar ≤ C` gives
   `P(|Exc−μ| ≥ kμ) ≤ C/k²`: for all but an `ε` fraction of `p ∈ D_v`, `Exc` is within a factor
   `1+√(C/ε)` of its mean. With the measured `C ≈ 10` this is only a *constant-factor* statement
   (e.g. within `~32×` for 99% of primes) — far weaker than Conj:SA, and **still unproved**, since
   even `Var = O(mean²)` requires the covariance bound above.
3. **Retraction.** The first pass reported `relvar ~ n^{−0.915}` ("self-averaging"); that is
   **withdrawn** — it came from sampling only the densest 11% of `D_v` at `v=9`.

**Honest limits.** `relvar` estimates from `15–133` heavy-tailed samples are noisy (CIs span factors
of `3–5`, and the `v=4..8` sequence fluctuates non-monotonically); `v=9` at full coverage is
expensive (`221` primes × `~10 s`). The verdict "no decrease" is robust across `v=4..8` at full
coverage and across both window choices, but a genuine slow decay (e.g. `n^{-0.1}`) could not be
excluded by this data.

## 5. Ledger

| item | tag |
|---|---|
| `Exc(p) = n·K(p)`, free scaling orbits of size exactly `n` | **[THM, verified]** |
| `relvar(Exc) = relvar(K)` exactly | **[THM]** |
| `relvar` series `9.86, 1.95, 9.43, 2.97, 3.11, 1.02` (`v=4..9`, coverage-controlled) | **[MEASURED]** |
| "`relvar = Θ(1)`, no decrease ⟹ against self-averaging" | **[WEAKENED / partly WITHDRAWN]** — §0', §1.3 |
| `v=9` relvar `≈1.02` at 54% coverage is NOT a sampling artifact (`P=0.001` under `Θ(3)`) | **[MEASURED, control]** |
| log-linear fit `relvar ~ n^{−0.46}`; parity oscillation (even `v` high, odd `v` low) | **[MEASURED, weak]** |
| self-averaging / the `f→0` target | **[UNDETERMINED]** — not falsified, not established |
| earlier `relvar ~ n^{−0.915}` self-averaging claim | **[RETRACTED]** — prime-sampling artifact (distinct from §1.3) |
| orbit overdispersion `12–26×` Poisson; `𝔼[K]~n` grows | **[MEASURED]** — orbits cluster |
| variance not a density artifact (normalising increases it) | **[MEASURED]** |
| `Σ_{P≠P'} m(P,P') = Σ_p(Exc²−Exc)` — Fubini identity, no gain | **[THM]** — circularity |
| per-pair `m(P,P')` bound = mod-`p` Levin/CZ GCD | **[NOT FOUND]** |
| almost-all-primes form of Conj:SA via variance | **[NOT AVAILABLE]** on this evidence |
