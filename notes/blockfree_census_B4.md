# B=4 block-free worst-case census on the one-factor-log-n strip: the max is bulk, the gas dies at capacity, and the repulsion was a null artefact

*2026-07-21, measurement agent. Charge: three items in one census engine on the strip (n=32, d0=8, B=4) the corpus wrongly believed the heights [THM] already covered. Companions: `heights_and_the_window.md` §8-9 ([THM]), `norm_per_rung_and_orbit_slices.md` §§2.5,3, `exponent_race.md` §4, `sieber_richter_measurements.md`, `RESIDUE_FINAL_FORM.md`. Scripts (new/reused): `experiments/blockfree_census_B4.py` (census+killtest, pre-existing), `experiments/repulsion_conditional_recheck.py` (pre-existing), `experiments/blockfree_outlier_probe.py` (NEW, this session). All rows [MEASURED]; w<=2 corner not touched here.*

## 0. Headline

On the block-free stratum at B=4, **the worst-case list size Λ_max stays O(1)** (=2 for w=4 past the small-p gas, up to 4/8 at p_min), **the maxima live in the BULK sector, not the deep sectors**, the one prime that beats the random model by 27× (p=1249) is a **real but isolated single-prime arithmetic accident** with Λ_max still 2, and the previously-flagged block-free **syndrome repulsion dissolves under conditioning**. Net: the strip offers no collective structure exceeding the random model — the shape the programme question asks for is not here.

## 1. Kill-test (charge item 3) — PASSED

`n=16, w=4, k<=12, p=1153`, exhaustive over all 2^16 subsets: **ZERO block-free same-fibre pairs of any k** (one all-strata pair at m=8, block-containing). Convention check only (one-sided power; annealed EV<<1); a nonzero finding would have killed the norm-per-rung theorem candidate. Band [97,6000], 46 primes = 1 mod 32, recorded.

## 2. The census (charge item 1)

`n=32, d0=8, B=4`, block-free = no full μ8-coset. Band: **46 primes = 1 mod 32 in [97,6000]**, p_min=97. m=8 complete (N_bf=10,518,296); m=10 running (N_bf=64,511,136); m=12 deferred (explicit budget cap).

**Λ_max and its sector (m=8):**

| p | w4 max | w4 sector (true) | w4 pairs | w4 r=pairs/E_U | w5 max |
|---|---|---|---|---|---|
| 97 | 4 | bulk (=short, tie) | 582504 | 0.93 | 3 |
| 193 | 3 | bulk | 70016 | 1.76 | 2 |
| 353 | 3 | bulk | 13072 | 3.67 | 2 |
| 577 | 2 | short_s1 | 96 | 0.19 | 2 |
| 673 | 2 | bulk | 64 | 0.24 | 1 |
| 1217 | 2 | bulk | 32 | 1.27 | 1 |
| **1249** | **2** | **bulk** | **608** | **26.7** | 1 |
| 2113 | 2 | bulk | 32 | 11.5 | 1 |
| 2273 | 2 | bulk | 32 | 15.4 | 1 |
| >=2593 | **1** | — | 0 | 0 | 1 |

- **Λ_max = O(1) throughout** → R★'s poly(n) bound is never stressed in this strip.
- Block-free E_4-injective (max=1) for all p>=2593; E_5-injective for all p>=641.

**Sector location of the maximum — the maxima are BULK.** The block-free family is **99.98% bulk, ~0.02% short_s1, ~0% s2, and G_bf(0)=0 (zero sector empty) at every prime**. The maximum lives in bulk at every cell; the census's `max_sector="short_s1"` at p=97 is a tie-break label artefact (per-sector max is bulk=short_s1=4). This **refutes the max-in-deep-sector conjecture for the block-free stratum**: block-freeness removes exactly the deep-sector (coset/antipodal) mass that would have carried the large atoms, so the residual worst case is bulk-generic. Consequence: the hoped reduction of R★ to the zero sector (SESSION_heights §3; one-sided threshold (1/2γ)(1+log2 2m)) **does not apply to the block-free stratum** — the block-free worst case is not at z=0.

## 3. The p=1249 arithmetic outlier — real, isolated, harmless to R★

Independently re-verified (`blockfree_outlier_probe.py`, second pure-python power-sum path): all **608 pairs = exactly 19 dilation orbit-events** (all bulk, orbit size 32), vs E_U = 0.71 events → **~27× (Poisson-p ~1e-27)**. Isolated: neighbours 1217 (1 event), 1409 (0). Structure: **18 events at k=7** (M,M' share exactly one element → two disjoint 7-subsets of μ32 with equal p1..p4 mod 1249, a PTE-degree-4 solution) + **1 event at k=8** (disjoint). w=5 separates all 608. Accidents sit in **unbalanced** occupancy profiles e.g. ((2,0,3,3),(2,4,1,1)). Two smaller sporadic 1-event spikes at p=2113, 2273 (also confirmed).

**No contradiction with any theorem, and R★ safe.** Λ_max stays 2 (O(1)) so R★ holds; but E_4-**injectivity** (the stronger heights [THM] conclusion) genuinely fails at p=1249. And p=1249 is far below both thresholds — heights §8 (p > 16^8·32^16) and norm-per-rung (log2 p > (1/2γ)(1+log2 k) = 4·5 = 20, i.e. p > ~1e6). So p=1249 is a clean **sub-threshold witness that the large-p threshold does real work**, not slack.

## 4. Gas-death law refined (charge item 1)

The upstream "extinct by p ~ n^2/4 at w>=3" does **not** describe this strip: at n=32, n^2/4=256, but the w=4 block-free gas persists sporadically to p=2273. The predictive law is the **mean-field block-free capacity** `p* ≈ C(N_bf,2)^{1/w} = N_bf^{2/w}`:

| cell | capacity p* | observed last-nonzero |
|---|---|---|
| m=8, w=4 | 2727 | 2273 (util ~0.83) + spike 1249 |
| m=8, w=5 | 560 | 577 |

The n^2/4 law fit only the small n=16 w=3 cell, where the *quenched* death (~64) undershoots capacity (~311). The 82-94%-of-norm-budget observation (`norm_per_rung §2.3`) is the same phenomenon: the utilization fraction rises with cell size, so n^2/4 is a small-cell coincidence, not the law.

## 5. Repulsion re-check (charge item 2) — a null-model artefact, not collective repulsion

Conditional null (`repulsion_conditional_recheck.py`, n=16, w=3): three conditionings — weight/separation eligibility (factor 0.61-0.69), sector, dilation orbit-events (~16). Decisive diagnostic at the **live-gas prime p=17**: observed 260 orbit-events **exceed** the conditioned expectation 233.7 — conditioning converts the apparent 32%-below-uniform deficit into an **11% surplus**. The residual band "deficit" (annealed P0 ≈ 7.5e-7 over p in [97,577], m in {6,7,8}) is **concentrated at p=97,113** — the two primes just past the quenched death ~64 — where the smooth annealed 1/p^w null over-predicts a process that has already sharply extinguished.

**Verdict:** the "sub-random by >=90×" was pairs-vs-uniform units on a dead process; in event units against the conditioned null it is (i) a conditioning artefact where the gas is alive and (ii) an annealed-vs-quenched mismatch where it is dead. **No genuine sub-random correlation survives.** This sharpens `exponent_race §4` ("mild hyperuniformity, few-σ") to: there is no collective structure to lean on, and removes repulsion as a programme lead. Per-class p=17: real accidents concentrate in **balanced** occupancy profiles ((1,2,2,1) etc.), contrasting the large-p unbalanced spike.

## 6. Programme verdict

Nothing in this strip exceeds the random model collectively. The one super-random signal (p=1249) is a single-prime accident with Λ_max=O(1); the one apparent collective signal (repulsion) is a null artefact. This is consistent with `exponent_race §5`'s "per-pair is all there is" horn — the missing factor log n will **not** come from measured surplus structure in the block-free gas — though it is evidence, not proof.

## Ledger

| # | claim | tag | scope/caveat |
|---|---|---|---|
| 1 | Kill-test: 0 block-free collisions, n=16 w=4 k<=12 p=1153 | [MEASURED] | convention check, one-sided |
| 2 | Λ_max=2 (w=4) O(1) in-strip; E_4-inj p>=2593, E_5-inj p>=641 | [MEASURED] | m=8; m=10 partial concurs |
| 3 | block-free stratum 99.98% bulk, G_bf(0)=0; max is BULK | [MEASURED] | refutes max-in-deep-sector for block-free |
| 4 | p=1249: 19 orbit-events, 27×, real & isolated, k=7 PTE | [MEASURED/VERIFIED] | indep. power-sum path; Λ_max still 2 |
| 5 | p=1249 sub-threshold for both theorems → no contradiction | [DERIV] | thresholds recomputed |
| 6 | gas-death = capacity N_bf^{2/w} (~2727 w4, ~560 w5), not n^2/4 | [MEASURED] | this strip; n^2/4 was n=16 w=3 |
| 7 | repulsion = annealed-vs-quenched + conditioning artefact | [MEASURED] | p=17 live-prime surplus is the key |
| 8 | engine correct: selfcheck + dilation + indep power sums | [MEASURED] | 608 pairs reproduced |
---

## Addendum (post-cutoff): the completed m=10 band — the outlier is a FAMILY, not a point

*Added by the orchestrator after pid 7193 finished (46/46 primes; raw table `bf_census_B4_m10.json`,
log `census_m10.log`, this session's scratchpad). Units: subset pairs; divide bulk counts by 32 for
orbit events. All rows [MEASURED].*

- **Λ_max = O(1) across the full band at m=10**: max fibre 8 (bulk) at p_min=97, 4 at 193, ≤3 by
  257, and ≤2 everywhere past p=673. w=5: max ≤ 4 at p_min, ≤2 through p=1409, 1 (E_w-injective)
  beyond — with one sporadic 16-pair cell at p=1409. (R★) never stressed.
- **The §"outlier discipline" verdict "p=1249 real but ISOLATED" is corrected by the m=10 data —
  it is a family.** Nonzero-pair tail at m=10 (w=4, ratio r = pairs/E_U): p=1217 r≈4.6 (4320
  pairs), **p=1249 r≈35.6** (30432), **p=2113 r≈36.8** (3840), **p=2273 r≈49.7** (3872), p=2657
  r≈10.7 (448), p=3169 r≈1.6 — against r ≈ 0.03–0.9 at ordinary primes. The two "smaller sporadic
  1-event spikes" of the m=8 run (2113, 2273) are strong at m=10: the m=8 read was an
  m-resolution artifact.
- **[DERIV, plausible — not independently characterized]** The m=10 growth at p=1249
  (608 → 30432 pairs, factor ≈ 50) is consistent with padding the *same* underlying k=7
  disjoint-7-subset PTE-degree-4 solutions with common elements, i.e. the same arithmetic
  objects seen at higher m, not new solutions. The per-prime membership of the family and its
  m-scaling law are the concrete open measurement.
- **Consequences.** (i) Sub-threshold E₄-injectivity failure is a positive-density-looking
  phenomenon along the band tail at m=10 — the large-p rigidity threshold is doing real work
  against a persistent family, not one accident. (ii) The family primes are the sharpest known
  laboratory for the counterexample-side question (`condenser_lower_bound_verdict.md` §6): any
  super-poly block-free construction would have to amplify exactly this kind of solution, and
  here Λ_max stubbornly stays 2. (iii) Follow-up (replaces "hunt the arithmetic invariant of
  p=1249"): compute the disjoint-7-subset PTE-degree-4 solution count over the band as a
  function of p and test membership {1217, 1249, 2113, 2273, 2657} against arithmetic
  discriminators; note v₂(p−1) is NOT the discriminator (checked at m=8).
