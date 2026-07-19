# The `(2,3)` "big monodromy fails" reading does not survive more primes

*2026-07-20. `layer1_ik_sheaf_invariants.md` reads the `(i,k) = (2,3)` moment row
as evidence that `G_geom ⊊ SL₃`, i.e. that the A₂-analogue fails off `i = 1` —
flagged there as "not established, but the natural reading", and noted as pointing
opposite to what the `r = 2` programme needs. It rests on two primes and on raw
(unnormalised) moments. Both are the problem.*
`experiments/layer1_ik_moments_normalized.py`.

---

## 1. The claim under test

> `(2,3)`: rank is 3, but `m₆ = 4.98 / 4.79` — the `SU(2)` value, *below* the
> `SU(3)` value 6, and *decreasing* in `p`.

## 2. Targets, verified independently

Not taken from the note. `E|tr|^{2m}` on Haar-random `SU(r)`, 400k samples:

| `r` | `E|tr|²` | `E|tr|⁴` | `E|tr|⁶` | `E|tr|⁸` |
|---|---|---|---|---|---|
| 2 | 1.000 | 1.997 | **4.987** | **13.947** |
| 3 | 1.000 | 1.998 | **5.986** | **22.913** |
| 4 | 0.998 | 1.995 | 5.980 | 23.832 |

matching the note's `5 / 6` and `14 / 23 / 24`.

## 3. The normalisation, and why it is not question-begging

The `(2,3)` row has `m₂ = 0.934`, while `(1,3)` — the row read as `SL₃` — has
`m₂ = 0.997`. If the measured trace is a scaled copy of the true one, *every*
moment is depressed and the rows are not comparable raw.

The test that settles whether to normalise **does not depend on the rank**:
`E|K|⁴/(E|K|²)² = 2` for every `SU(r)`, `r ≥ 2`. Raw `m₄ = 1.759` at `(2,3)`
fails it; `m₄/m₂² = 2.016` passes. Across every `(2,3)` prime measured the ratio
is `2.016, 1.960, 2.050, 2.024, 1.964` — flat at 2. So the ratios are the
quantity to read, and that conclusion is reached without knowing the rank.

## 4. What more primes show `[MEASURED]`

**Raw `m₆` at `(2,3)`** — the note had only the first two rows:

| `p` | 1009 | 2017 | **4093** | **8089** | **12277** |
|---|---|---|---|---|---|
| `m₆` | 4.982 | 4.792 | **5.895** | **6.497** | **6.065** |
| `m₂` | 0.934 | 0.954 | 0.968 | 1.022 | 1.018 |

**The "decreasing in `p`" was two points.** From `p = 4093` the raw `m₆` is `≈ 6`,
not `≈ 5`. And `m₂ → 1`, so the deficit that depressed the small primes is a
vanishing finite-`p` effect, exactly as the note's own `2/√p` remark implies.

Scale-invariant, with bootstrap 95% CIs:

| case | `p` | `m₆/m₂³` | 95% CI | reading |
|---|---|---|---|---|
| `(1,2)` calib | 8089 | 5.008 | [4.85, 5.18] | `SU(2)` ✓ excludes 6 |
| `(1,3)` calib | 8089 | 5.989 | [5.69, 6.27] | `SU(3)` ✓ excludes 5 |
| **`(2,3)`** | 4093 | 6.499 | [6.07, 6.91] | excludes 5 |
| **`(2,3)`** | 8089 | 6.088 | [5.81, 6.35] | excludes 5 |
| **`(2,3)`** | 12277 | 5.752 | [5.53, 5.98] | excludes 5 |

Both calibrations behave (and note `m₂ ≈ 1.000` there, so normalising is a no-op
where it should be — it bites only where the deficit is real).

## 5. Conclusion

> **The evidence for `G_geom ⊊ SL₃` at `(2,3)` is gone.** Every prime from 4093
> up gives `m₆` near 6 and a CI excluding the `SU(2)` value 5.

This reverses the direction of the note's reading: `(2,3)` is *consistent* with
big monodromy, which is what the `r = 2` programme wants, not against it.

## 6. Not established

- **That `G_geom = SL₃` at `(2,3)`.** The scale-invariant `m₆` bounces `5.52,
  6.50, 6.09, 5.75` across primes, and the largest-`p` CI `[5.53, 5.98]`
  marginally *excludes* 6 as well. What is refuted is the `SU(2)` reading; a
  proper subgroup other than `SU(2)` is not excluded by this.
- **The CIs assume independence across `t`.** Bootstrapping the trace sample
  treats the `p` values of `K(t)` as iid; they are not. Treat the intervals as
  indicative, not as tests.
- `(3,4)` remains unresolved: `m₆/m₂³ = 6.11, 6.03, 5.61` at `p = 1009, 2017,
  4093`, consistent with `r ≥ 3` but not sharp. Its `p = 2017` row has
  `m₂ = 1.121`, an outlier I have not explained.
## 7. What this actually unblocks — corrected

My first write-up closed by saying this "does not touch the binding obstruction,
`C₀ = k²` not being absolute". **That was stale when written.** `fc8d388`
(01:45, thirteen minutes earlier) had already *retracted* that obstruction: the
assembler's `16^κ(2κ)!` absorbs `k^{2κ}` wherever (V) has content, since
`κ > w ≥ k`. I cited a retracted claim because I read `2a3ea8c` and not the
commit that superseded it — the third time in two days I have acted on a
document without checking whether the tree moved past it.

With `C₀` retracted, `layer1_ik_sheaf_invariants.md` states the blocker for
`(i,k) ≠ (1,2)` is **solely** the `H²_c = 0` package — irreducibility,
`G_geom ⊇ SL_r`, distinctness, determinant — *"with `(2,3)`'s `m₆ ≈ 5` pointing
against big monodromy"*. That clause is exactly what §5 refutes.

So the correct reading is stronger than I first gave: this does not merely
reopen a side route. It removes the only piece of **negative evidence** against
the sole remaining blocker. The four inputs stay unproved — that is unchanged —
but nothing now points against them. Corrected in place at four locations in
`layer1_ik_sheaf_invariants.md` (§2 reading, §2b closing line, ledger row,
final conclusion).
