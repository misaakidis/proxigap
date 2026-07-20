# Reconciling `R[ζ] ≤ annealed` with `#classes ~ n^{0.6}` — no tension

*2026-07-20. My norm-framing measurements (`a4acf0a`) stop at `n=64`; `b9cc5c6`'s
class-count test starts at `n=256`. Bridged with an independent codepath:
`experiments/excess_bridge.py` (`R_3` = Σ counts² over the 2-D histogram of ordered
triples `(Σa, Σa²)`; `O(n³)`, no bucketing).*

## Cross-validation first

`b9cc5c6` reports the excess collapses to `#classes` under a group of order `72n`.
Computing `excess/72n` from a completely different codepath:

| n | p | excess | `excess/72n` | their `#classes` |
|--:|--:|--:|--:|--:|
| 64 | 4289 | 0 | 0.00 | — (excess 0) |
| 64 | 4481 | 4608 | 1.00 | 1 |
| 128 | 16001 | 23040 | 2.50 | 3 |
| 128 | 15233 | 50688 | 5.50 | 6 |
| 256 | 64513 | 73728 | 4.00 | 4 |
| 256 | 67073 | 55296 | 3.00 | 3 |

Agreement throughout (the sub-integer values are the stabiliser effect they note:
classes with repeated entries have size `< 72n`). Two independent codepaths, one
object.

## The reconciliation

| n | p | `R_3/D_3` | `excess/n³` |
|--:|--:|--:|--:|
| 64 | 4481 | 1.00300 | 0.0176 |
| 128 | 16001 | 1.00185 | 0.0110 |
| 128 | 15233 | 1.00408 | 0.0242 |
| 256 | 64513 | 1.00074 | 0.0044 |
| 256 | 67073 | 1.00055 | 0.0033 |

Target E needs `R_3 ≤ C·D_3`, i.e. **`excess = O(n³)`**. Measured, `excess/n³` is not
merely bounded — it is **decaying** (`0.024 → 0.003` from `n=128` to `n=256`), and
`R_3/D_3 → 1` from above.

This is exactly what `b9cc5c6` predicts: `excess ≈ 72n·#classes` with
`#classes ~ n^{0.6}` gives `excess ~ n^{1.6}`, hence `excess/n³ ~ 72/n^{1.4} → 0`
(at `n=256`: `72/256^{1.4} = 0.035`, same order as measured once the class-count
constant is folded in).

**So the two results agree, and neither threatens Target E:**

- my `R[ζ]/annealed ≤ 0.806` (n ≤ 64) and
- their `#classes ~ n^{0.6}` (n ≤ 512)

are the same statement in two normalisations — mine against the annealed mean,
theirs against the group order `72n`. Both say the accident count sits far below
what Target E permits, with the margin **widening** in `n`.

## Margins

- Against the true requirement `excess = O(n³)`: margin `n^{1.4}`.
- Against `b9cc5c6`'s conservative reading `excess = O(n²)` (i.e. `#classes = O(n)`):
  margin `n^{0.4}` — their stated figure.

Either way "not `O(1)`" is not a problem: **`#classes` may grow linearly and Target E
still holds.** The measured `~n^{0.6}` is comfortably sublinear.

## Honest caveats

- The `0.6` exponent is soft: at `n=128` the two primes give 3 and 6 classes (2×
  spread), so the fit carries real `p`-sporadicity. But the *conclusion* is robust to
  the exponent — anything below linear suffices.
- `excess/n³` decay is measured over `n = 64…256`, three doublings, with two primes
  per `n`.
- None of this proves Target E; it establishes that the two independent lines of
  evidence are consistent and that the measured margin is large and growing.
