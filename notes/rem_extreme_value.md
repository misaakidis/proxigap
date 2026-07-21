# The fibre landscape is short-range correlated, but the max lives at `z=0`: extreme-value machinery is applicable and the truncated second moment is NOT circular — yet neither closes the gap

*2026-07-21. Test of the extreme-value / truncated-second-moment route to `Λ_max = poly(n)`.
Script: `experiments/rem_correlation.py`. All fibre tables are EXACT (integer DP, validated
cell-by-cell against brute-force enumeration); nothing below is sampled or estimated unless
labelled so. `w = 2` throughout. §§1–6: `n ∈ {16, 32}`, `p ∈ {17, 97, 193}` (15 cases).
§§7–9 (Jobs A, B, added 2026-07-21): `n ∈ {16, 32, 64}`, `p ∈ {17, 97, 193, 257, 449, 577}`,
`m ∈ {4, 8, 12, 16}` (44 cases).*

---

## 0. Verdict

- **JOB 1 — the landscape is case (a): short-range / essentially independent.** For generic `δ`
  (both coordinates differing) the normalised correlation `C(δ)` has rms `1e-3 … 1e-2`, i.e. at or
  *below* the `1/√(p^w)` sampling floor. There is **no `−log|δ|` decay** (fitted correlation of
  `C(δ,0)` against `−log δ` is `+0.01 … +0.23`, not `≈ +1`; at `p=17` the function is literally
  *constant* in `δ₁`). **Extreme-value machinery is applicable to the generic landscape.**

- **But two exact algebraic correlations survive, both on measure-zero sets.**
  1. **`μ_n`-scaling: `G(c·e₁, c²·e₂) = G(e₁, e₂)` exactly for all `c ∈ μ_n`** (verified for every
     case). So `C = 1` at additive distance `O(p)` on `μ_n`-orbits. The effective number of
     independent cells is `p^w/n`, not `p^w`.
  2. On the line `e₁ = 0` the correlation is `O(0.1–0.4)`, constant on the `n/2` square-classes,
     summing to `≈ −1` (a row-sum constraint).
  Neither is a genuine long-range *field* correlation; both are rigid finite-group facts.

- **The generic maximum sits at `3.0 – 4.4 σ` in all 15 cases of §§1–6** — the independent-EV band
  for `p^w/n ≈ 300–1200` effective cells (`√(2 ln 294) = 3.37`, `√(2 ln 1164) = 3.76`).
  **⚠ Superseded by §8.2:** over the wider 44-case sweep the range widens to `1.47 – 11.90 σ` and
  `σ_gen/√(2 ln N_orb)` runs `0.62 – 2.92`. The independent-EV picture is a good *description* here
  but **is not uniform**, and the stronger reading of this bullet does not survive.

- **JOB 2 — truncation is NOT circular, but it does not help.** The tail carries only
  `10⁻⁵ … 10⁻³` of the full second moment `Σ_z G(z)²`, so the truncated object is genuinely
  new and vastly smaller. The price is exactly that: `Σ_z G²` therefore places **essentially no
  constraint on the tail**, and to reach the true max the moment ladder needs order
  `k* = 6 … 22` when `A ≫ 1` and **never converges (`k* > 128`) when `A ≲ 1`** — which is the
  deep-constant-gap regime the challenge actually lives in. The `k`-th moment *is* the degree-`k`
  Vinogradov count, so the method's cost is "control all Vinogradov counts up to `k*`", with
  `k* → ∞` exactly where it matters.

- **The real obstruction is not correlation at all — it is the fixed point `z = 0`.** In 7 of 15
  cases the maximum is attained *exactly* at `z = (0,0)`, at `4.9 – 10.9 σ`, while the generic
  landscape never exceeds `4.4 σ`. The independent model misses this by up to **4.5 orders of
  magnitude** (`n=32, p=97, m=10`: model `E[N_L] = 2.8e−5` at `L = Λ_max`, truth `N_L = 1`).
  **A union bound over cells cannot see `z=0`; any EV proof must treat it as a separate algebraic term.**

- **Good news, and the recommended route:** wherever `z=0` *is* the argmax (all of which have
  `A ≫ 1`), its enhancement is only a **bounded multiplicative factor**, `G(0,0)/A ≤ 1.22`, and
  *decreasing* in `A`. (For `A ≲ 1` the ratio is erratic — `0.00` to `4.39` — but `z=0` is not the
  argmax there and all values are `O(1)`.) So the split
  `Λ_max ≤ max( G(0), generic-EV )` has both terms controlled: the first by a bounded factor times
  `A`, the second by the (now measured) independent-EV law. **This is the shape a proof should take.**
  It also *corrects* `gas_large_s.md`: the Poisson-EV *level* is right to ~10 %, but the Poisson tail
  *probability* at that level is wrong by `10⁴`, so the heuristic cannot be converted to a union bound
  as it stands.

### Added 2026-07-21 — Jobs A and B

> **⚠ The numeric constants in this block were measured before the crossover was properly sampled and
> are SUPERSEDED by §§10–12.** Corrected values: `max C = 5.951` (not `2.990`),
> `max C_gen = 2.786` (not `1.876`). The *structural* claims below all stand.

- **JOB A — the fixed point is SOLVED algebraically.** `G(0,0)` equals the char-0 count
  `C(n/4, m/4)` **exactly** whenever that term dominates (**17 of 17 such cases**), and
  `G(0)/max(A, C(n/4,m/4)) ∈ [0.635, 2.990]` over **44 exact cases** to `n = 64` *(→ `5.951` once the
  crossover is sampled, §10.1)*. The term is
  `C(n/d₀, m/d₀)` with `d₀ = 4` = least power of 2 exceeding `w = 2` — **the same binomial as `Λ₀`**
  in `lambda0_growth.md`. So the fixed point obeys the corpus's own `max(A, Λ₀)` law and is *not* a
  separate threat. The raw ratio `G(0)/A` is **not** bounded (it reaches `145`), but only because
  `A → 0` there; `max(A, Λ₀)` is the correct denominator.
- **`z=(0,0)` is the UNIQUE anomalous fibre** ⚠ *(true only at `w=2`; refuted for `w≥3` in §18.2)*. A stabiliser computation classifies the short orbits
  completely: only `{(0,0)}` and the punctured line `e₁=0` (orbits of size `n/2`). The line's max is
  *below* the generic max in **42 of 44** cases; the 2 exceptions are `3` vs `2` at `A = 0.19`
  (integer granularity). **The proof shape closes on the generic part alone.**
- **JOB B — the two-part bound holds numerically; no *tail form* fits.** The per-orbit tail the union
  bound needs is **not Poisson** (fails by up to `1.7e19` at the top) and **not Gaussian with the true
  variance** (`σ_gen/√(2 ln N_orb)` ranges `0.62 – 2.92` — no uniform constant).
  **Resolved in §11:** no tail *form* is needed — the generic tail above `3·max(A,Λ₀)` is
  **empirically EMPTY** (18/18 cases), so the union-bound constraint is inactive by a wide margin.
  The residue moved from a tail estimate to the sporadic-orbit count `N_sp` (§10.2, §12).

---

## 1. Method — exact fibre tables with no subset enumeration

Three previous attempts died enumerating subsets. That is unnecessary. Adjoining an element `x`
updates the elementary symmetric functions by
```
    e₁(S ∪ {x}) = e₁(S) + x ,      e₂(S ∪ {x}) = e₂(S) + x·e₁(S)
```
so `dp[k][a][b] = #{k-subsets of μ_n : e₁ = a, e₂ = b}` obeys an **exact DP** over the `n` elements
with state space `(m+1) × p × p`, cost `O(n·m·p²)` integer ops. This reaches `n=32, p=193`
(`C(32,16) = 601 080 390` subsets) in seconds in ~10 MB. Counts fit in `int64`; second moments are
taken in Python `object` (exact big-int) arithmetic.

**Validation** (`rem_correlation.py validate`): the DP table agrees **cell-by-cell** with explicit
`itertools.combinations` enumeration for `(n,p,m) = (16,17,4), (16,17,5), (16,97,4), (8,17,3),
(16,97,5)`.
**External validation**: `n=32, p=97, m=10, w=2` gives `Λ_max = 7344`, `A = 6856.44` — reproducing
the independently-obtained entry in `gas_large_s.md` exactly.

---

## 2. Master table (all exact)

`σ(0)` and `σ(gen)` are the standardised heights `(G − A)/√Var` of the fixed point `z=0` and of the
best *generic* (`z ≠ 0`) fibre. `k*(1%)` = least even `k ≤ 128` with `B_k/Λ_max ≤ 1.01`, where
`B_k = A + (p^w·μ_k)^{1/k}` is the `k`-th-moment bound on the max. `D = Var/A` is the index of
dispersion (`D = 1` is Poisson).

|  n |   p |  m | C(n,m) | cells | A | `Λ_max` | `G(0,0)` | max `z≠0` | `D` | `k*` | `B₂/Λ_max` | `E[N_L]` model | `N_L` | `σ(0)` | `σ(gen)` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 |  17 |  8 |     12 870 |   289 |    44.53 |    54 |    54 |    49 | 0.069 |    6 | 1.375 | 2.67e+01 |  1 |  5.42 | 2.56 |
| 16 |  17 | 10 |      8 008 |   289 |    27.71 |    32 |    32 |    31 | 0.102 |   14 | 1.758 | 6.68e+01 |  1 |  2.55 | 1.96 |
| 16 |  17 |  6 |      8 008 |   289 |    27.71 |    32 |    32 |    31 | 0.102 |   14 | 1.758 | 6.68e+01 |  1 |  2.55 | 1.96 |
| 16 |  17 | 11 |      4 368 |   289 |    15.11 |    17 |    16 |    17 | 0.150 | none | 2.393 | 1.00e+02 | 80 |  0.59 | 1.25 |
| 16 |  17 | 12 |      1 820 |   289 |     6.30 |     8 |     4 |     8 | 0.212 | none | 3.244 | 8.61e+01 | 48 | −1.99 | 1.47 |
| 16 |  97 |  8 |     12 870 | 9 409 |     1.37 |     8 |     6 |     8 | 1.486 | none | 17.46 | 8.56e−01 | 16 |  3.25 | 4.65 |
| 16 |  97 | 10 |      8 008 | 9 409 |     0.85 |     5 |     0 |     5 | 1.320 | none | 20.73 | 1.74e+01 | 48 | −0.80 | 3.91 |
| 16 |  97 |  6 |      8 008 | 9 409 |     0.85 |     5 |     0 |     5 | 1.320 | none | 20.73 | 1.74e+01 | 48 | −0.80 | 3.91 |
| 32 |  97 | 10 | 64 512 240 | 9 409 |  6 856.44 | **7 344** | **7 344** | 7 190 | 0.961 |   10 | 2.006 | **2.83e−05** |  1 |  **6.01** | 4.11 |
| 32 |  97 | 12 | 225 792 840 | 9 409 | 23 997.54 | **24 808** | **24 808** | 24 682 | 1.153 |   12 | 1.618 | 9.34e−04 |  1 |  4.87 | 4.12 |
| 32 |  97 | 16 | 601 080 390 | 9 409 | 63 883.56 | 65 089 | 64 486 | 65 089 | 1.333 |   12 | 1.416 | 9.43e−03 | 32 |  2.06 | 4.13 |
| 32 |  97 |  8 | 10 518 300 | 9 409 |  1 117.90 | **1 260** | **1 260** | 1 246 | 0.760 |   20 | 3.131 | 1.53e−01 |  1 |  4.88 | 4.40 |
| 32 | 193 | 16 | 601 080 390 | 37 249 | 16 136.82 | 16 364 | 15 942 | 16 364 | 0.261 |   10 | 1.752 | 1.39e+03 | 32 | −3.00 | 3.50 |
| 32 | 193 | 10 | 64 512 240 | 37 249 |  1 731.92 |  1 817 |  1 776 |  1 817 | 0.387 |   22 | 3.703 | 8.08e+02 | 16 |  1.70 | 3.29 |
| 32 | 193 | 12 | 225 792 840 | 37 249 |  6 061.72 | **6 536** | **6 536** | 6 192 | 0.312 |    6 | 2.211 | **3.44e−05** |  1 | **10.91** | 3.00 |

Bold = maximum attained at the symmetry fixed point `z = 0`.

**Exact `m ↔ n−m` duality.** The `m=6` and `m=10` rows at `n=16` are identical in every one-point
statistic. Verified directly: the two fibre tables are *not* equal but their **fibre-size multisets
are equal** (complementation `M ↦ μ_n \ M` is a bijection of fibres, since `e₁(μ_n) = 0`). So `Λ_max`,
`Var`, `D` and every moment are `m ↔ n−m` symmetric; only the two-point geometry differs.

---

## 3. JOB 1 — two-point correlation

`C(δ) = Cov(G(z), G(z+δ)) / Var(G)`, averaged over `z ∈ F_p²`, computed exactly (Wiener–Khinchin;
the underlying `Σ_z G(z)G(z+δ)` is an integer and integrality is checked, max error `5e−2` on
values of order `1e13`).

### 3.1 Generic `δ`: essentially zero

| n | p | m | rms `C` (both coords differ) | `\|C\|` max | `1/√cells` |
|---|---|---|---|---|---|
| 32 |  97 | 10 | 2.68e−03 | 6.38e−03 | 1.03e−02 |
| 32 |  97 | 12 | 8.97e−04 | 2.55e−03 | 1.03e−02 |
| 32 |  97 | 16 | — (mean −1.0e−05) | 1.92e−03 | 1.03e−02 |
| 32 | 193 | 12 | 8.26e−03 | 2.45e−02 | 5.18e−03 |
| 32 | 193 | 10 | 6.59e−03 | 2.09e−02 | 5.18e−03 |
| 16 |  97 |  8 | 1.21e−02 | 3.46e−02 | 1.03e−02 |
| 16 |  17 |  8 | 1.81e−02 | 2.50e−02 | 5.88e−02 |

The correlation at generic `δ` is at or below the `1/√cells` floor. **This is case (a): short-range /
independent.** It is *not* case (b): the correlation between `C(δ₁,0)` and `−log δ₁` is
`+0.01, +0.04, +0.09, +0.11, +0.14, +0.17, +0.23` across cases — no log-correlated structure, and at
`p = 17` (where `μ_16 = F_17^*` acts transitively on nonzero `δ₁`) `C(δ₁,0)` is *exactly constant*.

### 3.2 The two exact structured pieces

**(i) `μ_n`-scaling.** `M ↦ cM` permutes the `m`-subsets of `μ_n`, so
`G(c e₁, c² e₂) = G(e₁, e₂)` **exactly**, for every `c ∈ μ_n`. Verified for all 15 cases. Orbit
histograms on `F_p²`: `p=17,n=16`: `{1:1, 8:2, 16:17}`; `p=97,n=32`: `{1:1, 16:6, 32:291}`;
`p=193,n=32`: `{1:1, 16:12, 32:1158}`. Consequences:
- `C = 1` at additive distance up to `O(p)` — formally long-range, but a rigid finite orbit.
- **`N_L` is always a sum of orbit sizes**, confirmed throughout: observed `N_L ∈ {1, 16, 32, 48, 97}`,
  where `97 = 1 + 3·32` and `48 = 16·3`, never an arbitrary integer.
- The correct EV cell count is `p^w/n`, giving `√(2 ln(p^w/n)) = 3.37` (`p=97`) and `3.76` (`p=193`),
  matching the observed `σ(gen) = 3.0 … 4.4`.

**(ii) The `e₁ = 0` line.** `C(0, δ₂)` is `O(0.1–0.4)` and takes exactly `n/2` distinct values
(constant on cosets of the squares in `μ_n`), e.g. `n=32, p=97, m=10`:
`−0.109, +0.195, −0.398, +0.148, +0.165, −0.065`. These sum to `≈ −1`, i.e. this is the trivial
"row sum is fixed" constraint redistributed over the `n/2` symmetry classes, confined to `p` of the
`p²` cells. Not a field correlation.

**Verdict on Job 1: favourable.** The generic landscape is short-range correlated and its maximum
obeys the independent-extreme-value law over `p^w/n` effective cells. The exceptions are two explicit
finite-group facts, not a log-correlated or long-range field.

---

## 4. JOB 2 — does truncation escape circularity?

### 4.1 The tail carries a negligible fraction of the second moment

`S_trunc(L) = Σ_{z: G(z)≥L} G(z)²` against `S_full = Σ_z G(z)²` (both exact big-integers):

| n | p | m | `S_full` | `L` | `N_L` | orbits | `S_trunc/S_full` |
|---|---|---|---|---|---|---|---|
| 32 |  97 | 10 | 442 386 251 616 | `A`=6857 | 5 169 | 164 | 5.59e−01 |
| | | | | 7 023 | 97 | 4 | 1.13e−02 |
| | | | | **7 344 = Λ_max** | 1 | 1 | **1.22e−04** |
| 32 |  97 | 16 | 38 399 954 847 396 | 63 884 | 4 753 | 151 | 5.09e−01 |
| | | | | **65 089 = Λ_max** | 32 | 1 | **3.53e−03** |
| 32 | 193 | 12 | 1 368 762 361 600 | 6 062 | 18 129 | 571 | 4.92e−01 |
| | | | | **6 536 = Λ_max** | 1 | 1 | **3.12e−05** |
| 16 |  17 |  8 | 574 020 | 45 | 185 | 13 | 6.70e−01 |
| | | | | **54 = Λ_max** | 1 | 1 | **5.08e−03** |

**The truncated object is genuinely new and genuinely smaller** — by `2 – 4.5` orders of magnitude at
the observed max. It is **not** dominated by the same terms as the full sum: the full second moment
is a bulk quantity (half of it sits at `G ≈ A`), the tail is a thin sliver. *So the method is not
circular in the naive sense.*

### 4.2 …but that is exactly why it does not help

The flip side of `S_trunc/S_full ≈ 10⁻⁴` is that **`Σ_z G²` tells you almost nothing about the tail**.
Quantitatively, the second moment alone gives `Λ_max ≤ B₂ = A + √(p^w · D · A)`:

- `A ≫ p^w` (large-`A` regime): `B₂/Λ_max = 1.42 – 3.70`. Usable — and note this bound is
  **poly in the inputs given only the degree-2 Vinogradov count**, which is known. This is a real,
  if modest, positive.
- `A ≲ 1` (the deep-constant-gap regime that matters): `B₂/Λ_max = 17.5 – 20.7`. **Useless.**

Climbing the moment ladder `B_k = A + (p^w μ_k)^{1/k}` (`μ_k` = exact `k`-th central moment):

| n | p | m | A | `B₂/Λ` | `B₄/Λ` | `B₈/Λ` | `B₁₆/Λ` | `B₆₄/Λ` | `k*(1%)` |
|---|---|---|---|---|---|---|---|---|---|
| 32 |  97 | 10 | 6 856 | 2.006 | 1.091 | 1.014 | 1.0005 | 1.0000 | 10 |
| 32 | 193 | 12 | 6 062 | 2.211 | 1.051 | 1.0001 | 1.0000 | 1.0000 | 6 |
| 32 |  97 |  8 | 1 118 | 3.131 | 1.213 | 1.053 | 1.016 | 1.0001 | 20 |
| 16 |  17 |  8 | 44.5 | 1.375 | 1.034 | 1.001 | 1.0000 | 1.0000 | 6 |
| 16 |  17 | 12 | 6.30 | 3.244 | 1.661 | 1.372 | 1.277 | **1.218** | **none** |
| 16 |  97 |  8 | 1.37 | 17.46 | 2.660 | 1.402 | 1.158 | **1.037** | **none** |
| 16 |  97 | 10 | 0.85 | 20.73 | 3.165 | 1.590 | 1.231 | **1.052** | **none** |

`μ_k` is, term by term, the degree-`k` Vinogradov count (`# k`-tuples of `m`-subsets sharing
`(e₁,e₂)`, minus lower terms). So the moment/truncation route costs exactly "control the Vinogradov
system up to degree `k*`", and:
- when `A ≫ 1`, `k* = 6 – 22` — moderate, but this is the regime where the answer `Λ_max ≈ A` is
  already known and uninteresting;
- when `A ≲ 1` — **the regime of the challenge** — `k*` exceeds 128 and the ladder is still `3.7 %`
  away at `k = 64`. The required degree is the EV degree `≈ log(p^w)/log(Λ_max/A)`, which grows.

**Verdict on Job 2: not circular, but not a route.** Truncation does produce a strictly smaller
object; it just replaces one uncontrolled quantity (a high-degree Vinogradov count) with another
(the tail pair-correlation) for which we have no independent handle, and it degrades precisely in the
small-`A` regime that matters.

### 4.3 The decisive negative is elsewhere: `z = 0` breaks the union bound

The first moment `E[N_L]` — the only ingredient a union-bound proof actually needs — is
**quantitatively wrong at the top, in both directions**:

| n | p | m | `L = Λ_max` | `E[N_L]` (Poisson model) | `N_L` (exact) | error |
|---|---|---|---|---|---|---|
| 32 |  97 | 10 | 7 344 | 2.83e−05 |  1 | **under by 3.5e+04** |
| 32 | 193 | 12 | 6 536 | 3.44e−05 |  1 | **under by 2.9e+04** |
| 32 |  97 | 12 | 24 808 | 9.34e−04 |  1 | under by 1.1e+03 |
| 32 | 193 | 16 | 16 364 | 1.39e+03 | 32 | **over by 44** |
| 32 | 193 | 10 |  1 817 | 8.08e+02 | 16 | **over by 50** |

Two distinct failure modes, both real:
- **Under-prediction** happens exactly when `Λ_max` is attained at `z = (0,0)`. There the fibre sits at
  `σ(0) = 4.87, 4.88, 5.42, 6.01, 10.91` — while **no generic fibre in any case exceeds `4.65 σ`**.
  `z = 0` is a *deterministic algebraic value*, not a random draw; it can also be a low outlier
  (`σ(0) = −3.00` at `n=32,p=193,m=16`; `−1.99` at `n=16,p=17,m=12`).
- **Over-prediction** comes from **under-dispersion**: `D = Var/A` ranges `0.069 … 1.49` and is
  well below 1 for `p = 193` (`0.26 – 0.39`) and for `p = 17` (`0.069 – 0.21`). The landscape is
  frequently *more* equidistributed than random, so Poisson tails are too fat. Exactly,
  `D = 1 + (P_off − P_ann)/C(n,m)` where `P_off` is the off-diagonal coincident-pair count — i.e.
  `D − 1` is the normalised degree-2 Vinogradov excess. Measured `P_off/P_ann`: `0.875 … 1.376`.

---

## 5. What this means for the programme

1. **Job 1 is a green light, with a caveat.** The generic landscape is short-range correlated
   (not log-correlated, not long-range), and its max obeys independent-EV over `p^w/n` effective
   cells — measured `3.0 – 4.4 σ` against a predicted `3.37 – 3.76 σ`. EV machinery *is* applicable
   there.
2. **The obstruction is a single explicit fibre.** `z = 0` is the `μ_n`-fixed point and is an outlier
   of up to `10.9 σ`. It must be handled algebraically, not probabilistically. **Good news:** in
   every case where `z=0` is the argmax its enhancement is a *bounded multiplicative factor*, and
   *decreasing* in `A`:

   | A | 6.30 | 15.11 | 27.71 | 44.53 | 1 118 | 6 062 | 6 856 | 23 998 | 63 884 |
   |---|---|---|---|---|---|---|---|---|---|
   | `G(0,0)/A` | 0.635 | 1.059 | 1.155 | **1.213** | 1.127 | 1.078 | 1.071 | 1.034 | 1.009 |

   so `z=0` is not by itself a poly(n) threat. The exception is `A ≲ 1` (`n=16, p=97`), where the
   ratio is erratic (`0.000`, `4.39`) because `A` is a sub-unit denominator — but there `z=0` is not
   the argmax and `G(0,0) ∈ {0, 6}` is `O(1)` outright.
3. **Recommended shape of a proof:**
   `Λ_max ≤ max( G(0), Λ_max^gen )`, with `G(0) ≤ (1+o(1))·A` treated by the `e=0` sector
   algebraically, and `Λ_max^gen` by the union bound over the `p^w/n` orbit representatives, which
   the short-range measurement licenses.
4. **Do not pursue the truncated second moment as such.** It is not circular, but it is not a route
   either (§4.2).
5. **Correction to `gas_large_s.md`.** "`Λ_max` matches the independent-Poisson maximum to within
   ~10 %" is right about the *level* and is confirmed here, but the Poisson *tail probability* at
   that level is wrong by `10³–10⁴`. The heuristic therefore cannot be promoted to a union bound
   without the `z=0` split above. `gas_large_s.md`'s "mild ~2–5 % `z=0` enhancement" is measured here
   at `1.07 – 1.21×` on `A` and, more importantly, at `+1.9 σ` *above the generic maximum* — small
   multiplicatively, decisive for the argmax.

## 6. Coverage and caveats — stated plainly

- `w = 2` only. Nothing here is tested at `w ≥ 3`, where the `d₀`-coset structure of `Λ₀` differs.
- `n ∈ {16, 32}`, `p ∈ {17, 97, 193}`: 15 cases, all exactly enumerated via the validated DP.
- The effective cell counts are small (`p^w/n = 18 … 1164`). The agreement of `σ(gen)` with
  `√(2 ln(p^w/n))` is therefore a **consistency check, not an extrapolation**; the EV constant is not
  pinned down by this data.
- `D = Var/A` is not monotone in any single parameter across the cases tested (`0.069` at
  `n=16,p=17,m=8`; `1.49` at `n=16,p=97,m=8`). **No law for `D` is claimed** — the data do not
  determine one, and fitting one here would be unsupported.
- The `σ(0)` outlier size varies from `−3.0` to `+10.9` with no pattern identified over 15 cases.
  Whether `σ(0)` grows with `n` is **not determined by this data** and is the obvious next
  measurement.

---

# JOB A — pinning the fixed point `G(0)` (2026-07-21)

## 7.1 The algebraic identity: `G(0)` is a char-0 coset count

`z = (0,0)` means `e₁ = e₂ = 0`, equivalently (Newton, `p` odd) the power sums `p₁ = p₂ = 0`.

**Lemma (char 0).** For `n = 2^v`, the number of `M ⊂ μ_n` with `|M| = m` and `p₁(M) = p₂(M) = 0`
*identically* (not merely mod `p`) is
```
        #{p₁ = 0}      = C(n/2, m/2)      if 2 | m,  else 0
        #{p₁ = p₂ = 0} = C(n/4, m/4)      if 4 | m,  else 0
```
*Proof sketch.* A `0/1` (indeed any `ℕ`-) vanishing sum of `n`-th roots of unity with `n = 2^v` is a
union of antipodal pairs `{x,−x}`; so `p₁(M) = 0` iff `M` is such a union. **[THM, elementary — do NOT
cite Lam–Leung for this.** `Φ_n(X) = X^{n/2}+1`, so `f(X) = Σ c_i X^i` with `f(ζ)=0` has `Φ_n | f` in
`ℤ[X]` (Gauss); writing `f = (X^{n/2}+1)Q` forces `c_j = c_{j+n/2}`. Lam–Leung's Main Theorem is only
the *weight-set* statement `W(2^v) = 2ℕ`; the *structural* antipodal-pair claim is one they explicitly
decline to prove in general (Remark 5.3, false for `r ≥ 3`) and never state for `r = 1`. Our `n = 2^v`
is `r = 1`, where the four-line argument above settles it. See `audit_refs_listdecoding.md` §2.** The `n/2` antipodal pairs correspond bijectively to `μ_{n/2}` via `{x,−x} ↦ x²`, and
for `M` the union of the pairs indexed by `S ⊂ μ_{n/2}` we get `p₂(M) = 2·Σ_{y∈S} y`. So
`p₁ = p₂ = 0` iff additionally `S` has vanishing sum in `μ_{n/2} = μ_{2^{v−1}}` — the *same problem one
level down* — giving `C(n/4, m/4)` by a second application. ∎

**Verified by brute force**, independently of the DP, by explicit cyclotomic reduction (count vector
mod `x^{n/2}+1`) over *all* `m` for `n = 8` and `n = 16`: both closed forms match exactly in all 26
cases.

**Identification.** `C(n/4, m/4) = C(n/d₀, m/d₀)` with `d₀ = 4` = the least power of 2 exceeding
`w = 2`. This is **literally the `Λ₀` binomial** of `lambda0_growth.md` §1. The fixed-point count and
the char-0 collision count are the same coset combinatorics. Write `Λ₀ := C(n/4, m/4)` below.

## 7.2 The measurement: `G(0)` obeys `max(A, Λ₀)`

Exact DP, 44 cases, `n ∈ {16,32,64}`, `p ∈ {17,97,193,257,449,577}`, `m ∈ {4,8,12,16}`. Every run
asserts `Σ G = C(n,m)` exactly, which also certifies no `int64` overflow.

**(a) `G(0)/A` is NOT bounded** — it ranges `0.635 … 145.2` and grows without limit as `A → 0`.
Reporting it was the wrong normalisation: when `A → 0`, `G(0)` does not go to 0, it goes to `Λ₀`.

**(b) `G(0) = Λ₀` EXACTLY whenever `Λ₀ ≥ A`.** In **all 17** cases tested with `Λ₀ ≥ A`, the DP gives
`G(0,0) = C(n/4, m/4)` **on the nose** — the mod-`p` fibre contains *no* accidental solutions at all:

| n | p | m | A | `Λ₀ = C(n/4,m/4)` | `G(0,0)` | equal? |
|---|---|---|---|---|---|---|
| 16 |  97 | 4 | 0.193 | 4 | 4 | ✓ |
| 16 |  97 | 8 | 1.368 | 6 | 6 | ✓ |
| 16 | 193 | 4 | 0.049 | 4 | 4 | ✓ |
| 16 | 193 | 12 | 0.049 | 4 | 4 | ✓ |
| 16 | 257 | 8 | 0.195 | 6 | 6 | ✓ |
| 32 |  97 | 4 | 3.822 | 8 | 8 | ✓ |
| 32 | 193 | 4 | 0.965 | 8 | 8 | ✓ |
| 32 | 257 | 4 | 0.544 | 8 | 8 | ✓ |
| 32 | 449 | 4 | 0.178 | 8 | 8 | ✓ |
| 64 | 257 | 4 | 9.620 | 16 | 16 | ✓ |
| 64 | 449 | 4 | 3.152 | 16 | 16 | ✓ |
| 64 | 577 | 4 | 1.908 | 16 | 16 | ✓ |
| … (17/17) | | | | | | ✓ |

**This settles the deep-gap regime: the fixed point is a char-0 count, computed in closed form, with
no probabilistic content whatsoever.** And `C(n/4,m/4)` at constant gap is `O(1)` by
`lambda0_growth.md`.

**(c) `G(0)/max(A, Λ₀)` over all 44 cases: `[0.635, 2.990]`.** Extremes:

| n | p | m | A | `Λ₀` | `G(0,0)` | `G(0)/max(A,Λ₀)` |
|---|---|---|---|---|---|---|
| 32 | 449 |  8 | 52.17 | 28 | 156 | **2.990**  ← worst, at the crossover `A ≈ Λ₀` |
| 32 | 257 |  8 | 159.25 | 28 | 252 | 1.582 |
| 32 | 449 | 12 | 1120.0 | 56 | 1464 | 1.307 |
| 32 | 193 |  8 | 282.38 | 28 | 348 | 1.232 |
| 16 |  17 |  8 | 44.53 | 6 | 54 | 1.213 |
| 64 | 193 | 16 | 1.31e10 | 1820 | 1.31e10 | 1.0000 |
| 16 |  17 |  4 | 6.298 | 4 | 4 | **0.635**  ← smallest |

The worst cases sit at the **crossover** `A ≈ Λ₀`, exactly where `gas_large_s.md` located the hard
regime. Away from it the ratio is `1.00` to 4 decimals in both directions.

**(d) Growth in `n`: NOT DETERMINED.** The worst constant occurs at `n = 32`, not `n = 64`, so no
growth is visible — but this is **not** evidence of boundedness, because the `A ≈ Λ₀` crossover is
only sampled at three points (`m = 4`, `n = 16,32,64`, giving `1.27, 1.25, 1.88`). Reaching the
crossover at `n = 64, m = 8` needs `p ≈ 6070`, i.e. a `p² = 3.7e7` table (~2.6 GB) — beyond the memory
budget. **The `n`-dependence of the constant is open.**

## 7.3 Partial decomposition (honest: incomplete)

Define `G_ap(n,p,m) := #{S ⊂ μ_{n/2} : |S| = m/2, Σ S ≡ 0 mod p}` — the antipodal-pair subsets
(`p₁ = 0` in char 0) with `p₂ ≡ 0` mod `p`. Exactly computable by a 1-D DP; verified nesting
`Λ₀ ≤ G_ap ≤ G(0,0)` in all cases.

| n | p | m | A | `Λ₀` | `G_ap` | `G(0,0)` | `(G(0,0) − G_ap)/A` |
|---|---|---|---|---|---|---|---|
| 32 | 449 |  8 | 52.17 | 28 | 28 | 156 | **2.453** |
| 32 | 257 |  8 | 159.25 | 28 | 28 | 252 | 1.407 |
| 32 | 193 |  8 | 282.38 | 28 | 28 | 348 | 1.133 |
| 32 |  97 |  8 | 1117.90 | 28 | 44 | 1260 | 1.088 |
| 64 | 193 |  8 | 118826 | 120 | 248 | 119800 | 1.006 |
| 64 | 257 | 12 | 4.97e7 | 560 | 3600 | 49720208 | 0.9999 |

The residual `(G(0,0) − G_ap)/A → 1` for large `A`, as an unstructured remainder should. **But it
reaches `2.45` at the crossover and I have no algebraic account of that excess.** The subsets with
`p₁ ≡ 0 mod p` but `p₁ ≠ 0` in char 0 are not classified here. **Stated as open, not fitted.**

## 7.4 Job A(3) — the other short orbits: `z=0` is the unique anomaly

**Complete classification.** Stabiliser of `z = (e₁,e₂)` under `(e₁,e₂) ↦ (c e₁, c² e₂)`, `c ∈ μ_n`:

| stratum | condition on `c` | stabiliser | orbit size | count |
|---|---|---|---|---|
| `e₁ ≠ 0` | `c e₁ = e₁ ⟹ c = 1` | trivial | `n` | `(p²−p)/n` orbits |
| `e₁ = 0, e₂ ≠ 0` | `c² = 1 ⟹ c = ±1` | `{±1}` | `n/2` | `(p−1)/(n/2)` orbits |
| `e₁ = e₂ = 0` | all `c` | `μ_n` | `1` | 1 orbit |

So the short orbits are **exactly** the origin and the punctured line `e₁ = 0` — matching the measured
orbit histograms of §3.2 (`p=97,n=32`: `{1:1, 16:6, 32:291}`) with no residue. This is a finite,
complete check.

**Result: the punctured line is NOT anomalous.** Over all 44 cases, `max_{line} G` exceeds
`max_{bulk} G` in **2 cases only**, both `n=16, p=97, A=0.193`, where the values are `3` vs `2` —
integer granularity at `A < 1`, not structure. Standardised heights are systematically *lower* on the
line than in the bulk (`σ_line = 0.27 … 3.69` vs `σ_bulk = 1.47 … 11.90`, excluding the two `A<1`
cases).

**Verdict: `z = (0,0)` is the unique obstruction.** The proof shape of §5 survives intact.

---

# JOB B — attempting the two-part bound (2026-07-21)

## 8.1 What the argument would be

```
   Λ_max  ≤  max( G(0) ,  Λ_max^gen )
   Λ_max^gen := max over the (p^w − p)/n full-size orbits  (the line is dominated, §7.4)
```
- **Part 1 (`G(0)`) — controlled.** §7.2: `G(0) = Λ₀` exactly when `Λ₀ ≥ A`; otherwise
  `G(0) ≤ 2.990·max(A, Λ₀)` over the tested range. `Λ₀ = C(n/4,m/4) = O(1)` at constant gap.
- **Part 2 (`Λ_max^gen`) — needs a union bound.** Pick one representative per full-size orbit
  (`N_orb = (p^w−p)/n` of them; §3.2 shows `G` is constant on orbits so representatives suffice, and
  §3.1 shows the representatives are essentially uncorrelated). Then
  ```
       P( Λ_max^gen ≥ L )  ≤  N_orb · P( G(z) ≥ L )     for a GENERIC z, uniform over orbits
  ```
  and one needs `N_orb · P(G ≥ L) < 1` at the target `L = C·max(A, Λ₀)`.

**The union bound therefore needs exactly one input: a tail estimate `P(G(z) ≥ L)` for a generic `z`,
uniform over orbit representatives.** Everything else is now supplied.

## 8.2 What the data supports — and does not

**The conclusion form holds cleanly.** Over all 44 exact cases:
```
        Λ_max^gen  ≤  1.876 · max(A, Λ₀)          (max observed 1.876, at n=64, p=193, m=4)
        G(0)       ≤  2.990 · max(A, Λ₀)          (max observed 2.990, at n=32, p=449, m=8)
   so   Λ_max      ≤  2.990 · max(A, Λ₀)
```

**But no standard tail form reproduces it.**

*(i) Poisson tail — fails, badly.* Comparing the empirical bulk tail against `N_bulk·P(Pois(A) ≥ L)`:

| n | p | m | A | `L` | empirical | Poisson model | ratio |
|---|---|---|---|---|---|---|---|
| 64 | 577 |  8 | 13294.6 | 14460 = `Λ^gen` | 64 | `3.7e−18` | **1.7e+19** |
| 64 | 449 | 12 | 1.63e7 | 16315729 | 64 | `5.4e−05` | **1.2e+06** |
| 32 | 449 |  8 | 52.17 | 97 | 32 | `3.8e−03` | **8.4e+03** |
| 16 | 257 |  8 | 0.195 | 5 | 16 | `0.131` | 122 |
| 64 | 257 | 16 | 7.40e9 | 7396455421 | 64 | `2.09e+04` | **0.0031** |
| 32 | 193 | 12 | 6061.7 | 6192 | 32 | `1784` | 0.018 |

Errors run from `3e−3` to `2e+19`, **in both directions**. A Poisson union bound would be unsound.

*(ii) Gaussian tail with the true variance — also fails.* A union bound over `N_orb` sub-Gaussian
cells would give `Λ^gen ≤ A + σ√(2 ln N_orb)`. Measured `σ_bulk / √(2 ln N_orb)`:

| range | cases |
|---|---|
| `0.62 – 0.98` | `n=16,p=17`; `n=32,p=193`; `n=64,p=193/257` |
| `1.0 – 1.5` | `n=16,p=97`; `n=32,p=97/257`; `n=64,p=449` |
| `1.5 – 2.0` | `n=32,p=449`; `n=64,p=577` |
| `2.2 – 2.9` | `n=16,p=193/257` (all with `A < 0.4`) |

**No uniform constant.** The bound is violated (ratio `> 1`) in 24 of 44 cases, by up to `2.92×`.
Excluding `A < 1` (where Gaussian language is meaningless — `G` takes values in `{0,1,2}`) the ratio
still reaches `1.81` (`n=64, p=577, m=12`). **Inconclusive: I cannot state the per-orbit tail in
Gaussian form with a constant this data supports.**

## 8.3 The residue, stated as a conjecture

The two-part decomposition is sound and Part 1 is now algebraic. **Part 2 is the entire residue**, and
it is *not* reducible to a Poisson or sub-Gaussian tail. What the data does support is the conclusion:

> **Conjecture (fibre-max law, `w = 2`).** With `d₀` the least power of 2 exceeding `w`,
> ```
>       Λ_max(n, p, m, w)  ≤  C · max( C(n,m)/p^w ,  C(n/d₀, m/d₀) )
> ```
> for an absolute constant `C`. **All 44 exact cases satisfy this with `C = 3`** (observed max
> `2.990`; generic part alone `1.876`).

This is the same `max(A, Λ₀)` shape `gas_large_s.md` proposed, now (i) verified against the *exact*
maximum rather than a Poisson-EV proxy, (ii) with `Λ₀` identified as a genuine char-0 count with a
proved closed form, and (iii) with the fixed point `z=0` shown to obey it too rather than being an
exception.

**What remains unproved, precisely:** a bound `P(G(z) ≥ C·max(A,Λ₀)) < n/p^w` for generic `z`, uniform
over orbit representatives. §8.2 shows this cannot be obtained from the annealed Poisson model or from
a second-moment sub-Gaussian estimate; §4.2 shows it is not obtainable from low-degree moments in the
`A ≲ 1` regime. **No route to it is offered here.**

---

## 9. Coverage and caveats for Jobs A and B

- **Exactness.** All 44 cases are full exact `int64` DP with `Σ G = C(n,m)` asserted (which certifies
  no overflow). The char-0 closed form is independently brute-force verified for `n = 8, 16`, all `m`.
  `G_ap` is an exact 1-D DP with its own total assertion.
- `w = 2` only, `n ≤ 64`, `p ≤ 577`. **The constant `C = 3` is an observation over this range, not an
  asymptotic claim.**
- **The `n`-growth of `C` is undetermined** (§7.2d): the `A ≈ Λ₀` crossover, where the constant is
  attained, is sampled at only 3 points, and the next crossover point (`n=64, m=8`) needs a ~2.6 GB
  table. This is the single most important missing measurement and it is a memory problem, not a
  conceptual one — a chunked or exponential-sum evaluation of `G` at large `p` would settle it.
- The residual excess `(G(0,0) − G_ap)/A ≈ 2.45` at the crossover (§7.3) is **unexplained**. The
  subsets with `p₁ ≡ 0 mod p` but `p₁ ≠ 0` in char 0 are not classified.
- The two `line > bulk` exceptions (§7.4) are at `A = 0.193` with values `3` vs `2`. I read these as
  integer granularity, but with `n = 16` and 44 cases I cannot exclude a genuine small-`A` effect on
  the line. **Flagged, not resolved.**
- §8.2's rejection of the Gaussian form is a rejection of a *uniform constant* over the tested range.
  It does not exclude a tail estimate with an `(n,p,m)`-dependent constant, which may well be the
  right object.

---

# JOB A′ — the crossover constant, and why it is what it is (2026-07-21)

## 10.1 ⚠ CORRECTION: `C = 3` is REFUTED

§8.3 conjectured `Λ_max ≤ C·max(A, Λ₀)` with `C = 3` "supported by all 44 cases". That sample did
not reach the crossover. Sampling the crossover properly (choosing, for each `(n,m)`, the primes
`p ≡ 1 mod n` that put `A` near `Λ₀`) gives:

```
        MAX OBSERVED  C = Λ_max / max(A, Λ₀)  =  5.951      (n=32, p=577, m=8)
        MAX OBSERVED  C_gen = Λ_max^gen / max(A, Λ₀)  =  2.786
```

**`C = 3` is false for `Λ_max`.** It is driven entirely by the fixed point: at `n=32, p=577, m=8`,
`A = 31.59`, `Λ₀ = 28`, `Λ_max^gen = 88` (`C_gen = 2.79`) but `G(0,0) = 188` (`C = 5.95`).

## 10.2 Why: `G(0)` = char-0 cosets + SPORADIC ORBITS

Scanning `m = 4` over many primes (using an `O(n²)` exact counter, §10.3) reveals that `G(0,0)` takes
only values `Λ₀ + n·N_sp` for a small integer `N_sp`:

| n | `Λ₀ = n/4` | `G(0,0)` by prime |
|---|---|---|
| 64 | 16 | `16` at **all** of `p = 193, 257, 449, 577, 641, 769, 1153, 1217` (`N_sp = 0`) |
| 128 | 32 | `160` at `p = 257, 641, 1409`; `32` at `p = 769, 1153, 2689, 3329, 3457` (`N_sp ∈ {0,1}`) |
| 256 | 64 | `64` everywhere except `p = 257` (where `μ_n = F_p^*`, degenerate) |
| 512 | 128 | `128` at all 25 primes tested (`N_sp = 0`) |

**Interpretation.** `Λ₀ = n/4` is the char-0 family: for `m = 4`, `p₁ = p₂ = 0` forces the set
`{x, −x, ix, −ix} = xμ_4`, a `μ_4`-coset, and there are `n/4` of them (this is the §7.1 lemma
specialised). At `m = 4` the *extra* solutions come in **complete `μ_n`-orbits of size `n`** — and
each corresponds to a solution of the quartic `x⁴ + Bx + C` with
`B ≠ 0` having all four roots in `μ_n mod p`. Whether such a solution exists is a **splitting
condition on `p`** (Chebotarev-type), which is exactly why `G(0,0)` jumps discontinuously between
`32` and `160` as `p` varies with no size trend.

> **⚠ SCOPE (added 2026-07-21).** "Complete orbits of size `n`" is a **theorem at `m = 4` only**,
> where a nontrivial stabiliser forces `{±a,±b}` with `b = ±ia`, i.e. a `μ₄`-coset already counted
> in `Λ₀`. It is **false for even `m ≥ 6`** — see **STEP 1(1)** below and
> `audit_G0_orbit_correction.md`. The earlier justification "as they must, since `M ↦ cM` fixes
> `z = 0`" was a non-sequitur: fixing the fibre does not make the action free. Correct general
> form: `G(0) = Λ₀ + Σ_{sporadic O} |O|` with `|O| = n/d`, `d = |Stab| < d₀`.

This **explains the crossover constant quantitatively**: at the crossover `A ≈ Λ₀`,
```
        C  ≈  (Λ₀ + n·N_sp)/Λ₀  =  1 + n·N_sp/Λ₀
```
- `m = 4` (`Λ₀ = n/4`): `C ≈ 1 + 4·N_sp`. **Predicts `C = 5` for `N_sp = 1` — observed `5.0000`
  exactly at `n=128, p=641`** (`A = 25.96`, `Λ₀ = 32`, `G(0,0) = 160`).
- `m = 8` (`Λ₀ = C(n/4,2)`): at `n=32`, `Λ₀ = 28`, `N_sp = 5` gives `G(0,0) = 28 + 160 = 188` —
  **observed exactly**, and `C = 188/31.59 = 5.951`.

**The fixed point is therefore fully accounted for**: `G(0) = Λ₀ + Σ_{sporadic O} |O|`, a
decomposition into a char-0 coset count plus an arithmetic sporadic count. (At `m = 4`, and
whenever `m` is odd, every `|O| = n` and this is `Λ₀ + n·N_sp`; for even `m ≥ 6` short orbits
occur — **STEP 1(1)**.) Bounding `C` reduces to **bounding the number of sporadic orbits `N_sp`**
— a concrete, finite, algebraic question about `F_p`-points of an explicit 0-dimensional
scheme, not a probabilistic one.

## 10.3 Method note — reaching `n = 512` without a `p²` table

The `p²` DP is hopeless at the `m=4` crossover for `n ≥ 256` (`p ≈ 1653, 4700`). It is also
unnecessary. For a **disjoint** union, `(e₁,e₂)` composes as `e₁ = s₁+s₂`, `e₂ = q₁+q₂+s₁s₂`. With
`H[s,q]` the 2-subset histogram — supported on only `C(n,2)` points, so stored sparsely — the ordered
pairs of 2-subsets with `e₁=e₂=0` obey `s₂ = −s₁`, `q₂ = s₁²−q₁`, so
```
      N_all = Σ_{(s₁,q₁)} H[s₁,q₁] · H[−s₁, s₁²−q₁]
      G(0,0) = (N_all − N_share1) / 6        (P₁ = P₂ impossible: needs a+b = ab = 0)
```
`O(n²)` hash lookups plus an `O(n³)` overlap correction — **no `p²` storage at all**. Implemented as
`g00_m4` and **validated against the full DP** at `(n,p) = (64,193), (128,257), (128,641), (128,769)`
(exact agreement), and the DP itself independently re-validated at `n=128` against explicit
enumeration of all `C(128,4) = 10 668 000` 4-subsets.

## 10.4 Is `C` growing with `n`? — NOT DETERMINED, but no growth seen

`max_p C` at the crossover, over 40 primes per `n` (`m=4`), 25 for `n ≥ 256`:

| n | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|
| `max_p C` (`m=4`) | 1.00 | 1.00 | 1.00 | **5.00** | 1.00 | 1.00 |
| `max_p N_sp` | 0 | 0 | 0 | 1 | 0 (10 at degenerate `p=257`) | 0 |

and at other `m` (full DP, all primes `p ≡ 1 mod n` up to ~1300, plus `p = 2017, 2081` for `m=12`):

| `(n,m)` | `(16,8)` | `(32,8)` | `(16,12)` | `(32,12)` |
|---|---|---|---|---|
| `max_p C` | 1.333 | **5.951** | 1.270 | 2.714 |
| at `p` | 97 | 577 | 17 | 2017 |

**`C` is erratic, not monotone.** It is large exactly when a sporadic orbit happens to exist at a
prime near the crossover — an arithmetic coincidence, not a size effect. Over `n = 16 … 512` at
`m = 4` there is **no growth trend**. But:

- **This is not evidence of boundedness.** The `m`-dependence is the worry: `max_p N_sp` was `0–1`
  for `m=4` but reached `5` for `m=8` at `n=32`. Since `C ≈ 1 + n·N_sp/Λ₀`, and for `m=8`
  `Λ₀ = C(n/4,2) ≈ n²/32`, one gets `C ≈ 1 + 32·N_sp/n` — which **decays** in `n` if `N_sp` stays
  bounded, but grows if `N_sp` grows faster than `n`.
- **I cannot test this.** The `m=8` crossover needs `p ≈ 6073` at `n=64` (a 2.6 GB table,
  `1.8e10` ops) and `p ≈ 53689` at `n=128`. The `m=4` fast counter does not generalise cheaply to
  `m=8` (the overlap inclusion–exclusion has terms of size 1,2,3). **The `n`-growth of `N_sp` at
  `m ≥ 8` is the open question, and it is the one that decides the conjecture.**

---

# JOB B′ — the generic tail, characterised (2026-07-21)

## 11.1 The headline: the generic tail at `C = 3` is EMPTY

For every case tested, over the full-orbit cells (`e₁ ≠ 0`), the fraction with
`G(z) ≥ 3·max(A, Λ₀)` is **exactly zero** — not small, zero. 18 of 18 cases.

| n | p | m | `A` | `Λ₀` | `N_orb` | `≥1.5d` | `≥2d` | `≥2.5d` | `≥3d` | required `n/p²` | `Λ^gen/d` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 32 | 577 |  8 | 31.59 | 28 | 10 386 | 5.17e−02 | 3.85e−03 | 3.85e−04 | **0** | 9.6e−05 | 2.785 |
| 32 | 641 |  8 | 25.60 | 28 | 12 820 | 1.58e−02 | 7.02e−04 | 7.80e−05 | **0** | 7.8e−05 | 2.786 |
| 64 | 193 |  4 | 17.06 | 16 |    579 | 1.04e−02 | 0 | 0 | **0** | 1.7e−03 | 1.876 |
| 32 | 449 |  8 | 52.17 | 28 |  6 286 | 9.55e−04 | 0 | 0 | **0** | 1.6e−04 | 1.859 |
| 32 | 1153 | 12 | 169.84 | 56 | 41 508 | 3.86e−04 | 0 | 0 | **0** | 2.4e−05 | 1.749 |
| 128 | 641 |  4 | 25.96 | 32 |  3 205 | 0 | 0 | 0 | **0** | 3.1e−04 | 1.406 |
| … 12 further cases … | | | | | | 0 | 0 | 0 | **0** | | 1.00 – 1.33 |

**(2) The union-bound requirement is met with room to spare.** It needs
`P(G(z) ≥ 3·max(A,Λ₀)) < n/p^w`. The empirical LHS is `0` and the requirement is `2.4e−05 … 1.7e−03`.
**Not marginal — the constraint is inactive.** `C = 3` is safe *for the generic part*; the conjecture
fails only through `G(0)`, which §10.2 now handles algebraically.

**(1) Does the fraction shrink with `n` at fixed ratio? — NO CLEAN LAW.** The `≥1.5d` fraction is
governed by **proximity to the crossover**, not by `n`: it is `5.2e−02` at `A/Λ₀ = 1.13`, `1.6e−02` at
`0.91`, and exactly `0` once `A/Λ₀` is away from 1 in either direction. **Reported as inconclusive on
`n`; the controlling variable is `A/Λ₀`.**

## 11.2 (3) The shape: a short terminating tail, not a hard ceiling

The exact top of the generic distribution (value, #cells, #orbits, `G/d`):

```
 n=32 p=577 m=8  d=31.59 : (88,32,1,2.79) (82,32,1,2.60) (81,32,1,2.56) (80,32,1,2.53)
                            (77,32,1,2.44) (74,128,4,2.34) (73,32,1,2.31) (72,32,1,2.28)
 n=32 p=641 m=8  d=28.00 : (78,32,1,2.79) (67,32,1,2.39) (63,32,1,2.25) (61,32,1,2.18)
                            (57,128,4,2.04) (56,32,1,2.00) (55,64,2,1.96) (54,160,5,1.93)
 n=64 p=193 m=4  d=17.06 : (32,64,1,1.88) (29,64,1,1.70) (28,128,2,1.64) (27,64,1,1.58)
                            (26,64,1,1.52) (25,256,4,1.47) (24,640,10,1.41) (23,1024,16,1.35)
```

Every top value occupies a whole number of `μ_n`-orbits (32, 64, 128, 160 cells = 1, 2, 4, 5 orbits at
`n=32`) — the §3.2 quantisation, exact. The decay is **smooth**, one or a few orbits per level, with no
plateau at the maximum. **So this is not a hard combinatorial ceiling — it is a genuine but very short
tail that terminates well below `3d`.** I decline to claim a ceiling mechanism.

One striking regularity, reported without explanation: `Λ^gen/d = 2.785` and `2.786` at the two
independent crossover points `(32,577,8)` and `(32,641,8)`. With two coincident points I treat this as
**suggestive only**.

---

## 12. Revised statement, and what is now open

> **Conjecture (revised).** ⚠ *Superseded by §14 — the sporadic term is additive, not multiplicative.* With `d₀` = least power of 2 exceeding `w`, and `Λ₀ = C(n/d₀, m/d₀)`:
> ```
>    Λ_max^gen  ≤  3 · max( C(n,m)/p^w , Λ₀ )        [generic part; tail above 3·max is EMPTY,
>                                                     max observed 2.786, 18/18 cases]
>    G(0)       =  Λ₀ + Σ_orbits |O|  ≤  Λ₀ + n·N_sp   [fixed point; = Λ₀+n·N_sp iff m=4 or m odd
>                                                       — see STEP 1(1)]
>    Λ_max      ≤  max of the two
> ```
> so `Λ_max ≤ poly(n)·max(1, A)` **iff `N_sp = poly(n)`**.

**Corrections to earlier sections of this note, forced by the wider data:**
1. §8.3's `C = 3` for `Λ_max` is **refuted** (max observed `5.951`). It survives only for the
   *generic* part.
2. §7.2's `G(0)/max(A,Λ₀) ∈ [0.635, 2.990]` was a **sampling artefact** of not reaching the
   crossover; the true range over the crossover-sampled set is `[0.635, 5.951]`.
3. §0's "`G(0)` enhancement is a bounded multiplicative factor `≤ 1.22`" is **wrong in general** —
   correct only away from the crossover. At the crossover it is `≈ 1 + n·N_sp/Λ₀`.

**What is now open, precisely:** bound `N_sp(n,m)`, the number of `μ_n`-orbits of `m`-subsets of `μ_n`
with `e₁ ≡ e₂ ≡ 0 mod p` that are *not* char-0 solutions. This is a finite algebraic question — the
`F_p`-point count of an explicit 0-dimensional scheme, governed by a splitting condition — and it has
replaced the probabilistic tail estimate as the residue. Measured: `N_sp ≤ 1` for `m=4`,
`n = 16…512` (40 primes each); `N_sp ≤ 5` for `m=8`, `n=32`. **Its growth in `n` at `m ≥ 8` is
untested and is the decisive missing measurement.**

**Coverage.** All counts exact (`int64` DP with `Σ G = C(n,m)` asserted, or the `O(n²)` sparse counter,
cross-validated against each other and against explicit enumeration at `n = 128`). Crossover reached
for `m=4` at `n ≤ 512`, `m=8` at `n ≤ 32`, `m=12` at `n ≤ 32`. `w = 2` throughout.

---

# JOB A″ — attacking `N_sp` directly (2026-07-21)

## 13.1 The `m=4` object IS a plane conic

At `m = 4`, normalise by dilation to `a = 1`. An orbit is `(b,c,d) ∈ μ_n³` with
`1+b+c+d = 0` and `1+b²+c²+d² = 0`. Eliminating `d = −1−b−c` from the second equation:

```
      1 + b² + c² + (1+b+c)² = 0   ⟹   2(b² + bc + c² + b + c + 1) = 0
```
so the whole `m=4` problem is the **plane conic**
```
      Q(b,c) :   b² + b c + c² + b + c + 1 = 0 ,        d = −1−b−c
```
with `T := #{(b,c,d) ∈ μ_n³ : Q = 0, all distinct from 1 and each other}` and, exactly,
```
      G(0,0) = n·T/24 ,        N_sp = (T − 6)/24 .
```
**Validated against the exact DP** at `(n,p) = (64,193), (64,257), (128,257), (128,641), (128,769),
(128,1409), (256,769), (256,3329)` — exact agreement in all 8. Cost drops from `O(n²)` (or `O(p²)`)
to **`O(n log p)`**, which is what makes §13.4 possible.

**Structure of `Q`** (verified symbolically): absolutely irreducible (irreducible over `Q`, `Q(i)`,
`Q(√−3)`, and `Q̄`); discriminant as a quadratic in `b` is `−3c²−2c−3`; it has the rational point
`(−1, i)`, so over `F_p` (once `i ∈ μ_n`, i.e. `4 | n`) it is a smooth genus-0 curve `≅ P¹`.
Crucially, `Q` has **6 monomials**, so it is **not** of the binomial form `b^i c^j = ζ` — i.e. **not a
torsion translate of a subtorus**. By Lang's theorem (Ihara–Serre–Tate; Laurent for `G_m²`) it
therefore contains only **finitely many torsion points**.

## 13.2 ⚠ Job 1(b) REFUTED: the sporadics are not reductions of char-0 configurations

The hypothesis was that sporadics form "a finite fixed set of algebraic configurations that happen to
reduce into `μ_n` mod `p`", so that `N_sp` would be bounded by an absolute constant. **This is false.**

In `μ_{2^v}` there are **no non-char-0 configurations at all** to reduce. By Conway–Jones (and
Lam–Leung), a vanishing sum of 4 roots of unity is a combination of the 2-term relation `x + (−x)` and
the 3-term relation `x(1+ω+ω²)`; since `n = 2^v` contains **no cube roots of unity**, only the 2-term
relation is available, so every weight-4 vanishing sum is **two antipodal pairs**. Verified
exhaustively over all `μ_64`: the only solution triple is `{16,32,48} = μ_4`, i.e. `T = 6`.

**So every sporadic orbit is a genuinely characteristic-`p` object**: a point of `Q` lying in
`μ_n × μ_n` over `F_p` that does *not* lift to a torsion point in characteristic 0. The correct
framework is Job 1(a) — a **subgroup point count on a curve over `F_p`** — and Chebotarev/char-0
rigidity does **not** bound it.

## 13.3 What the standard tools actually give

Detecting `μ_n`-membership by multiplicative characters, with `Ĥ` the `(p−1)/n` characters trivial on
`μ_n`, and parametrising the conic by `P¹`:
```
      T = (n/(p−1))³ · Σ_{χ₁,χ₂,χ₃ ∈ Ĥ}  Σ_{s ∈ P¹(F_p)} χ₁(b(s)) χ₂(c(s)) χ₃(d(s))
```
- **Main term** (all `χ` trivial): `≈ #Q(F_p) · (n/p)³ ≈ n³/p²`. At the crossover
  `p ≈ √(4C(n,4)/n) ≈ √(n³/6)`, this is `≈ 6` — **exactly the char-0 count**. So `N_sp` is a *pure
  fluctuation term* with predicted mean `O(1)`, indeed `→ 0`. **The data confirms this**: mean `N_sp`
  is `≈ 0.1` and flat across `n = 1024 … 16384` (§13.4).
- **Weil error**: each nontrivial character sum along the genus-0 curve is `O(√p)`, and there are
  `((p−1)/n)³` of them, so the error bound is `(n/(p−1))³ · ((p−1)/n)³ · O(√p) = O(√p)`. At the
  crossover `√p ≈ n^{3/4}`. **The Weil error swamps the main term by a factor `n^{3/4}`.**

So the honest answer to Job 1(a): **the standard tools give `N_sp = O(n^{3/4})` at `m = 4`, not
`O(1)`.** This is the usual "subgroup smaller than the Weil error" barrier. Note however that
`O(n^{3/4})` is *polynomial*, which §15 shows is already enough.

## 13.4 Job 2 — measured growth of `N_sp`

**(a) `m = 4`, via the conic** (`O(n log p)`; 24 primes straddling the crossover per `n`):

| `n` | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `max_p N_sp` | 0 | 0 | 0 | 1 | 0 | 0 | 1 | **3** | 2 | **3** | 2 |
| `mean_p N_sp` | 0 | 0 | 0 | .33 | 0 | 0 | .04 | .14 | .08 | .17 | .17 |

**`N_sp` is not bounded by 1** (my §10 statement, based on `n ≤ 512`, was premature). It reaches 3.
But the **mean is flat at `≈ 0.1`**, exactly as the `n³/p² ≈ 6` main-term calculation predicts. The
growth of the *max* from 0 to 3 over ten octaves is weak and is a max over a **finite prime sample** —
it is not, and cannot be, a bound on `max` over all `p`.

**(b) `m = 8`, via the `O(p²m)` character sum** (reaching `(n,m,p) = (64,8,7489)`, where the `p²` DP
would need 2.6 GB):

| `n` | 16 | 32 | 64 |
|---|---|---|---|
| `max_p N_sp` (`m=8`) | 0 (2 primes) | **4** (10 primes) | 2 (4 primes) |

**No growth in `n` at fixed `m`** — it goes *down* from `n=32` to `n=64`.

**(c) `m`-growth at fixed `n = 32`** (character sum, primes near each crossover):

| `m` | 4 | 6 | 8 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| `Λ₀` | 8 | **0** | 28 | **0** | 56 | 70 | 56 |
| `max_p N_sp` | 0 | 0 | 4 | 1 | **8** | 7 | **8** |

`N_sp` **grows with `m`**, peaking around `m ≈ n/2`. The `m = 20` column reproduces `m = 12` exactly —
the `m ↔ n−m` duality of §7, confirmed again.

**Verdict on Job 2: `N_sp` grows with `m`, not with `n`.** But the constant-density regime that the
challenge lives in (`m = ρn`) is **out of reach**: `n=64, m=32` needs `p ≈ 1.2e7` and `p²m ≈ 5e15`
operations. **Whether `N_sp` is poly or exponential in `n` at constant density is NOT DETERMINED.**

## 14. ⚠ The `m ≡ 2 mod 4` control BREAKS the multiplicative conjecture

The control at `m = 10` (where `4 ∤ m`, so `Λ₀ = 0`) is decisive against §12's form:

| n | m | p | A | `Λ₀` | `G(0,0)` | `N_sp` | `C₀ = G(0,0)/max(A,Λ₀)` |
|---|---|---|---|---|---|---|---|
| 32 | 10 | 8609 | 0.87 | 0 | 32 | 1 | **36.76** |

When `Λ₀ = 0` and `A → 0`, a *single* sporadic orbit still contributes `G(0,0) = n`, so
`C₀ = n/A → ∞`. **`Λ_max ≤ C·max(A, Λ₀)` is therefore false for any constant `C`** — the sporadic term
is **additive, not multiplicative**. §12's conjecture must be restated:

> **Conjecture (re-revised).**
> ```
>    Λ_max  ≤  max( 3·max(A, Λ₀) ,  Λ₀ + n·N_sp )
> ```
> the first term from the empty generic tail (§11, unchanged), the second an **upper bound**
> (`G(0) = Λ₀ + Σ_orbits |O| ≤ Λ₀ + n·N_sp`, `N_sp` := the number of sporadic orbits).

⚠ **Corrected 2026-07-21.** This previously read "the second an **identity** (`G(0) = Λ₀ + n·N_sp`
… an integer in every case measured)". That is false for even `m ≥ 6` — contradicted by this
note's own **STEP 1(1)** table (`38.50`, `773.50`, `1048.50`, `57.50`). The bound direction, which
is all §15 uses, is unaffected. See `audit_G0_orbit_correction.md`.

## 15. Job 3 — the payoff, stated exactly

At constant gap, `A ≪ 1` and `Λ₀ = O(1)` (`lambda0_growth.md`), so the bound collapses to
```
      Λ_max  ≤  max( O(1) ,  O(1) + n·F )  =  O(n · F)        where  N_sp ≤ F(n,m).
```

**Therefore `Λ_max = poly(n)` ⟺ `F = poly(n)`.**

This is the useful conclusion, and it is much weaker than what was feared:

- **`F = O(1)` suffices but is NOT necessary.** It would give `Λ_max = O(n)`.
- **Any `F = poly(n)` suffices.** In particular the Weil bound `F = O(n^{3/4})` of §13.3 gives
  `Λ_max = O(n^{7/4})` — **so `m = 4` is CLOSED, unconditionally, by standard tools.**
- **For any FIXED `m`, the problem is already closed trivially**: `N_sp ≤ C(n,m)/n = O(n^{m−1})`,
  polynomial in `n`. So no new idea is needed for bounded `m`.
- **The entire difficulty is `m` growing with `n`.** At `m = ρn` the trivial bound `C(n,m)/n` is
  exponential, and nothing above applies.

**Sharpened statement of the residue:**

> Bound `N_sp(n, m, p) :=` **the number of sporadic `μ_n`-orbits** at `z = 0` by `poly(n)`
> **uniformly in `m`**. (⚠ *Not* `(G(0,0) − Λ₀)/n`: that division is only valid at `m = 4` or
> `m` odd — **STEP 1(1)**. In general `G(0,0) − Λ₀ = Σ|O| ∈ [2n·N_sp/d₀, n·N_sp]`.)

**One caveat I want on the record.** `G(0,0) − Λ₀ = Σ_orbits |O|` is the fibre count at `z = 0` minus its
char-0 part. Bounding it is therefore *a max-fibre bound at a single distinguished point* — the same
species of object as the original problem. The reduction is genuine progress (one explicit, maximally
symmetric point instead of a max over `p^w` cells, and the generic part is now settled by the empty
tail of §11), but it is **not** a reduction to a different kind of question, and §4's circularity
warning applies to it with equal force. I do not claim this residue is easier than the original
problem — only that it is smaller and sharper.

## 16. Coverage for §§13–15

- **Exact / validated.** The conic identity `G(0,0) = nT/24` is checked against the exact DP at 8
  `(n,p)`; the `O(p²m)` character sum reproduces the exact DP to `~1e-14` at 5 `(n,p,m)` and is
  integer-valued to `1e-13`. The char-0 classification is verified by exhaustive search over `μ_64`.
- **`m=4`** measured to `n = 2^14` with 24 primes per `n`; **`m=8`** to `n = 64` with 4–10 primes;
  **`m ≤ 20`** at `n = 32`.
- **`max_p N_sp` is a max over a finite prime sample**, never over all `p`. The `m=4` numbers rest on
  24 primes each; a larger sample would likely raise the max. **No claim of a true maximum is made.**
- **Not determined:** the growth of `N_sp` in the constant-density regime `m = ρn` — the only regime
  the challenge actually needs. Reaching `n=64, m=32` requires `p ≈ 1.2e7`; both the DP and the
  character sum are infeasible there, and I know of no cheaper exact route.
- The `O(n^{3/4})` Weil bound of §13.3 is a **sketch**, not a proof: I did not verify the constant or
  the genus-0 parametrisation's behaviour at the points where `b`, `c`, or `d` degenerates.

---

# STEP 1(3) — THE FIBRE IS A CONSTANT-WEIGHT CODE  ⚠ *see §21: this region IS the Johnson region; what is new is only a sharper constant*

*2026-07-21. This is the strongest result in this note and it needs no arithmetic input at all —
no gas conjecture, no `N_sp`, no character sums. It is a classical coding bound applied to an object
we only just recognised as a code.*

## 17.1 The separation lemma (proof)

**Lemma.** If `M ≠ M'` are `m`-subsets of `μ_n` with the same `(e_1,…,e_w)`, then
`|M \ M'| ≥ w+1`, hence Hamming distance `d(M,M') ≥ 2(w+1)`.

*Proof.* Let `C = M∩M'`, `S = M\M'`, `S' = M'\M`, `k = |S| = |S'|`. The monic polynomials
`f_M = ∏_{x∈M}(X−x)` and `f_{M'}` agree in their top `w+1` coefficients, so `deg(f_M − f_{M'}) ≤ m−w−1`.
Also `f_M − f_{M'} = f_C·(f_S − f_{S'})` with `deg f_C = m−k`, and `f_S − f_{S'} ≠ 0` (as `S ≠ S'`)
of degree `≤ k−1` (leading terms cancel). Hence `m−k ≤ m−w−1`, i.e. `k ≥ w+1`. ∎

**So each fibre is a binary code of length `n`, constant weight `m`, minimum distance `≥ 2(w+1)`.**

## 17.2 The Plotkin/Johnson bound

Standard argument: `M` codewords, `s_k` = number with a 1 in column `k`, `Σ_k s_k = |C|·m`.
```
   C(|C|,2)·2δ  ≤  Σ_{i<j} d(c_i,c_j) = Σ_k s_k(|C|−s_k) ≤ |C|²m − |C|²m²/n = |C|²·m(n−m)/n
```
giving, with `δ = w+1`,
```
   ┌─────────────────────────────────────────────────────────────────┐
   │   Λ_max  ≤   (w+1)·n / ( (w+1)·n − m(n−m) ) ,   valid whenever  │
   │             (w+1)·n > m(n−m) ,  i.e.   γ > ρ(1−ρ)               │
   └─────────────────────────────────────────────────────────────────┘
       γ := (w+1)/n ,  ρ := m/n .   Asymptotic value:  γ / (γ − ρ(1−ρ)).
```
**This is an absolute constant — no dependence on `n`, `p`, or any arithmetic.** It bounds *every*
fibre, not just `z=0`, so it bounds `Λ_max` directly.

## 17.3 Verification — 0 failures

Checked against exact fibre maxima (DP at `w=2`; full enumeration at general `w`), every case where
the bound applies:

| n | p | m | w | denom | Johnson | ⌊·⌋ | **true `Λ_max`** | holds |
|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 13 | 2 | 9 | 5.333 | 5 | 3 | ✓ |
| 16 | 17 | 14 | 2 | 20 | 2.400 | 2 | 1 | ✓ |
| 16 | 17 | 15 | 2 | 33 | 1.455 | 1 | 1 | ✓ |
| 16 | 97 | 13 | 2 | 9 | 5.333 | 5 | 2 | ✓ |
| 32 | 97 | 30 | 2 | 36 | 2.667 | 2 | 1 | ✓ |
| 32 | 97 | 31 | 2 | 65 | 1.477 | 1 | 1 | ✓ |
| 16 | 17 | 8 | 4 | — | 5.00 | 5 | 2 | ✓ |
| 16 | 17 | 12 | 4 | — | 2.50 | 2 | 1 | ✓ |
| 16 | 17 | 8 | 5 | — | 3.00 | 3 | 2 | ✓ |
| 16 | 17 | 12 | 6 | — | 1.75 | 1 | 1 | ✓ |
| 32 | 97 | 6 | 8 | — | 2.18 | 2 | 1 | ✓ |
| … ~60 further `(n,p,m,w)` … | | | | | | | | **✓ (0 failures)** |

## 17.4 The region it settles

`Λ_max ≤ γ/(γ − ρ(1−ρ))`:

| `ρ` | `ρ(1−ρ)` | `γ=.20` | `γ=.25` | `γ=.30` | `γ=.40` | `γ=.50` |
|---|---|---|---|---|---|---|
| 0.50 | 0.2500 | — | — | 6.00 | 2.67 | 2.00 |
| 0.40 | 0.2400 | — | 25.00 | 5.00 | 2.50 | 1.92 |
| 0.30 | 0.2100 | — | 6.25 | 3.33 | 2.11 | 1.72 |
| 0.25 | 0.1875 | 16.00 | 4.00 | 2.67 | 1.88 | 1.60 |
| 0.20 | 0.1600 | 5.00 | 2.78 | 2.14 | 1.67 | 1.47 |
| 0.10 | 0.0900 | 1.82 | 1.56 | 1.43 | 1.29 | 1.22 |

- **`γ > 1/4` gives `Λ_max = O(1)` for EVERY density `ρ`** (`max_ρ ρ(1−ρ) = 1/4`).
- At `ρ = 1/2` the threshold is exactly `γ = 1/4`.

**⚠ Honest scope.** `γ = ρ(1−ρ)` is the Plotkin point, and the bound degrades *discontinuously*: below
it the denominator turns non-positive and the bound is **vacuous**, not weak. General constant-weight
codes at `γ < ρ(1−ρ)` can be exponentially large (Gilbert–Varshamov), so **no coding-theoretic bound
will do better below the threshold** — Singleton gives `2^{n(1−2γ)}`, Elias–Bassalygo similar. The
arithmetic (`N_sp`, the gas, everything in §§10–16) is needed **only for `γ ≤ ρ(1−ρ)`**, and that is
where the corpus's hard regime (`γ → 0`, `γ ≈ 1/log n`) entirely lives. **This does not touch the
KKH strip.** I also cannot rule out that this bound is already known to the corpus — it is a textbook
argument, and its novelty here is only the recognition that a fibre *is* a constant-weight code.

---

# STEP 0 — porting to `w = Θ(n)`: two claims survive, two are REFUTED

Exact full enumeration of all `C(n,m)` subsets, general `w`, at `n=16` (`p=17,97,193`, `w=2..6`,
`m=6,8,10,12`) and `n=32` (`p=97,193`, `w=2,4,8`, `m=6,8`).

## 18.1 The general-`w` stabiliser computation (redone as asked)

The dilation acts as `e_j ↦ c^j e_j`. So `c` stabilises `z` iff `c^j = 1` for every `j` with `e_j ≠ 0`:
```
      Stab(z) = μ_{gcd(n, g)} ,   g := gcd{ j : e_j ≠ 0 }   (g := 0, i.e. gcd = n, when z = 0)
      orbit size = n / gcd(n, g)
```
At `w = 2` this gives only `{1, n/2, n}` — the §7.4 trichotomy. **At `w ≥ 3` there are many more
strata**, one for each `d = 2^i` dividing `n`: the `z` supported on indices divisible by `d`.

## 18.2 ⚠ REFUTED: `z=0` is NOT the unique anomaly once `w ≥ 3`

| n | p | m | w | max by orbit size `{size: max fibre}` | winner |
|---|---|---|---|---|---|
| 16 | 17 | 8 | 2 | `{1: 54, 8: 45, 16: 49}` | `z=0` |
| 16 | 17 | 8 | **3** | `{1: 6, 8: **7**, 16: 5}` | **orbit-size-8 stratum** |
| 16 | 17 | 6 | **3** | `{1: 0, 8: **5**, 16: 4}` | **orbit-size-8 stratum** |
| 16 | 97 | 6 | 3 | `{8: 3, 16: 3}` | tie |
| 32 | 97 | 8 | 4 | `{1: 4, 8: 3, 16: 4, 32: 4}` | tie |

At `w = 3` the intermediate stratum (`z` supported on even indices) **beats both `z=0` and the generic
maximum**. §7.4's "`z=0` is the unique obstruction" was a `w=2` accident. The correct statement is
that the anomalous set is the union of the short-orbit strata indexed by `d | n`, `d > 1`.

## 18.3 CONFIRMED: `Λ₀ = C(n/d₀, m/d₀)` and `Λ₀ = O(1)` at `w = Θ(n)`

Verified at every general-`w` case: `G(0) = Λ₀` exactly whenever `Λ₀` dominates, with
`d₀` = least power of 2 exceeding `w`. E.g. `n=16, w∈{4,5,6}` ⟹ `d₀=8`, `Λ₀ = C(2, m/8)`:
`m=8 → C(2,1) = 2 = G(0)` ✓; `m=12 → 8∤12 → Λ₀ = 0 = G(0)` ✓; `n=32, w=4, m=8` ⟹ `d₀=8`,
`C(4,1) = 4 = G(0)` ✓.

**At `w = γn`, `d₀ ≈ γn`, so `n/d₀ ≈ 1/γ = O(1)` and `Λ₀ ≤ 2^{1/γ} = O(1)`** — exactly as predicted.
Confirmed numerically: `Λ₀ ≤ 4` at every `w ≥ 4` case tested, versus `Λ₀ = 70` at `w=2, n=32, m=16`.
**The `w=2` corner really was degenerate, and everything is better at challenge parameters.**

## 18.4 CONFIRMED: at `w = Θ(n)` the whole landscape is `O(1)`

At `n=16, w ≥ 4` (`γ ≥ 0.25`): `Λ_max ∈ {1,2}` in every case, over three primes. At `n=32, w=8`
(`γ=0.25`): `Λ_max = 1`. This is exactly what §17 predicts and explains — and it is *not* a
fluctuation to be bounded probabilistically, it is forced by the code separation.

---

# STEP 1(1) — ⚠ QUANTIZATION REFUTED (and it fails worst exactly where it was wanted)

The premise was: sporadics come in `μ_n`-orbits of size exactly `n`, so `G(0) − Λ₀ ∈ nℤ` and one never
needs a sharp count. **Both halves are false.**

**The action is not free.** `cM = M` iff `M` is a union of `⟨c⟩ = μ_d` cosets. For such `M`,
`p_j(M) = Σ_a a^j·(d if d|j else 0)`, so `p_1 = … = p_{d−1} = 0` *identically*. Hence:
- `d ≥ d₀` ⟹ `M` is char-0 (counted in `Λ₀`);
- **`2 ≤ d < d₀` ⟹ `M` is sporadic with a nontrivial stabiliser**, orbit size `n/d`, and this
  genuinely occurs.

**Measured counterexamples at `w=2`** (`d₀=4`, so `d=2` half-orbits are possible):

| n | p | m | `G(0)` | `Λ₀` | `(G(0)−Λ₀)/n` | integer? |
|---|---|---|---|---|---|---|
| 32 | 97 | 8 | 1260 | 28 | **38.50** | ✗ |
| 32 | 97 | 12 | 24808 | 56 | **773.50** | ✗ |
| 64 | 257 | 8 | 67224 | 120 | **1048.50** | ✗ |
| 32 | 353 | 12 | 1896 | 56 | **57.50** | ✗ |

4 of 14 cases. And the source is exactly identified: `G_ap − Λ₀` (antipodal-pair unions, `d=2`) is an
exact multiple of `n/2` — `16 = 1·(n/2)`, `80 = 5·(n/2)`, `128 = 4·(n/2)`, `3040 = 95·(n/2)`.

**Worse, the gain vanishes at challenge parameters.** The smallest sporadic orbit has size
`n/d` with `d ≤ d₀/2`, i.e. size `≥ 2n/d₀`. At `w = γn`, `d₀ ≈ γn`, so the quantum is
```
        2n/d₀  ≈  2/γ  =  O(1)
```
**not `n`.** So at `w = Θ(n)` the quantization buys nothing at all: one would still need a sharp
count. The idea works only in the `w = O(1)` corner, and even there only up to half-orbits.

---

## 19. Where this leaves the programme

```
   γ > ρ(1−ρ)   :  Λ_max = O(1),  PROVED unconditionally (§17), constant γ/(γ−ρ(1−ρ)).
                   No arithmetic needed.  Covers all ρ once γ > 1/4.
   γ ≤ ρ(1−ρ)   :  coding theory is vacuous (Plotkin point); the arithmetic residue of
                   §§10–16 is required.  The corpus's hard regime (γ → 0, γ ≈ 1/log n,
                   the KKH strip) lies entirely here.  UNTOUCHED.
```

Corrections to earlier sections forced by this round:
1. §7.4 / §0 "`z=0` is the unique anomalous fibre" — **true only at `w=2`**. At `w ≥ 3` the
   intermediate short-orbit strata can exceed it (§18.2).
2. The quantization premise — **refuted** (§ above), with explicit counterexamples, and it degrades
   to a quantum of `O(1)` at `w = Θ(n)`.
3. §§10–16's `N_sp` apparatus is **not wrong but is confined to `γ ≤ ρ(1−ρ)`**; above the threshold
   §17 supersedes it entirely.

## 20. Coverage for §§17–19

- **Exact.** All fibre counts by exact DP (`w=2`) or exhaustive enumeration of all `C(n,m)` subsets
  (general `w`), with `Σ = C(n,m)` asserted. Johnson bound checked in ~60 applicable cases,
  **0 failures**; it is never tight (typically 1.5–2× the truth).
- General-`w` enumeration reached `n=16` (all `m`, `w ≤ 6`, three primes) and `n=32`
  (`m ≤ 8`, `w ∈ {2,4,8}`). `n=32, m=8, w=8` and beyond were not reached — enumeration is `C(n,m)`.
- The separation lemma and the Plotkin derivation are **proved above**, not measured; the numerics
  only confirm them.
- **Not addressed:** anything at `γ ≤ ρ(1−ρ)`. §17 gives no information there, and I make no claim
  that the coding view helps below the Plotkin point.

---

## CORRECTION (coordinator, post-hoc): the Plotkin threshold IS the Johnson radius

The threshold `gamma > rho(1-rho)` above uses `rho = m/n` (the WEIGHT fraction), not the
code rate. Converting to code parameters with `gamma = 1-delta-rho_rate` and weight
fraction `m/n = 1-delta`:

    1 - delta - rho_rate > delta - delta^2  <=>  (1-delta)^2 > rho_rate
                                            <=>  delta < 1 - sqrt(rho_rate)

which is exactly the Johnson radius. The Plotkin argument therefore does NOT reach beyond
Johnson; it reproduces it. (Unsurprising in hindsight: the classical Johnson list-decoding
bound is itself proved by a packing argument of this shape.)

What the bound does give: `Lambda_max <= (1-delta-rho)/((1-delta)^2-rho)` against the
corpus's existing Lean-proved Johnson bound `(1-delta)/((1-delta)^2-rho)` -- same
denominator, numerator smaller by `rho`. A modest sharpening of the CONSTANT in the region
Johnson already covers, not a new region. (Checked at rho=1/4, delta=0.4: 3.18 vs 5.45.)

The coordinator relayed this as "closes a real region of parameter space outright" before
doing the conversion; that was wrong and is retracted here. The agent had explicitly
flagged the risk ("I can't rule out that this is already known -- it's a textbook
argument").

The finding retains value in a different direction: it shows the fibres are constant-weight
codes with distance >= 2(w+1) and that Plotkin is tight at its threshold, which sets up a
barrier statement -- beyond Johnson the extremal ABSTRACT constant-weight code is
exponentially large while our arithmetic Lambda_max is measured at 1-2, so no argument
using only the distance property can work there. See the follow-up in this note.

---

# §21 — ⚠ CORRECTION: the Plotkin bound IS Johnson, plus a small uniform sharpening

*2026-07-21. The coordinator's conversion is correct. I verified it independently and my §17
framing ("closes `γ > ρ(1−ρ)`") was misleading — that region **is** the Johnson region, already
covered by a Lean-proved corpus bound. What survives is a modest sharpening of the constant.*

## 21.1 The conversion, verified independently

Identification (coherent with the separation lemma): a codeword agreeing with the received word on
`M` has `m = |M| = (1−δ)n`; two such polynomials differ by one of degree `< k = ρ_r n`, and
`deg(f_M − f_{M'}) ≤ m−w−1` forces `w+1 = m−k`, so
```
      ρ_mine := m/n = 1−δ ,        γ_mine := (w+1)/n = (1−δ) − ρ_r .
```
Then, **symbolically exact** (sympy, `simplify(... ) == 0`):
```
      γ_mine − ρ_mine(1−ρ_mine)  ≡  (1−δ)² − ρ_r
```
so the Plotkin condition `γ_mine > ρ_mine(1−ρ_mine)` is **identically** `(1−δ)² > ρ_r`, i.e.
```
      δ < 1 − √ρ_r        — EXACTLY the Johnson radius.
```
Also checked numerically: 200 000 random `(δ, ρ_r)` in the region, **0 mismatches** between
`γ/(γ−ρ(1−ρ))` and `(1−δ−ρ_r)/((1−δ)²−ρ_r)`.

**I agree with the coordinator.** The Plotkin argument does not reach beyond Johnson; it reproduces
it. This is unsurprising in hindsight — the classical Johnson list-decoding bound is proved by a
packing argument of the same shape. **§17's claim to "settle a region" is withdrawn**: the region was
already settled.

## 21.2 The constant: a genuine, uniform sharpening

```
      this note :   Λ_max ≤ (1 − δ − ρ_r) / ((1−δ)² − ρ_r)
      corpus    :   Λ_max ≤ (1 − δ)       / ((1−δ)² − ρ_r)
```
- **Denominators identical** ⟹ the two bounds have **exactly the same domain of validity**
  (`(1−δ)² > ρ_r`). The sharpening is not bought by shrinking the region.
- `corpus − mine = ρ_r/((1−δ)²−ρ_r) > 0` whenever `ρ_r > 0`, so the improvement is **strict and
  uniform on the whole Johnson region**.
- Ratio `mine/corpus = 1 − ρ_r/(1−δ)`. At `ρ_r = 1/4, δ = 1/4`: ratio `2/3`. As `δ → 1−√ρ_r` (the
  edge) both blow up and the ratio tends to `1 − ρ_r/√ρ_r = 1 − √ρ_r`, so the saving persists to the
  edge. At small rate the saving vanishes; at high rate it is substantial.

**Caveat.** I take the corpus bound's numerator `(1−δ)` on the coordinator's statement — I have not
read the Lean source. If the Lean numerator differs, the comparison must be redone; the derivation of
*my* numerator `(1−δ−ρ_r)` is self-contained in §17.1–17.2 and verified in ~60 exact cases.

---

# §22 — THE BARRIER: combinatorics is provably exhausted at Johnson

## 22.1 GV for constant-weight codes, and the exact threshold coincidence

Gilbert–Varshamov (greedy sphere-covering in the Johnson scheme; the ball of radius `2(t−1)` around a
weight-`m` word contains `Σ_{i<t} C(m,i)C(n−m,i)` weight-`m` words):
```
      A(n, 2t, m)  ≥  C(n,m) / Σ_{i=0}^{t−1} C(m,i) C(n−m,i) ,        t = w+1.
```
Asymptotically, with `μ = m/n`, `γ = (w+1)/n`:
```
      R_GV(μ,γ) = H(μ) − max_{0≤ξ≤γ} [ μ·H(ξ/μ) + (1−μ)·H(ξ/(1−μ)) ]
```

**Proposition (proved, not measured).** `R_GV(μ, μ(1−μ)) = 0` exactly.
*Proof.* Take `ξ = μ(1−μ)`. Then `ξ/μ = 1−μ` and `ξ/(1−μ) = μ`, so the bracket is
`μH(1−μ) + (1−μ)H(μ) = μH(μ) + (1−μ)H(μ) = H(μ)`, using `H(1−μ) = H(μ)`. Hence the max is `≥ H(μ)`,
and `R_GV ≤ 0`; since `R_GV ≥ 0` always, it is `0`. ∎

**So the GV threshold and the Plotkin/Johnson threshold COINCIDE EXACTLY.** Confirmed numerically
(`R_GV = 0.00000` at `γ = μ(1−μ)` for `μ = 0.5, 0.4, 0.3`), and strictly positive immediately below:

| `γ / μ(1−μ)` | 1.00 | 0.95 | 0.90 | 0.80 | 0.60 | 0.40 |
|---|---|---|---|---|---|---|
| `R_GV` at `μ=0.5` | 0 | 0.0018 | 0.0072 | 0.0290 | 0.1187 | 0.2781 |
| `R_GV` at `μ=0.4` | 0 | 0.0018 | 0.0072 | 0.0288 | 0.1169 | 0.2723 |
| `R_GV` at `μ=0.3` | 0 | 0.0018 | 0.0071 | 0.0279 | 0.1108 | 0.2541 |

There is **no gap to exploit**: combinatorics is sharp up to Johnson and turns exponential the instant
you pass it.

## 22.2 The barrier, stated

> **Barrier.** Any argument that uses *only* the separation property (i.e. treats a fibre as an
> abstract binary constant-weight code of length `n`, weight `m`, minimum distance `2(w+1)`) can
> prove at best `Λ_max ≤ A(n, 2(w+1), m)`. Strictly below the Johnson radius,
> `A(n,2(w+1),m) ≥ 2^{R_GV·n}` with `R_GV > 0`. Hence **no distance-only argument can establish a
> poly(n) bound on `Λ_max` beyond the Johnson radius.** Any such proof must use the arithmetic
> structure — that our subsets lie in `μ_n` — and not merely that they are far apart.

GV is non-constructive (greedy/probabilistic), but the barrier needs only *existence*, which GV
supplies. I additionally verified it by **explicit construction** (§22.3), so no citation is relied on.

## 22.3 Quantifying the gap — explicit codes vs our fibres

I built abstract codes with the *same* `(n, m, d=2(w+1))` by randomized greedy (a construction, hence a
rigorous lower bound), and compared against the exact arithmetic fibre maximum (full enumeration,
`p` large so `A ≪ 1` and the count is pure arithmetic):

| n | m | w | `d` | region | GV lb | **explicit construction** | **our `Λ_max`** | ratio |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 2 | 6 | below | 15.2 | **66** | **6** | **11.0×** |
| 16 | 10 | 2 | 6 | below | 10.9 | **48** | **4** | 12.0× |
| 16 | 6 | 2 | 6 | below | 10.9 | **45** | **4** | 11.2× |
| 16 | 12 | 2 | 6 | below | 4.1 | 15 | 4 | 3.8× |
| 16 | 8 | 3 | 8 | below | 3.2 | 16 | 6 | 2.7× |
| 16 | 10 | 3 | 8 | ABOVE | 2.6 | 13 | 3 | 4.3× |
| 16 | 8 | 4 | 10 | ABOVE | 1.4 | 4 | 2 | 2.0× |

**At `n=16, m=8, w=2` an abstract constant-weight code with our exact parameters has ≥ 66 codewords
while our arithmetic fibre has 6.** That factor of 11 — already at `n = 16` — *is* the arithmetic
content of the problem: it is precisely what the subgroup structure buys over pure packing.
Asymptotically the same gap is `2^{Θ(n)}` versus (conjecturally) `poly(n)`.

## 22.4 ⚠ What this does NOT establish

- **The barrier is conditional.** It says: *if* `Λ_max` is poly(n) below the Johnson radius, *then*
  no distance-only argument can prove it. I have **not** established that `Λ_max` is poly there —
  that is the open problem, and §§10–16 is where it stands.
- **The `w=2` rows are illustrative, not asymptotic.** At fixed `w`, `γ = (w+1)/n → 0`, so `w=2` sits
  asymptotically *deep* below the threshold, where `Λ_max ≈ max(A, Λ₀)` is **not** `O(1)`. The finite
  `n=16` comparisons show the mechanism; they are not evidence of an asymptotic `O(1)`.
- The greedy constructions are lower bounds on `A(n,d,m)`, not the exact values; the true `A` is at
  least as large, so the gap is at least as wide as tabulated.
- Better constant-weight lower bounds than GV exist in some ranges; I did not survey them, since GV
  plus the explicit constructions already suffice for the barrier.

## §23 — Revised map of the problem

```
   δ < 1 − √ρ_r   (Johnson region)  : Λ_max = O(1).  Already Lean-proved in the corpus;
                                      this note sharpens the CONSTANT uniformly, from
                                      (1−δ)/((1−δ)²−ρ_r)  to  (1−δ−ρ_r)/((1−δ)²−ρ_r).
   δ ≥ 1 − √ρ_r   (beyond Johnson)  : combinatorics is PROVABLY EXHAUSTED (§22) — the GV
                                      threshold coincides exactly with Johnson, and abstract
                                      codes with our parameters are exponentially large.
                                      Any bound here MUST use the mu_n arithmetic.
                                      This is where the corpus's hard regime lives, and where
                                      the §§10–16 residue (N_sp, the gas) is the only route.
```
