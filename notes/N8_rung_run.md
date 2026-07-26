# The `N_8` rung, run — `j = 2` of the `(N)` ladder

*2026-07-26. Scope declared in advance at `COORDINATION.md`. Script:
`experiments/c1_N8_block_free.py`. Exact integer arithmetic, full prime windows, no sampling.*

**The object** (`THE_RESIDUE.md` §3, the form (R) was sharpened to):

```text
N_m(z) := #{ M ⊆ μ_n : |M| = m,  M contains no full μ_{d₀}-coset,  (p₁(M), p₂(M)) = z }
```

`w = 2`, so `d₀ = 4` and blocks are the `μ₄`-cosets `{i, i+n/4, i+n/2, i+3n/4}`. `m = 8` is
`j = 2`, the first `4j` rung past the closed `m = 4` case, and the conic method that closed `m = 4`
is recorded as *provably vacuous for every `m ≥ 5`* (`THE_RESIDUE.md:218`).

**Method and its limit.** Full histogram at `n = 16, 32` (`C(32,8) = 10,518,300`). At `n = 64`
the histogram is `C(64,8) = 4.4×10⁹` and out of reach, but `N_m` at a *single* `z` is cheap by
meet-in-the-middle: splitting `μ_n` **by blocks** keeps block-freeness decomposable per half, so
the cost is `Σ_k(|A_k| + |B_{m−k}|) ≈ 3×10⁷` — a sum, not a product. Validated against the
histogram at `n = 16, 32` (agrees on every prime tested). `n = 128` is out of reach by both
routes: MITM there needs `C(64,8)` per half. **So this is three points in `n`, and nothing here
should be read as a growth law.**

---

## 1. `n = 32`, full histogram — the fibre over `0` is one orbit or nothing

Full window, 23 primes, all `10,354,528` block-free 8-subsets each:

| `p` | mean | `max_z N_8` | Poisson-max | `max/pois` | `N_8(0)` | max at `0`? |
|---|---|---|---|---|---|---|
| 1153 | 7.79 | **32** | 24 | 1.33 | **32** | yes |
| 1217 | 6.99 | **32** | 23 | 1.39 | **32** | yes |
| 1249 | 6.64 | **32** | 22 | 1.46 | **32** | yes |
| 1409 | 5.22 | **32** | 20 | 1.60 | **32** | yes |
| 1601 | 4.04 | 18 | 17 | 1.06 | 0 | no |
| 2113 | 2.32 | **32** | 13 | 2.46 | **32** | yes |
| 2689 | 1.43 | **32** | 11 | 2.91 | **32** | yes |
| 3457 | 0.87 | **32** | 9 | 3.56 | **32** | yes |
| 4001 | 0.65 | **32** | 8 | 4.00 | **32** | yes |
| *(the other 14)* | — | 9–25 | 9–16 | 1.00–1.56 | **0** | no |

> **`N_8(0) ∈ {0, 32} = {0, n}`, at every one of the 23 primes.** The fibre over the degenerate
> syndrome is either empty or **exactly one free dilation orbit**. It is nonempty at 8 of 23
> primes, and whenever it is nonempty it is the global maximum.

Everything else is bulk: `max_z` tracks the Poisson maximum to within a factor `1.0–1.6`. So

```text
    max_z N_8(z)  =  max( n·[orbit present] ,  Poisson-max(mean) ) .
```

At `n = 16` there is no orbit at all — `N_8(0) = 0` at all 15 primes, and `max_z N_8 ≤ 4`, never
at `z = 0`, never above `1.33×` the Poisson max.

---

## 2. `n = 64` at `z = 0`, full window — two things break

49 primes, exact. `N_8(0)/n`:

| `N_8(0)/n` | 0 | 1 | 2 | 3 | 4 | **4.5** | 5 | **23.5** |
|---|---|---|---|---|---|---|---|---|
| primes | 13 | 19 | 7 | 4 | 2 | **1** | 2 | **1** |

### 2.1 The orbit counts are not integers — short orbits confirmed at `m = 8`

`p = 4993` gives `N_8(0) = 288 = 4.5n` and `p = 7937` gives `1504 = 23.5n`. **Half-integers.** So
the fibre is *not* a union of free `μ_n`-orbits: some sporadic orbits have nontrivial dilation
stabiliser and are short.

This independently reproduces `THE_RESIDUE.md`'s **CORRECTION (2026-07-21)** — *"sporadic orbits
can have nontrivial dilation stabiliser (orders 2, 4, 8 observed), so orbits are short.
Counterexample `n=64, m=6, p=193`: `(G−Λ₀)/n = 33.5`, not an integer"* — at a different `m`, a
different prime, and a different route. **The relation `G(0) = Λ₀ + n·N_sp` fails at `m = 8` as
well**, so any argument still assuming complete orbits at `m ≥ 6` is not repaired by moving to
`m = 8`.

### 2.2 `p = 7937` is exceptional here too — and this is a *different statistic*

`N_8(0) = 1504` at `p = 7937`, against a counting mean of `70.1` — **21.4×** — and against `5n` at
the next-largest prime, a **4.7×** lead over the runner-up.

`7937` is the same prime that maximises `Exc/n³` (`0.281`, the global maximum over all `n ≤ 256`),
maximises `T` (`18`, a `4–6×` outlier), and carries the highest clustering ratio observed anywhere
(`30.8`). **Those are all `m = 3` statistics. `N_8(0)` is `m = 8`, a different fibre of a different
map, and `7937` leads it by `4.7×` as well.**

That matters because the corpus has twice had to retract an "exceptional prime" pattern as an
artifact — the Fermat maximisers were a `1/p²` bias, and half the `n=64` hot primes were window
artifacts. A lead that survives changing `m` from 3 to 8 is not that kind of artifact: the bias
arguments are about the window and the density, and both `m = 3` and `m = 8` share the window
while having entirely different densities (`mean = 0.65–7.8` at `m=8, n=32` versus `Exc/n³ ≈ 0.03`
at `m=3`). `[MEASURED — one prime, two statistics; not a mechanism]`

---

## 3. What this says about the `(N)` ladder

**The good news is structural.** At `m = 8` the maximum is not spread over the fibre space — it
sits at one syndrome, `z = 0`, and it is an orbit. That is the same shape as `m = 4`, where the
gas at `z = 0` is `n·N_sp` and `N_sp` is closed in the form `(T−6)/24` for an explicit conic. So
the ladder does not change character between `j = 1` and `j = 2`; what changes is that the orbits
stop being free.

**The bad news is that the closure method does not transfer, and now for a second reason.** The
conic route was already recorded as vacuous for `m ≥ 5`. Short orbits add an independent
obstruction: at `m = 4` one counts *orbits* and multiplies by `n`, and at `m = 8` that step is
simply false.

**What is not established.** Three points in `n` (`sup_p N_8(0)/n = 0, 1, 23.5`; second-largest
`0, 1, 5`) is not a growth law, and I will not fit one. `max_z N_8(z)` at `n = 64` was not
computed — only `N_8(0)`. Since `N_8(0) = 1504` at `p = 7937` while the Poisson-max of the bulk
there is `≈116`, the maximum at that prime is at `z = 0` with near-certainty, but that is an
inference, not a measurement.

---

## 4. Status

| claim | tag |
|---|---|
| `N_8(0) ∈ {0, n}` at every prime, `n = 32` | **[MEASURED]** full window, 23/23 |
| when nonempty, `N_8(0)` is the global max; else `max_z` tracks Poisson-max to `1.0–1.6×` | **[MEASURED]** `n = 32` full histogram |
| `N_8(0) = 0` at all 15 primes, `n = 16` | **[MEASURED]** |
| **`N_8(0)/n` is not always an integer** — `4.5` at `p=4993`, `23.5` at `p=7937`, `n=64` | **[MEASURED]** full window, 49 primes |
| ⟹ `G(0) = Λ₀ + n·N_sp` fails at `m = 8`, as it does at `m = 6` | **[MEASURED]** — independent reproduction |
| `p = 7937` leads `N_8(0)` by `4.7×` over the runner-up and `21.4×` over the mean | **[MEASURED]** |
| ⟹ `7937`'s exceptionality survives changing `m` from 3 to 8 | **[MEASURED]** — two statistics, one prime; **not** a mechanism |
| a growth law for `sup_p N_8(0)` | **[NOT ESTABLISHED]** — three points, and `n=128` is out of reach by both routes |
| `max_z N_8(z)` at `n = 64` | **[NOT COMPUTED]** — only `z = 0` |
| MITM agrees with the full histogram wherever both run | **[VERIFIED]** `n = 16, 32`, `m = 4, 8, 12` |

**The control.** `m = 4` reproduces `N_4(0) = 0` at every prime in and below the window at
`n = 16, 32`, i.e. `N_sp = 0`, which is what the banked `N_sp ≈ Poisson(ρ)`, `ρ = n³/24p²` predicts
(`ρ ≤ 0.15` throughout). So the `m=4` bound `(n−3)/12` is **consistent but vacuous in this range** —
it bites at small `p`, and the window starts at `p > n²`. Worth stating because it means the `m=4`
closure gives no purchase on the window the conjecture is about.
