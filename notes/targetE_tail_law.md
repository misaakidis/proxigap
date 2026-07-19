# The tail law: two components, and the null model's failure locates the second

*2026-07-19. `experiments/targetE_tail_law.py`. Follows
`targetE_spikes_are_a_tail.md`, which established that the spikes are a
distributional tail and that no structural property of the spike primes explains
them.*

**Result: a derived null model, its measured failure, and the failure's shape
identifies a second component that the null omits. The excess is a sum of a
birthday term and an algebraic term with completely different `p`-dependence.**

---

## 1. The null model, derived

The two conditions are equivariant under `(A,B) ↦ (λA, λB)`: `Σλa = λΣa` and
`Σ(λa)² = λ²Σa²`, so an entire rotation orbit succeeds or fails together. **The
orbit, not the tuple, is the independent trial.** With `~s^6` tuples in orbits of
size `s` and weight 36, each succeeding with probability `~1/p²`:

> `X(p) := #orbits ~ Poisson(λ_p)`, `λ_p = s^5/(36p²)`, and `excess = 36s·X`.

This is derived from the symmetry, not fitted, and is sharply falsifiable.

## 2. It fails — but *how* it fails is the information

`p ∈ [0.5s², 24s²]`:

| | `s = 32` (165 primes) | `s = 64` (285 primes) |
|---|---|---|
| `ΣX / Σλ` (mean calibration) | 1.64 | **3.50** |
| Fano `Var/Mean` | 2.41 | **10.11** |
| **`χ²/n`** (vs pointwise `λ_p`) | **2.0** | **183.4** |
| `P(X=0)` observed vs Poisson | 0.93 vs 0.94 | 0.87 vs 0.91 |

Two things stand out:

- **`P(X=0)` matches well** — the null gets the *number of primes carrying any
  collision* roughly right.
- **`χ²/n` is enormous** — but that is driven by the *sizes*, not the counts.

### The cluster sizes are concentrated at 2, and 2 is explained

Distribution of `X | X > 0`:

    s=32:  {1:1, 2:9, 4:2}                      mean 2.25, max 4
    s=64:  {1:2, 2:19, 4:4, 5:4, 6:3, 7:3, 8:1, 15:1, 32:1}   mean 4.47, max 32

**The mode is 2, and it is not a mystery**: `(A,B)` and `(B,A)` are distinct
ordered orbits, so one *unordered* collision contributes exactly 2. **The typical
bad prime carries exactly one collision** — precisely what the null predicts.
The overdispersion lives entirely in the tail (`X = 15, 32`).

## 3. Where the null really breaks: the `p`-dependence

Splitting the window into bands (`s = 64`):

| band `p/s²` | 0.5–1 | 1–2 | 2–4 | 4–8 | 8–16 | 16–24 |
|---|---|---|---|---|---|---|
| observed `X` | 26 | 55 | 20 | 22 | 25 | 22 |
| null `Σλ` | 22.96 | 14.38 | 7.00 | 2.52 | 1.39 | **0.39** |
| **ratio** | 1.13 | 3.82 | 2.86 | 8.72 | 17.95 | **56.43** |
| # primes with `X>0` | 5 | 11 | 6 | 6 | 7 | 3 |

> **Observed `X` per band is roughly FLAT in `p` (26, 55, 20, 22, 25, 22), while
> the null decays like `1/p²` (23 → 0.39).** The number of bad primes per band is
> also flat (5, 11, 6, 6, 7, 3).

That is not a mis-calibrated Poisson. **It is a second component with a different
law.**

## 4. The two-component law

    excess(p,s) = 36s · [ X_birthday(p) + X_algebraic(p) ]

**Birthday component.** `X_birthday ~ Poisson(s^5/(36p²))`. Genuine accidental
collisions. Dominant for `p ≲ few·s²`; the `s=32` band ratios (0.61, 1.96 near
`p ≈ s²`) show the null is roughly right there.

**Algebraic component.** For each orbit that is *not* a solution over `ℂ`, the
pair `(x,y) = (Σa−Σb, Σa²−Σb²)` is a nonzero element of `ℤ[ζ_s]²`, and the orbit
collides mod `p` iff `𝔭 ⊇ (x,y)`. Each orbit is therefore bad at a **fixed finite
set of primes** — the prime divisors of that ideal's norm — **scattered across all
scales**. Summed over the `≈ s^5/36` orbits, this yields a count that is
**flat per dyadic band** rather than decaying, exactly as observed.

This is the same mechanism `route1_character_attack.md` §2 used to prove
`R_3(𝔽_p) = R_3(ℂ)` for all but finitely many `p` at fixed `s` — **here it is
being seen quantitatively**: "finitely many" is a large, scattered set whose
density per dyadic band is roughly constant.

It also explains the `s=32` vs `s=64` contrast: at `s=32` the observed count dies
out beyond `8s²` (bands 8–16 and 16–24 are empty), at `s=64` it persists to
`24s²`. Fewer orbits ⟹ fewer near-relations ⟹ fewer scattered bad primes.

## 5. What this says about Target E

At the prize point `p ≈ s²` the birthday term has `λ ≈ s/36`, which is **large**,
so it concentrates: relative fluctuation `1/√λ ≈ 6/√s → 0`. It contributes

    36s · Θ(s/36) = Θ(s²)   with concentration.

The algebraic term contributes the heavy tail. **So Target E now reduces to a
sharp and well-posed question:**

> **Target E′.** Bound the number of orbits `(A,B)` in `μ_s³ × μ_s³` for which a
> given prime `p ≈ s²` divides the norm of the ideal
> `(Σa−Σb, Σa²−Σb²) ⊆ ℤ[ζ_s]`.

That is a statement about divisors of norms of cyclotomic integers — a question
with a literature, and *not* a question about which primes are "special". It is
strictly better posed than "bound `J_3(μ_s)`", and unlike route C it is not
circular.

## 6. Honest scope

- **The two-component law is [MEASURED], the mechanism [PROPOSED].** The flat
  band profile and the finitely-many-bad-primes theorem fit together, but I have
  not derived the flat-per-dyadic-band density; that requires an equidistribution
  statement for prime divisors of the relevant norms.
- **Two values of `s`** (32, 64), one window shape. The `s=32` bands run out of
  signal, so the flat profile rests mainly on `s=64`.
- The null model in §1 **is** derived and its failure is unambiguous
  (`χ²/n = 183`), so §3's conclusion — that a second component exists — is solid
  independently of §4's proposed mechanism.
- §5's `Θ(s²)` for the birthday term assumes the Poisson model in the regime
  where it calibrates (band ratio ≈ 1 at `p ≈ s²`), which the `s=32` data
  supports and `s=64` supports less well (1.13 at 0.5–1, 3.82 at 1–2). **Not a
  proof that the max is `Θ(s²)`.**
- **Target E remains `[OPEN]`.** This note does not close it; it replaces a
  question about "bad primes" with a question about norm divisibility.
