# Johnson on sub-domains: a second exponential improvement, and why it also dies at the hard end

*2026-07-21. Extends `injectivity_inequality.md`. Johnson does not apply on `μ_n` in the open
window — but it **does** apply on `k`-block sub-domains, where the effective gap is `k` times
larger. This gives a second unconditional inequality, better than the determinism bound when
`k ≥ 2`. Both improvements are exponential-to-exponential and **both vanish at the low-`γ` end**,
which is exactly what monotonicity predicts.*

---

## 1. The move

A union of `k` blocks is an evaluation set of size `N_k = k·d₀` carrying the *same* `w`
constraints, so its effective gap is

```
    γ_k  =  w / (k·d₀)      —   k times larger than the global γ = w/n .
```

Johnson applies for **every** rate iff `γ_k > max_ρ √ρ(1−√ρ) = 1/4`, i.e. `k < 4w/d₀`. Since
`d₀ ∈ (w, 2w]`, that gives `4w/d₀ ∈ [2,4)` — so `k_max ∈ {1,2,3}`.

> **[THM]** Fix `B−k` blocks arbitrarily; the remaining `k` must carry a determined combined
> syndrome, and their count is bounded by Johnson on the `k`-block sub-domain. Hence
> ```
>     Λ_max  ≤  2^{(B−k)·d₀} · poly(n) ,      k = k_max .
> ```

Johnson is a general code bound and needs no structure on the evaluation set, so it applies to a
union of blocks even though that is not a subgroup. **[VERIFIED applicable]**

## 2. `k_max` depends on the 2-adic position of `w` — the bound is not uniform

| `n` | `γ` | `w` | `d₀` | `B` | `k_max` | bound | determinism bound |
|---|---|---|---|---|---|---|---|
| `2^10` | 1/8 | 128 | 256 | 4 | **1** | `2^768` | `2^768` |
| `2^10` | 1/10 | 102 | 128 | 8 | **3** | `2^640` | `2^896` |
| `2^20` | 1/20 | 52 428 | 65 536 | 16 | **3** | `2^851968` | `2^983040` |

**When `w` is exactly a power of two, `d₀ = 2w`, `4w/d₀ = 2`, and `k_max = 1` — no gain at all.**
When `w` sits just below a power of two, `d₀ ≈ w` and `k_max = 3`. So this bound is sensitive to
the 2-adic position of `w`, which is an unpleasant dependence for a general theorem. Monotonicity
partially rescues it (prove at any `w₀`, get all `w ≥ w₀`, so one may *choose* a favourable `w₀`),
but the choice must lie in the window.

## 3. Why it dies at the hard end

The saving is `k·d₀ = 2kγn` bits out of `n`:

```
    γ = 1/8       →  saving ≈ 6n/8      —  real improvement (2^{0.25n} vs 2^{0.75n})
    γ = 1/log n   →  saving ≈ 6n/log n  —  vanishes; bound → 2^{n(1−6/log n)} ≈ trivial
```

**Both new inequalities — determinism and sub-domain Johnson — improve the exponent at the easy
end of the window and degrade to trivial at the low-`γ` end.** That is not a coincidence: by
monotonicity the low endpoint *is* the whole problem, and any bound whose strength scales with `γ`
must vanish there.

> **The pattern across both:** the fifth source (determinism) and the recycled first source
> (interpolation, applied on sub-domains) each buy `Θ(γn)` bits. The residue needs
> `Θ(n) − O(log n)`. Buying bits proportional to `γ` cannot close a gap that is proportional
> to `1`.

## 4. What this says about where a proof must come from

A bound that closes (R★) must save `n − O(log n)` bits at `γ ≍ 1/log n`. Both mechanisms found so
far save `Θ(γn) = Θ(n/log n)` — off by a factor `log n` in the *exponent*. So:

> **Any successful inequality must be `γ`-independent in its leading behaviour**, or must
> exploit the constraint structure globally rather than block-locally. Every block-local argument
> (determinism, sub-domain Johnson, the seed formula's stratum bounds) buys a saving proportional
> to the block size `d₀ = 2γn`, and block size is exactly what vanishes at the hard end.

That is a sharper constraint on the target than "find a fifth source", and it is the most useful
output of this line: **block-local reasoning is structurally incapable of reaching the low-`γ`
endpoint**, no matter which source of inequality it draws on.

## 5. Net

- **[THM]** `Λ_max ≤ 2^{(B−k)d₀}·poly(n)` with `k = k_max ∈ {1,2,3}`, unconditional, in the open
  window. Second inequality of the campaign, and the first to reuse Johnson non-trivially.
- **Caveat:** `k_max` depends on the 2-adic position of `w`; equals `1` (no gain) when `w` is an
  exact power of two.
- **[DERIV]** Both new inequalities save `Θ(γn)` bits and therefore vanish at `γ ≍ 1/log n`.
- **Structural consequence:** block-local arguments cannot reach the hard endpoint. A proof needs a
  globally-acting mechanism.
