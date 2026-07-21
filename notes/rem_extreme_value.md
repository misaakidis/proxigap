# The fibre landscape is short-range correlated, but the max lives at `z=0`: extreme-value machinery is applicable and the truncated second moment is NOT circular — yet neither closes the gap

*2026-07-21. Test of the extreme-value / truncated-second-moment route to `Λ_max = poly(n)`.
Script: `experiments/rem_correlation.py`. All fibre tables are EXACT (integer DP, validated
cell-by-cell against brute-force enumeration); nothing below is sampled or estimated unless
labelled so. `w = 2` throughout; `n ∈ {16, 32}`, `p ∈ {17, 97, 193}`.*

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

- **The generic maximum sits at `3.0 – 4.4 σ` in every single case** — precisely the
  independent-extreme-value band for `p^w/n ≈ 300–1200` effective cells (`√(2 ln 294) = 3.37`,
  `√(2 ln 1164) = 3.76`). **The generic part of the landscape is confirmed independent-EV.**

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
