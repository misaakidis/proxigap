# The comb experiment suite — E1–E4

**Status: instrument report.** Runs §3 of `notes/twist_phase_breaking_combs.md`. Counting
law active: lens on family B, no route claim, no interpretation beyond the tables. No
`corpus/`, `ROUTES` or `DEEP` edits — R222 adjudicates.

```bash
cd experiments && python3 comb_suite.py > comb_suite_out.txt    # ~3 s; writes comb_suite_manifest.json
```

`comb_suite_manifest.json` tags every statistic `exact | lift_dependent | sampled`.
Combs are the indicators of `mu_d < mu_n`; in index space over `Z/n` the comb `C_d` is the
set of multiples of `n/d`, of size `d`. The pair classifier is the R159 port validated
earlier (168 block / 4520 sporadic at n=16, t=6, q=2, p=97).

## E1 — proved first, then verified at scale

* **(a) Fourier.** `DFT(C_d)(r) = Σ_k e^{−2πi rk/d} = d` if `d | r` else 0, so
  `DFT(C_d) = d·C_{n/d}`: comb ↦ comb with `d ↦ n/d`, self-dual exactly at `d² = n`.
  **91/91** across n = 8…1024 and 12, 24, 36, 40, all divisors. Self-dual combs found at
  (16,4), (64,8), (256,16), (1024,32), (36,6).
* **(b) Dilation.** A unit `u` permutes the multiples of `n/d`, so `u·C_d = C_d` for **every**
  unit and **every** `d` — every comb is gauge-invariant, not just some. **10 556/10 556**
  (comb, unit) pairs.
* **(c) Fold ladder.** Squaring is `x ↦ 2x` in index space: multiples of `n/d` → multiples of
  `2n/d`, i.e. `mu_d → mu_{d/2}` for even `d`; for **odd `d`** 2 is invertible mod `d`, so the
  map permutes `mu_d` and the image is `mu_d` itself. **91/91**, odd-`d` cases included via
  the non-2-power `n`.

## E2 — the uncertainty landscape

Convention stated in the output: (i) and (ii) use the complex DFT, where Donoho–Stark gives
the `≥ n` bound; (iii) uses the `F_p` syndrome over **all n rows** as commissioned, where the
bound is a characteristic-zero theorem and need not hold — a product below `n` there is a
measurement, not an error.

* **(i) Calibration gate green:** `|supp f|·|supp f̂| = n` exactly for **91/91** combs
  (n = 8…256, all d).
* **(ii) Perturbations** at n = 64, every single-site change, product/n:

  | perturbation | count | min | median | max | still at the floor |
  |---|---|---|---|---|---|
  | move | 152 | 1.00 | **8.00** | 32.00 | 5.3% |
  | add | 321 | 1.00 | **5.00** | 33.00 | 0.3% |
  | remove | 126 | 1.00 | **63.00** | 63.00 | 1.6% |

  Saturation is fragile: one moved tooth costs a factor ~8, one removed tooth a factor ~63.

* **(iii) THE DICHOTOMY — sporadic differences are NOT at the saturation floor, but they sit
  systematically BELOW the matched null.**

  | cell | sporadic product/n (min / mean / max) | at floor | matched null (min / mean / max) | block control |
  |---|---|---|---|---|
  | n=16 t=6 p=97 | 3.50 / **6.65** / 8.12 | **0 / 264** | 3.75 / **8.66** / 11.25 | 1.00 / 1.33 / 1.50 |
  | n=16 t=8 p=97 | 3.50 / **6.90** / 11.38 | **0 / 288** | 3.00 / **9.00** / 13.12 | — |

  Read neutrally: no sporadic difference achieves the floor, so the sector is not
  comb-like; but its mean product is ~23% below the matched null at both cells, a
  displacement in the direction of the floor. The **block control sits at 1.00–1.50**, i.e.
  essentially at the floor — as periodic vectors must, being comb-like by construction — which
  is the gate confirming the measurement is oriented correctly. My pre-registered prediction
  ("near the null") is right on the coarse dichotomy and misses the systematic downward
  displacement.

## E3 — the two-observer budget split

The comb `C_d` has `d` nonzero positions and `n/d` nonzero spectral rows. Uniform probing
without replacement first hits a support of size `k` after `(n+1)/(k+1)` draws in
expectation, so the positional observer pays `(n+1)/(d+1) ≈ n/d` and the spectral observer
`(n+1)/(n/d+1) ≈ d`. Measured at n = 64 with a 400-trial simulation as cross-check (table in
the output): the two budgets **cross exactly at d = 8 = √64, the self-dual comb**, and the
equal-budget claim the fixed-point property implies holds **there and only there**. Away from
the self-dual point the budgets are reciprocal, their product ≈ n.

## E4 — gauge orbits: the fixed points are strictly larger than the combs

Structural answer first: the unit action partitions `Z/n` into **shells**
`{x : gcd(x,n) = e}`, one per divisor, each a single orbit. A **set** is dilation-invariant
iff it is a **union of shells** — `2^{#divisors}` of them — while the combs are the
**downward-closed** unions only (`#divisors + 1`). Measured exhaustively over all subsets:

| n | shells | size-1 orbits measured | predicted `2^{#shells}` | of which combs |
|---|---|---|---|---|
| 8 | 4 | **16** | 16 ✓ | 4 |
| 16 | 5 | **32** | 32 ✓ | 5 |

So **the size-1 orbits are NOT exactly the combs** — they are the unions of exact-order
shells, a strictly larger family (16 vs 4, 32 vs 5), and every comb is among them. The full
orbit-size spectrum over all `2^n` subsets is in the output, as are the orbit sizes of block
and sporadic difference supports at (16, 6, 2, 97).

## Summary for R222

* **E1:** all three statements proved and verified (91/91, 10 556/10 556, 91/91).
* **E2 verdict:** sporadic differences are **not** at the saturation floor (0 of 552 across
  both cells) but lie **~23% below the matched null**; blocks are at the floor.
* **E3:** budgets are `(n+1)/(d+1)` and `(n+1)/(n/d+1)`; equal exactly at the self-dual comb.
* **E4 answer:** size-1 orbits are the unions of shells — **strictly larger than the combs**.

Scope: n ≤ 1024 for E1, n = 64 for E2(ii)/E3, the two validated n = 16 cells for E2(iii) and
E4's tagged differences, exhaustive subset enumeration only at n = 8 and 16. Products in
E2(iii) use the `F_p` syndrome support, an exact integer count; the E2(ii) medians use the
complex DFT with a `1e-9` support tolerance.
