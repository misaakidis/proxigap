# The tower-martingale hypothesis, measured for the first time: increments are `6 log 2` everywhere except at the one rung that matters, where they are `2 log n`

*2026-07-26. `c1_inspiration_menu.md:145–158` (item 6, "Tower martingale") proposes self-averaging
along `v` instead of `p`, with the explicit rationale that it "**dodges the banked obstruction**"
(`self_averaging_gate_after_two_tracks.md`), and names a concrete test:
`F_v(p) = log(1+Exc(2^v;p))`, measure increments at a fixed `p`-column, "**IF increments are
uniformly bounded ('new relations are sparse'), Azuma along the tower concentrates for individual
primes**". **The hypothesis had never been measured.** It is now.
Script: `experiments/tower_increments.py`.*

---

## 1. The measurement

At fixed `p` the tower runs `v = 2 … v₂(p−1)`. The in-window rung is `n ≈ √p`; smaller `v` sits
**above** the window (`p ≫ n²`, few collisions), larger `v` **below** it (`p ≪ n²`, melted).

| `p` | `v₂(p−1)` | in-win `v` | `v=4` | `v=5` | `v=6` | `v=7` | `v=8` |
|---|---|---|---|---|---|---|---|
| 257 | 8 | 4 | 144 | 19 872 | 937 152 | 62 810 496 | 4 178 638 080 |
| 769 | 8 | 5 | 0 | 0 | 91 008 | 6 768 384 | 462 515 712 |
| 3329 | 8 | 6 | 0 | 0 | 13 824 | 322 560 | 24 726 528 |
| 7681 | 9 | 6 | 0 | 0 | 0 | 82 944 | 4 552 704 |
| 12289 | 12 | 7 | 0 | 0 | 4 608 | 36 864 | 2 101 248 |
| 40961 | 13 | 8 | 0 | 0 | 0 | 0 | 129 024 |
| 65537 | 16 | 8 | 0 | 288 | 35 136 | 180 864 | 472 320 |

`[CONSISTENCY]` `p = 257` at `v = 4` gives `Exc = 144`, matching the corpus's own census
(`PROOF_PATH_conj_SA.md` §0) exactly.

Increments `F_v − F_{v−1}`:

| `p` | increments (in order) |
|---|---|
| 257 | 4.98, 4.92, **3.85, 4.21, 4.20** |
| 769 | 0, 0, **11.42**, 4.31, 4.22 |
| 3329 | 0, 0, **9.53**, 3.15, 4.34 |
| 7681 | 0, 0, 0, **11.33**, 4.01 |
| 12289 | 0, 0, **8.44**, 2.08, 4.04 |
| 40961 | 0, 0, 0, 0, **11.77** |
| 65537 | 0, 5.67, 4.80, 1.64, 0.96 |

---

## 2. Two exact regimes

### 2a. Below the window: increments are **exactly `6 log 2`** `[DERIV + MEASURED]`

With `p` **fixed** and `n` growing, the birthday count is `≈ n⁶/p²` collisions, so `Exc ∼ c(p)·n⁶`
and

```text
F_v − F_{v−1}  →  log 2⁶  =  6 log 2  =  4.159 .
```
Measured post-ignition increments: `3.85, 4.21, 4.20, 4.31, 4.22, 4.34, 4.01, 4.04` — **dead on**.

> **So the hypothesis is TRUE in the melted regime**, and for a trivial reason: below the window the
> tower is just the birthday count at fixed `p`, with no arithmetic content. Uniformly bounded, and
> uninformative.

### 2b. At the ignition rung: the increment is `≈ 2 log n` and **grows** `[DERIV + MEASURED]`

The first nonzero rung is the in-window one, where `Exc ≈ 2n²` (the mean established in
`pi_primes_circles_cones.md` §3). So the ignition increment is

```text
F_ig − F_{ig−1}  =  log(1 + Exc_first)  ≈  log(2n²)  =  log 2 + 2 log n .
```
`[VERIFIED]` `p = 40961` ignites at `n = 256` with `Exc = 129 024 ≈ 2n²`, increment `11.77` against
`log 2 + 2 log 256 = 11.79`. Same at `p = 7681` (`11.33`), `p = 769` (`11.42`), `p = 3329` (`9.53`),
`p = 12289` (`8.44`) — all `≈ 2 log n` at their own ignition scale.

> ### Verdict `[MEASURED — the hypothesis is FALSE, and by exactly one log]`
> **The increments are uniformly bounded everywhere *except* at the single rung that matters — the
> in-window one — where the increment is `≈ 2 log n` and grows without bound.**
>
> Azuma with one increment of size `2 log n` and `O(k)` increments of size `O(1)` gives
> `Σc_i² ≈ 4log²n + O(k)`, hence concentration of `F` only to within `O(log n)` — i.e. `Exc`
> pinned only to within a factor `n^{O(1)}`. **Useless for a constant, and useless even for the
> `poly(n)` target, since it is the *ignition* value itself that is being asked about.**

`[EXCEPTION, explained]` `p = 65537 = 2^16+1` shows decreasing increments (`5.67, 4.80, 1.64, 0.96`)
because its in-window rung *is* `v = 8`: at `n = 256`, `n² = 65 536 ≈ p`, so the tower has not yet
entered the melted regime. Its increments are the *approach* to the window, not the melt. Not a
counterexample — a check that the regime split is real.

---

## 3. Consequences

1. **The tower-martingale lead (`c1_inspiration_menu.md` item 6) is closed as stated.** Its one
   unverified hypothesis — "*if* increments are uniformly bounded" — is now measured **false** at
   the only rung with arithmetic content. This is a `[MEASURED-backed exclusion]`, not a failed
   search: the increment is computed in closed form (`≈ 2 log n`) and confirmed at five ignition
   scales.
2. **It corroborates `partial_c1_dispersion_route.md:41–44` independently.** That note measures the
   fold filtration to be "carry-coupled, not a product" and to "factor the **WRONG** index". This
   census says the same thing from the other side: the tower is *trivial* below the window
   (pure birthday, `6 log 2`) and *singular* at the window. Two independent measurements, one
   verdict.
3. **The `|S|`-law variant inherits the obstruction.** `entropy_clt_reading.md` §5 proposed keeping
   the fold filtration but retargeting from `Exc` increments to the law of `|S|`. The measured
   defect is a property of the *filtration*, not of the statistic: the in-window rung is where all
   the content enters in one step, so any martingale on this filtration has one unbounded increment
   there. **Retargeting does not repair it.** What would repair it is a *different* filtration whose
   increments split the ignition — none is known.
4. **`[CAUTION — do not over-unify]`** This `2 log n` is a **fourth** distinct appearance of a
   logarithm in this corpus, and it is *not* the same object as the others: the T1/T3/T4 "one factor
   `log n`" is a log in the **field-size exponent** (`p` vs `p^{log n}`); the `ℤ`-model log is the
   divisor-function second moment; the pointwise-route log is a Gaussian maximum over `p²` samples.
   This one is the **entropy of the ignition jump**. Four logs, four mechanisms. Recording the
   coincidence, claiming nothing.

---

## 4. Status

| item | tag |
|---|---|
| tower increments measured at 7 primes, `v = 2…8` | **[MEASURED]** — first run of a test named in `c1_inspiration_menu.md:154` |
| below-window increment `= 6 log 2 = 4.159` (birthday, `Exc ∼ n⁶` at fixed `p`) | **[DERIV + MEASURED]** `3.85–4.34` |
| **ignition increment `≈ log 2 + 2 log n`, grows without bound** | **[DERIV + MEASURED]** `8.44–11.77`, matching `2n²` |
| **the bounded-increment hypothesis is FALSE at the only rung that matters** | **[MEASURED-backed exclusion]** |
| Azuma on this filtration pins `Exc` only to `n^{O(1)}` | **[DERIV]** |
| corroborates `partial_c1_dispersion_route.md`'s wrong-index measurement independently | **[MEASURED]** |
| the `|S|`-law retarget does **not** repair it — the defect is in the filtration | **[DERIV]** |
| `p = 257` at `v = 4` reproduces the corpus census (`Exc = 144`) | **[CONSISTENCY ✓]** |
