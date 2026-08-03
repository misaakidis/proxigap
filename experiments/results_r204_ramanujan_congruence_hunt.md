# Task #204 -- the Ramanujan congruence hunt

Test whether the banked census count sequences (fibre/sporadic/critical-pair/type counts,
committed across `experiments/results_*.json`) show Ramanujan-style congruences (the
`p(5n+4) = 0 mod 5` shape), with the mandatory pre-registered null model (R134's standing
instrument).

## Headline: CLEAN NEGATIVE

**Zero congruences survive look-elsewhere correction.** 33 count sequences were assembled
(6 to 16 terms each) from six committed result families; a battery of 498 tests, fixed by
rule before any sequence was inspected, found 162 raw "constant mod m" hits; 149 of those
are fully explained by already-known combinatorial structure (block/crystal-term formulas,
AGL order, orbit sizes); the remaining 13 unexplained hits all fail Bonferroni correction
(best surviving p_corrected = 0.374, far above any reasonable threshold). No sequence shows
a congruence beyond what its own known symmetry structure already predicts.

## The battery, fixed before looking

- **Moduli**: `m in {2, 3, 5, 7, 11, 13}` (given).
- **Test A (global invariant)**: for every sequence and every `m`, is the whole sequence
  `mod m` constant? 1 test per (sequence, m).
- **Test B (arithmetic-progression / "p(5n+4)" shape)**: for sequences indexed by a genuine
  bounded integer parameter (q-sweeps, l-sweeps -- not p-sweeps or mixed-cell rank, where a
  "mod s" reading of the index has no natural meaning), for `s in {2,3,4,5}` and every
  residue `r`, test whether `{S[i] : index(i) = r mod s}` is constant mod `m` -- but *only*
  when that residue class has `>= 3` members, a threshold fixed mechanically before any
  test ran (a 2-point match is not evidence of anything).
- `s` capped at 5 (not the full modulus list) because sequences are short (6-16 terms):
  `s=6,7` would leave almost every class under-3-members, inflating the denominator with
  structurally untestable cells -- excluded by rule, not by outcome.

**Total: 498 tests**, computed by the script itself, not estimated.

## The sequences (33, from six committed result families)

| family | source | sequences | terms each |
|--------|--------|-----------|------------|
| p-sweep sporadic counts | `results_r139_feasibility_slice.json` | 3 (n=16,32,64) | 10, 10, 16 |
| composite-n q-sweep counts | `results_composite_n_census.json` | 16 (4 fields x 4 n) | 6 |
| PTE census q,t-ladder | `pte_pair_census_CHECKPOINT.json` | 4 (2 fields x v5,v6) | 6-12 |
| A1-repair Lambda_max | `results_a1_repair_census.json` | 1 | 10 |
| critical-pair type/sporadic counts | `results_critical_pairs_exhaustive.json` | 3 | 8 |
| D(l) shell profile | `results_d150_three_way_discriminator.json` | 6 (2 fields x 3 cells) | 4-5 |

## The symmetry-null, done properly (one correction made mid-audit)

A first pass used only crude proxy divisors (`D`, `B=n/D`, `n`, `phi(n)`, `lcm`) attached
per sequence. It found **three apparent survivors**: `composite_n_ONLY_3_n36`,
`composite_n_ONLY_3_n48`, `composite_n_BOTH_n48`, all "constant `= 0 mod 7`" over 6 terms
(`p_corrected = 0.0296` each, nominally significant).

Checking against the *exact* closed-form block-pair counts
(`crystal_term_breakdown`, already implemented in `composite_n_census.py`, reused
unchanged) showed all three are **fully explained**: `BOTH(q) = crystal_term_breakdown[6]`
exactly for every `q < 6` (a deterministic constant until its own algebraic threshold), and
`ONLY_3(q) = crystal_term_breakdown[3] - crystal_term_breakdown[6]` exactly for `q < 3` --
e.g. at n=48: `10920 - 56 = 10864`, matching the measured plateau exactly, and `56 = 8*7`
carries the `7` as an explicit factor of `B-1` in the underlying binomial formula. **This is
Kummer's-theorem-computable bookkeeping about a known binomial coefficient, not a new
congruence** -- exactly the distinction the brief demanded ("a congruence explained by
`|AGL| = n*phi(n)` bookkeeping is not a finding, it is the null").

The known-divisor set was corrected to include the full per-divisor block-pair counts and
their pairwise differences (since `ONLY_2`/`ONLY_3`/`BOTH` are, by the census's own
construction, exactly such differences) -- not just the crude proxies. Rerunning: **all
three previously-apparent survivors are now correctly marked EXPLAINED**, and the corrected
battery leaves **zero** survivors.

## The 13 unexplained-but-not-significant hits

All fail Bonferroni correction by a wide margin (best: `p_corrected = 0.374`, most `= 1.0`).
Representative examples: `pte_census_n_block_pairs_v5` shows `all == 1 (mod 11)` on four
different 4-term residue-class subsequences -- but "the count happens to be exactly 1" for
several small cells is not evidence of a mod-11 law, it is small numbers being small
(`p_raw` for a 4-term match is already `1/1331`, and the correction confirms it does not
survive). `d150_*` sequences show a few "all == 0 (mod 3)" hits on 3-5 term sequences that
are largely structural vacuum regions (block form impossible once `D > t`), not corrected
significant either way.

## Verdict

**The census's count sequences show no Ramanujan-style congruence beyond what their own
known combinatorial structure already predicts.** The one apparent finding (three mod-7
hits in the composite-n family) evaporates under exact symmetry-null accounting -- it is
bookkeeping about a specific binomial coefficient's factorization, not a discovered law.
This is a clean negative, delivered with the full test count and the corrected significance
of everything that was found, per the brief's mandatory requirement -- not a bare "nothing
found."

## Files

- `experiments/r204_ramanujan_congruence_hunt.py` -- the script (battery, extraction, symmetry-null, significance)
- `experiments/r204_congruence_hunt_data.json` -- full data: all 33 sequences, all 162 raw hits with classification and exact p-values
