# (V) Step 2 run — the k=3 twist spectrum, and it passes on our domain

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
