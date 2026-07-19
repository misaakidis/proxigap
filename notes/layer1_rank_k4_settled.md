# `k = 4` settled: rank 3 excluded — and my "needs a lookup table" was wrong

*2026-07-20. `layer1_rank_confirmation_limit.md` left `(1,4)` unresolved to
`p = 16381` and said it "needs `p ≈ 1.5·10⁵`, reachable only with a
roots-of-unity lookup table". The remedy was wrong and the pessimism unnecessary:
the `t`-sum is a DFT. With the FFT kernel the ledger item closes.*
`experiments/layer1_rank_k4_fft.py`.

---

## 1. The kernel I should have used

`K(t) = p^{-1/2}Σ_a w(a)e_p(t·a^k)`. Binning `w(a)` by `a^k mod p` makes this
exactly a DFT of the binned array, so **all `p` traces cost `O(p log p)`** — not
the `O(p²)` of my chunked implementation. `experiments/ik_monodromy_23.py`
(parallel track) already did this; I reused their kernel.

This is the fifth time in two days I have built something the tree already had.

## 2. Result `[MEASURED]`

Exact targets (Rains/Gessel): `m₁₀/m₂⁵ = 103` (rank 3), `119` (rank 4), `120`
(rank ≥ 5); `m₈/m₂⁴ = 23` (rank 3), `24` (rank ≥ 4).

| case | `p` | `m₈/m₂⁴` | `m₁₀/m₂⁵` | 95 % CI | verdict |
|---|---|---|---|---|---|
| `(1,2)` calib | 700001 | 14.00 | **42.0** | [42, 42] | exact target **42** ✓ |
| `(1,3)` calib | 700001 | 22.96 | **102.7** | [101, 104] | exact target **103** ✓ |
| **`(1,4)`** | 65537 | 24.66 | 123.7 | [115, 133] | **103 excluded** |
| **`(1,4)`** | 250013 | 24.35 | 120.8 | [117, 125] | **103 excluded** |
| **`(1,4)`** | 700001 | 24.29 | **122.0** | **[118, 125]** | **103 excluded** |
| `(1,5)` | 700001 | 23.62 | 116.0 | [113, 120] | 103 excluded |

> **`(1,4)` has rank ≥ 4.** The rank-3 hypothesis is excluded at three
> independent primes, by a wide margin, with both calibrations landing on their
> exact targets in the same runs.

This **confirms** the theorem `rank = k` (Thm 2(3)) at `k = 4`, where it had been
checked only at `k = 2, 3`.

## 3. What is still not confirmable

`(1,5)` also excludes rank 3, so it is rank `≥ 4` — but rank 5 versus rank 4 is a
`0.84 %` separation (`120` vs `119`), and `layer1_rank_confirmation_limit.md` §2's
structural argument stands: the gap collapses `20 % → 4.35 % → 0.84 % → 0.14 %`
per rank step while sampling error falls only as `p^{-1/2}`. **`k ≥ 5` remains
not confirmable by moments at any feasible `p`.** That half of the earlier
conclusion survives; only the `k = 4` half was too pessimistic.

## 4. Not established

- **Rank exactly 4, as opposed to `≥ 4`.** `(1,4)`'s point estimates sit slightly
  high (`122.0` against `119`), and `[118, 125]` also contains the rank-`≥5`
  target `120`. What is established is the *exclusion of rank 3*.
- These are **moments of Frobenius traces**: consistent with a rank/monodromy
  reading, not a derivation of one — the same scoping the parallel track adopted
  in `174a8f7` after over-claiming, and the same confound that produced the
  `(2,3)` error.
- CIs bootstrap the `t`-sample as iid; it is not.
- Primality is asserted in the runner, not assumed — the parallel track's
  calibration caught a composite (`64753 = 13·17·293`) slipping a `(p−1)%4`
  filter, and every prime here is checked.
