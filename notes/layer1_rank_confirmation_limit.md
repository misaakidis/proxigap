# The moment table cannot confirm rank beyond `k ≈ 4` — and why

*2026-07-20. `layer1_ik_sheaf_invariants.md`'s ledger carries "rank derived `= k`
(`i<k`); confirmed `k=2,3`; **open for `k ≥ 4`**", with the `(1,4)` row flagged
inconsistent across two primes. Attacking that with the normalised machinery of
`layer1_ik_moments_recheck.md` resolves the inconsistency but **not** the rank —
and the reason is structural, not a sampling accident.*
`experiments/layer1_ik_moments_normalized.py` (`… rank`).

---

## 1. Exact targets, by direct count

Not simulated and not taken from the note. Rains/Gessel:
`E_{U(N)}|Tr U|^{2m} = #{σ ∈ S_m : LIS(σ) ≤ N}`, brute-forced over `S_m`:

| `m` \ `N` | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 3 | **5** | 6 | 6 | 6 | 6 |
| 4 | 14 | **23** | 24 | 24 | 24 |
| 5 | 42 | 103 | **119** | 120 | 120 |
| 6 | 132 | 513 | 694 | **719** | 720 |

(Haar simulation agrees: `5.01 / 22.87 / 119.59`.)

## 2. The structural limit `[THM-shaped, exact]`

Separating rank `N` from `N+1` requires the moment `m = N+1`, where the gap is:

| separation | moment | values | **gap** |
|---|---|---|---|
| 2 vs 3 | `m₆` | 5 vs 6 | **20 %** |
| 3 vs 4 | `m₈` | 23 vs 24 | **4.35 %** |
| 4 vs 5 | `m₁₀` | 119 vs 120 | **0.84 %** |
| 5 vs 6 | `m₁₂` | 719 vs 720 | **0.14 %** |

The gap collapses by `≈ 5×` per rank step. Sampling error on these ratios scales
as `p^{-1/2}`, so **the prime needed to separate rank `N` from `N+1` grows by
`≈ 25×` per step.** That is the whole story: the method is easy at `r = 2`,
workable at `r = 3`, marginal at `r = 4`, and hopeless from `r = 5`.

## 3. Measurements `[MEASURED]`

Scale-invariant `m₁₀/m₂⁵` (normalised per `layer1_ik_moments_recheck.md` §3),
bootstrap 95 % CIs:

| `(i,k)` | `p = 8089` | `p = 12277` | `p = 16381` | exact target |
|---|---|---|---|---|
| `(1,2)` calib | 42.4 [40,46] | 41.5 [39,44] | **41.5 [39,44]** | **42** (rank 2) ✓ |
| `(1,3)` calib | 103.4 [88,119] | 101.0 [92,112] | **100.9 [92,110]** | **103** (rank 3) ✓ |
| `(1,4)` | 116.0 [93,143] | 111.4 [96,128] | **105.7 [91,120]** | 103 (r3) / **119** (r4) |
| `(1,5)` | 127.3 [101,158] | 106.2 [88,122] | **101.0 [89,114]** | 103 (r3) / 120 (r5) |

**Both calibrations land on their exact targets**, so the machinery is sound.

**`(1,4)` and `(1,5)` are unresolved.** Every CI spans both hypotheses. The
note's `(1,4)` "inconsistency" (`m₈ = 27.6 / 21.1` at two primes) is explained —
it was undersampling, and the values settle to `≈ 22–24` — but settling is not
resolving: `22.4` at `p = 16381` sits between the two targets `23` and `24`,
whose separation is `4.35 %` against a CI half-width of `≈ 13 %`.

## 4. What would be needed — **SUPERSEDED, see `layer1_rank_k4_settled.md`**

> The remedy named below is **wrong**. Binning `w(a)` by `a^k` makes the `t`-sum
> a DFT, so the whole trace vector costs `O(p log p)`, not `O(p²)` — and
> `experiments/ik_monodromy_23.py` (parallel track) already did this. With the
> FFT kernel `(1,4)` is settled at `p = 65537 … 700001`; see the new note. The
> `k ≥ 5` limit in §2 stands.

For `(1,4)`, the useful comparison is `m₁₀`: `103` (rank 3) vs `119` (rank 4), a
`15.5 %` gap against the current `±13.7 %`. Roughly `3×` tighter, so `≈ 9×` the
prime: **`p ≈ 1.5 × 10⁵`**. That is reachable only with a roots-of-unity lookup
table — the current cost is dominated by `p²` calls to `exp`, not by the matmul.

For `(1,5)`, the rank-5-vs-4 distinction is `0.84 %` and is **not reachable**;
only the much weaker rank-5-vs-3 question could be posed.

## 5. Consequence for the ledger

> ~~The ledger row … should read: `k=4` is confirmable but needs `p ≈ 10⁵` and a
> faster kernel; **`k ≥ 5` is not confirmable by moments at any feasible `p`.**~~
> **Updated:** `k = 4` is now **confirmed** (`layer1_rank_k4_settled.md`). The
> `k ≥ 5` half stands.

This matters because rank `= k` *is* already a theorem (Thm 2(3), Laumon/Katz).
The empirical row was only ever a check on the theorem, and the right conclusion
is that the check saturates — not that anything is wrong.

## 6. Not established

- **No evidence here against rank `= k` at `k = 4, 5`.** The data are consistent
  with it; they are also consistent with rank 3. Unresolved means unresolved.
- The moments measure **monodromy**, not rank (`52c28ad`). So a low `(1,4)` value
  could equally mean rank 4 with `G_geom ⊊ SL₄`. This measurement cannot
  separate those two readings, and I am not claiming it can — which is the same
  confound that produced the `(2,3)` error.
- CIs bootstrap the `t`-sample as iid; it is not. Indicative only.
- The `(3,4)`, `p = 2017` anomaly (`m₂ = 1.121`) reproduces exactly — it is
  deterministic, not noise — and remains unexplained.
