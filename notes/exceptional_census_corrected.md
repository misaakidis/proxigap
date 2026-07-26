# The exceptional-prime census, rebuilt on `min_T` — and a correction to my own last claim

*2026-07-26. `keyed_window_measured.md` §8a established that for `RS_{<k}` on `μ_n` the parity
checks are the consecutive run `j = 1..n−k`, so **any** 2-subset `{1,2u}` gives a valid upper bound
on the full-syndrome fibre count. The corpus's hot-prime list — `PROOF_PATH_conj_SA.md` §0, and the
exceptional families that have fed **four retracted patterns** — is built on `Exc(1,2)`. This
rebuilds it on `min_T`. Script: `experiments/exceptional_census_minT.py`.*

---

## 1. The census `[MEASURED, full windows]`

| `n` | `\|W\|` | hot via `{1,2}` | max`/n³` | sum`/n³` | **hot via `min_T`** | **max`/n³`** | **sum`/n³`** | artifact |
|---|---|---|---|---|---|---|---|---|
| 16 | 15 | 2 | 0.1406 | 0.1758 | 2 | 0.1406 | 0.1758 | 0 % |
| 32 | 23 | 9 | 0.1406 | 0.6680 | 8 | 0.0703 | 0.5273 | 11 % |
| 64 | 49 | 17 | 0.2812 | 0.6592 | **8** | **0.0264** | **0.1406** | **53 %** |

`min_T` max in absolute terms: `576, 2304, 6912`.

---

## 2. `[CORRECTION to my own claim of one turn ago]` `p = 7937` is **not** the survivor

I wrote: *"the twist is a discriminator … `p = 7937` is the one that survives it."* **Wrong on the
second half.** Eight primes survive at `n = 64`, and `7937` is not the largest:

| rank | `p` | `min_T` | `Exc(1,2)` |
|---|---|---|---|
| 1 | **15809** | **6 912** | 16 128 |
| 2= | 4993, 5441, 5953, 7489, **7937**, … | 4 608 | 4 608 … **73 728** |

So `p = 7937` — the corpus's headline exceptional prime, clustering ratio `30.8`, the one whose
"worst-case mechanism should be readable there" (`BRAINSTORM` §3.3) — drops from **`16×` the next
largest** to **tied for second**. Its exceptionality was *mostly* a window artifact, and the
corrected maximum is `p = 15809`.

> **This matters for the pattern-hunting.** Four patterns have been retracted in this corpus, and
> several were anchored on `7937`. Any future anomaly search should run on `min_T`.

---

## 3. `[CAVEAT — binding, and it limits what can be read off §1]`

`min_T` is a minimum over `≈ n/4` twists, and **that count grows with `n`**. So:

- **The bound is legitimate at every `n`** — the monotonicity `T ⊆ T' ⟹ Exc_{T'} ≤ Exc_T` is exact,
  and `min_T = 0` means the *full* syndrome has zero excess. **Zero is zero**; those primes are
  genuinely not hot for the code. The "artifact" label is correct for the hot-*designation*.
- **But no growth exponent may be read off the `min_T` series.** `max min_T = 576, 2304, 6912`
  looks like `n^{1.6–2.0}`, i.e. the birthday order `n²` — but the improvement partly reflects the
  growing number of available twists, not a structural fact about the object. **Do not quote
  `max min_T ~ n²`.**
- Equally, `Exc(1,2)` is not "wrong": it is a correct value of a correct statistic, and simply a
  **weaker bound** than `min_T`.

---

## 4. What to do with it

1. **Re-anchor the anomaly search on `min_T`.** `PROOF_PATH` §0's table and the exceptional
   families should be recomputed; `7937`'s special status does not survive.
2. **Quote `min_T` for the bound, `Exc(1,2)` for the structure.** §8b of
   `keyed_window_measured.md`: the twisted window breaks Newton and breaks the fold descent, so the
   structural apparatus (condensate/gas, Formula 11, the tower) must stay on `{1,2}`. The two
   statistics answer different questions and both are needed.
3. **The corrected window sum** `0.176, 0.527, 0.141` is bounded and smaller than the `{1,2}` series
   at every `n` — as it must be.

## 5. Status

| item | tag |
|---|---|
| census rebuilt on `min_T`, full windows `n ≤ 64` | **[MEASURED]** |
| **53 % of `n = 64` hot primes are hot only through the `{1,2}` window** | **[MEASURED]** |
| **`p = 7937` is not the survivor-max; `p = 15809` is** | **[CORRECTION to my previous claim]** |
| no growth exponent may be read off `min_T` (twist count grows with `n`) | **[CAVEAT, binding]** |
| `min_T` for bounds, `Exc(1,2)` for structure | **[DERIV]** |
| re-anchor the anomaly search | **[RECOMMENDED]** |
