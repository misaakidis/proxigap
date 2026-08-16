# THE PRIZE — ROUND 123: the resolution ladder executed, and R117's correction reconciled with the band reading
**2026-08-16.** With R122's working attack, the whole ladder can now be run. Every admissible
`(m,r)` at `n=16, k=8`, against a generic domain:

> | `m` | `s=n/m` | `r` | agreement | `δ` | regime | **C.7 predicts** | **`μ_16`** | **random** |
> |---|---|---|---|---|---|---|---|---|
> | 1 | 16 | 8 | 8 | 0.5000 | ≥ capacity | 70 | 12870 | 12870 |
> | **1** | 16 | **9** | 9 | **0.4375** | **BAND** | **35** | **35** | 5 / 1 |
> | 2 | 8 | 4 | 8 | 0.5000 | ≥ capacity | 6 | 12870 | 12870 |
> | **2** | 8 | **5** | 10 | **0.3750** | **BAND** | **3** | **3** | **0** |
> | 4 | 4 | 2 | 8 | 0.5000 | ≥ capacity | 2 | 12870 | 12870 |
> | 4 | 4 | 3 | 12 | 0.2500 | < Johnson | 1 | 1 | 0 |
>
> *(`p = 6529` and `12289`; the two primes agree except in the background column.)*
>
> **A. C.7's constant is hit exactly at every in-band rung** — `35 = C(7,4)` at `m=1`,
> `3 = C(3,2)` at `m=2`. Not "at least"; exactly.
>
> **B. At `m ≥ 2` the generic domain gives `0`** — not "small", zero. The fold `ψ(x)=x^m` must map
> `ℒ` **onto** a subgroup, which a random `n`-subset cannot do.
>
> **C. At capacity every domain gives `C(16,8) = 12870`** — the trivial regime, domain-independent,
> exactly as LANDING's arithmetic remark says.
>
> **D. `m = 4` lands below Johnson.** The ladder runs out at `n=16` precisely where R117 §B's
> condition says it must.

---

## 1. The reconciliation

R117 corrected READING_THE_BAND §2(iv) — "the ladder is the subgroup lattice, so prime-order domains
are far safer" — by showing the *top* rung is bought by the involution alone. This round shows both
claims are right, at different rungs:

| rung | what it needs | available to |
|---|---|---|
| `m = 1`, `q = 1` (antipodal at full resolution) | only `−1 ∈ ℒ` | **any negation-closed domain** (R117) |
| `m ≥ 2` (the fold) | `ψ(x)=x^m` maps `ℒ` onto a subgroup | **only a multiplicative subgroup** (measured: random gives `0`) |

> **The involution buys the top rung; multiplicativity buys every rung below it.** READING_THE_BAND
> was describing the deeper rungs, R117 the top one, and the ladder table above shows both in one
> picture.

**And the prize's binding rung is the top one.** R83's `d=2` crystal `C(128,65)` is exactly C.7's
even-`r` formula `C(s/2,r/2)` at `s = n = 256`, `r = 130`, `m = 1`. So at the prize:

> **the deployed domain's *multiplicativity* contributes nothing at the binding rung — only its
> *involution* does.** R83 measured the multiplicativity-only rungs at `C(64,33) = 2^{60.62}` and
> below, against the involution rung's `2^{124.15}`; this round shows why they are different in kind
> and not merely in size.

The actionable consequence, now verified at both rungs: a domain that is negation-closed but not
multiplicative has the **same** `δ*`; a domain that avoids negation-closure loses the top rung
entirely (`2^{124.15} → 2^{−3.4}`). FRI's 2-power requirement forces negation-closure, and that
single fact is the whole binding structure.

## 2. What is now a working model

Three rounds ago the attack was a citation. It is now:

- **explicit** — the word is `f(x) = Σ_{i≤q}(−1)^iλ_ix^{(r−i)m}`, and at `q=1` that is
  `x^{rm} − λ_1x^{(r−1)m}`;
- **verified** — C.7's constant reproduced exactly at both in-band rungs, at two primes;
- **separated** — generic domains give background at `m=1` and exactly zero at `m≥2`;
- **bounded above** — R122 §2 found no word beating crystal + background at the `m=1` rung.

So the ladder that R83/R94 used to derive `δ* ≤ 0.4921875` has a small-scale model in which every
step is checkable. **Any future claim about the ladder can now be tested before it is believed** —
which is what the last three rounds' errors (my `x^r` word, my `e_i = 0` pinning, R121's search)
would each have cost less if it had existed earlier.

## 3. Fences

The table is exact counts (`|Λ(f)|` computed by R121's tool, which enumerates all `C(16,8)` subsets
and is exact for a given word), not searches. `λ_1` is chosen as the most popular value of `e_1` over
`r`-subsets of `G`, which is the natural choice but not proved optimal — a different `λ_1` could give
more, so the `μ_16` column is a **lower** bound on what C.5 can achieve. The random-domain columns
are one draw each; at `m≥2` the value `0` is structural (there is no `ψ`) rather than statistical, so
one draw suffices there, but at `m=1` the `5 / 1` entries are single samples of a background whose
mean is `C(16,9)/p = 1.75 / 0.93`. §1's claim that the prize's binding rung is `m=1` rests on
identifying R83's `d=2` crystal with C.7's `s=n, m=1` case, which matches numerically
(`C(128,65)`) but which I have not traced through R83's derivation. §2's "no word beating
crystal + background" is R122's search result, not a theorem. **Everything here is at `n=16, k=8`;
R121 §C's max-to-mean table says the prize's regime is `2^{385}` away. No bound on the prize is
proved. The prize is not proved.**
