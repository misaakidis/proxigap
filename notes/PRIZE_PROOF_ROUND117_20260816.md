# THE PRIZE — ROUND 117: the first safety-side measurement — and it corrects yesterday's reading of the band
**2026-08-16.** READING_THE_BAND made a falsifiable claim: the multiplicative domain should admit
larger lists inside the band than a generic domain, because the attack ladder is the subgroup
lattice of `ℤ/n`. Measured exactly, **the claim is half right and half wrong, and the wrong half is
the interesting one: the rung that sets `δ*` is bought by the involution `v ↦ −v` alone.**

> **A. THE EXACT LIST SIZE, WITHOUT SEARCHING OVER WORDS.** For `𝒞 = RS[𝔽_p, ℒ, k]` and any `w`,
> `|Λ(w,δ)| = #{x ∈ w+𝒞 : wt(x) ≤ δn}`, so
>
> > **`max_w |Λ(w,δ)| = max_s #{x ∈ 𝔽_p^n : wt(x) ≤ T, syn(x) = s}`, `T = δn`,**
>
> with `syn(x) = (Σ_v x_v v^j)_{j=1..n−k}`. That is a finite exact maximum — computed here by a DP
> over coordinates with the syndrome held as an `(n−k)`-dimensional array and each symbol acting as
> a cyclic roll. **Sanity: it reproduces the MDS-forced values `C(n,n−k)` at `T = n−k` and
> `C(n,n−k+1)(p−1)+1` at `T = n−k+1` in all six cells**, which is domain-independent, as it must be.
>
> **B. AND AT SMALL `n` THE BAND CONTAINS NO RUNG AT ALL.** The top rung `δ = 1−ρ−2/n` lies inside
> `(1−√ρ, 1−ρ)` only when `n > 2/(√ρ−ρ)` — at `ρ=1/2` that is **`n > 9.66`**, and the second rung
> needs `n > 14.5`. At `n = 6, 8` the band is *empty of rungs*, which is why the direct list-size
> measurement showed `μ_n` merely tying the best random domain.
>
> **C. SO MEASURE THE RUNG ITSELF.** `M(ℒ,s) := max_λ #{S ⊆ ℒ : |S| = s, Σ_{v∈S}v = λ}`:
>
> | `n` | `s` | crystal `C(n/2,s/2)` | `C(n,s)/p` | **`μ_n`** | random `A ∪ (−A)` | generic `ℒ` |
> |---|---|---|---|---|---|---|
> | 16 | 8 | 70 | 0.1 | **70** | 70 (med), max 82 | **3–4** |
> | 24 | 12 | 924 | 13.5 | **1420** | 924–1076 (med 924) | 27–35 |
> | 32 | 16 | 12870 | 3007 | **17542** | 14362–18138 (med 15202) | 3184–3221 |
>
> **D. THE CONTROL — REMOVE THE INVOLUTION AND THE CRYSTAL VANISHES.** For `n` odd, `−1 ∉ μ_n`:
>
> | `n` | `−1 ∈ μ_n`? | crystal | `C(n,s)/p` | `μ_n` | generic `ℒ` |
> |---|---|---|---|---|---|
> | 15 | **no** | 0 | 0.15 | **6** | 3–3 |
> | **16** | yes | 70 | 0.31 | **70** | 3–4 |
> | 17 | **no** | 0 | 0.28 | **5** | 4–6 |
> | 18 | yes | 126 | 1.44 | **162** | 7–12 |
>
> > **At odd `n` the multiplicative domain is statistically indistinguishable from a generic one.**

---

## 1. The correction

> **READING_THE_BAND §2(iv) said: the ladder *is* the subgroup lattice, so prime-order domains
> would be far safer. That is wrong about the rung that matters.**
>
> **The top rung — the one that sets `δ* = 1−ρ−2/n` — is bought by the involution `v ↦ −v` alone.**
> Any negation-closed domain has the crystal `C(n/2,s/2)`; no domain without it does. The rest of
> the subgroup chain contributes `C(n/4,s/4) + C(n/8,s/8) + ⋯`, which at `n = 256` is
> `2^{60.62} + 2^{28.8} + ⋯` against `2^{124.15}` — **never binding**.

The corrected statement, which the measurement supports at every cell:

> **FRI needs a `2`-power evaluation domain; a multiplicative subgroup of even order contains `−1`
> automatically; and that single involution is what powers the band's top rung.** The subgroup
> *chain* only matters when `n` has odd divisors — visible at `n = 18` (`162` vs crystal `126`) and
> `n = 24` (`1420` vs `924`), invisible at `n = 16` and `n = 32`.

So the right slogan is not "the worst abelian group" but: **the worst thing about the domain is that
it has an involution, and FRI cannot avoid one.**

## 2. And `μ_n` is the *cleanest* negation-closed domain

At `n=16, s=8`, over 14 primes with 10 random negation-closed domains each:

| `p` | 2129 | 4561 | 7489 | 10321 | 13313 | 18401 | 25057 | 33857 |
|---|---|---|---|---|---|---|---|---|
| `μ_16` | **70** | **70** | **70** | **70** | **70** | **70** | **70** | **70** |
| random `A∪(−A)` max | 86 | 78 | 86 | 82 | 82 | 74 | 74 | 74 |

> **`μ_n` sits exactly at the crystal with zero accidental extras, in every row, while random
> negation-closed domains routinely exceed it.** Tally: `μ_n` above / equal to / below the symmetric
> median = **0 / 14 / 0**.

This is the coding-side shadow of R112 §D and R113 §4: *the ideal lattice is sparser in short
vectors than a random lattice of the same determinant*. The "extras" that a random negation-closed
domain has are exactly the ternary relations that `μ_n` measurably lacks.

## 3. What this says about the prize

Putting §1 and §2 together gives a single sentence for the band:

> **The prize's domain is simultaneously the source of the attack and the reason the attack falls
> short.** It has the involution, so the crystal `C(128,65) = 2^{124.15}` exists — that is the whole
> top rung. And it is a prime-ideal lattice, so it has essentially no accidental extras — which is
> why the crystal does not reach `2^{127}`. The `2.85`-bit deficit is the difference between what
> the involution gives for free and what the accidents would have to supply, and Open 111-A is
> exactly the statement that the accidents supply nothing.

Two consequences worth stating:

- **A design consequence.** A domain that is *not* closed under negation would collapse the top rung
  from `C(n/2,s/2) ≈ 2^{n/2}` to the background `C(n,s)/p`, i.e. from `2^{124}` to `2^{−3.4}` at the
  prize's parameters. FRI's algebraic requirement is what forbids this, not the coding theory.
- **A measurement consequence.** Any future test of the band must use `n ≥ 10` at `ρ=1/2`
  (`n > 2/(√ρ−ρ)`), and `n ≥ 16` to see two rungs. The `n ≤ 8` cells are structurally blind, in the
  same way R111 §5's Cauchy–Schwarz table (`0.145·n` bits of loss) made the `n=16` cells blind.

## 4. Fences

§A's identity is elementary (linearity of `𝒞`) and the DP is exact; the MDS check passes in all six
cells, but the syndrome space `p^{n−k}` limits the computation to `n ≤ 10` at these rates, so §A
carries no information about the band itself — that is §B's point, and §B is the reason the first
experiment was inconclusive rather than negative. §C and §D are exact maxima computed by DP over
`𝔽_p`, at `s = n/2` and the primes listed, with 5–10 random domains per cell — the random columns
are ranges over few draws and are not tail estimates. §D's odd-`n` rows use `s = 8` with `n` odd, so
`crystal = 0` is by definition rather than by measurement; what is measured is that `μ_n` lands in
the generic range. §2's tally is 14 primes at one `(n,s)`; the `p = 17` row (`n+1`, the degenerate
smallest prime) is excluded from the tally and both domains give `758` there. **§1 is a correction
to my own note of the previous round, not a new theorem; §3 is a reading. No bound on the prize is
proved, the safety side still has no theorem above `1−√ρ`, and the prize is not proved.**
