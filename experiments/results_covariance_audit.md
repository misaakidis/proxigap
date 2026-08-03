# Job 3 of the #139 batch -- the covariance audit (P6 completion)

**Verdict: the corpus's core machinery is already covariant by design; one genuine gauge
artifact exists and it was already self-diagnosed and fixed within its own task (R102).**
A targeted search for other unflagged instances found none.

## Method

Template: B6's proof (`experiments/b6_species_orbit_audit.py`, task #197 item 2) that
`is_block_config(A,n,D)` is an exact AGL(1,Z/n)-invariant for every `D|n` -- translation
permutes D-cosets among themselves, and unit multiplication (`gcd(u,n)=1 => gcd(u,D)=1`)
maps each D-coset bijectively into one other D-coset. Cautionary example: R102's "8 = 185^17"
(`experiments/r102_ss_orbit_check.py`) -- the raw six-class SS table depends on which order-n
generator labels the domain, while the fully-quotiented canonical catalogue does not.

Four parts: (1) cite B6's already-proven, already-exhaustively-checked result (not re-run);
(2) cite R102's already-computed generator-dependence data (not re-run); (3) **new this
round** -- empirically test the census's own *aggregate* fields (`n_block_pairs`,
`n_sporadic_pairs`, `lambda_max`, `sum_n3`, `n_distinct_syndromes` -- the fields actually
quoted throughout the corpus's results as "the measurement") for generator-independence,
which had never been directly tested before; (4) search ROUTES.md for any other banked claim
leaning on a generator-dependent observable.

## The classification table

| observable | classification | basis |
|---|---|---|
| `is_block_config` / block-alignment profile ("species") | **AGL-covariant (physical)** | B6 proof; exhaustive n=16 (65,536 subsets) and n=32 (t<=4, 41,449 subsets), 0 violations |
| mass shell `m(r)=gcd(r,n)` / v2(r)-shell | **AGL-covariant (physical)** | R106 theorem; exhaustive n=16,32, 0 violations |
| `crystal_term(n,t,q)` | **AGL-covariant (physical)** | pure combinatorial formula, no point-labeling at all |
| census aggregates (`n_block_pairs`, `n_sporadic_pairs`, `sporadic_fraction`, `lambda_max`, `predicted_lambda_max`, `lambda_ratio`, `sum_n3`, `n_distinct_syndromes`) | **AGL-covariant (physical)** | **NEW**: empirically confirmed identical under two independent generators at 3 cells, 0 mismatches |
| `canonical_agl`/`canonical_full` type-counts (task #137) | **AGL-covariant (physical) by construction** | defined as the min over the entire AGL orbit -- invariant by definition |
| R102's canonical catalogue (AL/AL, AL/ST) | **AGL-covariant (physical)** | confirmed identical (224/192) under both g=8 and g=185 |
| R102's RAW six-class SS table (A0/A0, A0/A1, A0/ST, A1/A1, A1/ST, ST/ST) | **GENERATOR-DEPENDENT (gauge artifact)** | the caught-in-the-act example: g=8 gives {17,90,106,17,106,80}, g=185 gives {28,12,118,28,118,112} -- totally different per-class counts, same total |
| literal witness bitmask *values* stored in `witnesses` fields | **MIXED** -- raw value generator-dependent, derived labels (both-crystal/partial/non-aligned, `is_block_pair`, `j_M`, `confined_to_one_block`) covariant | same relabeling mechanism as R102's A0/A1; flag for care, not a violation found in practice |
| "smallest generator" / naive-g conventions used to label results | **GENERATOR-DEPENDENT by construction** | exactly R102's pathological case; note even the corpus's *default* convention (`order_n_generator`) is an equally arbitrary choice among `phi(n)` generators -- being the default doesn't make raw-labeled quantities physical |

## The new empirical result (Part 3)

The census's aggregate fields had never been directly tested for generator-independence
before this round. Ran the full exhaustive census under two independently-derived generators
(the corpus's canonical `order_n_generator` choice, and an alternate `g1^u` for a unit `u!=1`)
at three cells (`n=16,p=97,t=4,q=2`; `n=16,p=97,t=4,q=3`; `n=32,p=193,t=2,q=1`) -- **0
mismatches in any field at any cell.** This confirms the fields actually reported throughout
`pte_pair_census.py`, `r139_feasibility_slice.py`, and `composite_n_census.py` as "the
measurement" are physical, not artifacts of the corpus's particular generator convention.

## Banked-claim flag (deliverable: list, not edit)

Searched ROUTES.md for generator-dependence-adjacent language ("smallest generator", "naive
generator", "generator-dependent/independent", "index parity", "A0"/"A1" raw-shape mentions,
"offset flips") outside R102's own passage. **Result: none found.** R102's own item 1 is the
only place in ROUTES.md that surfaces this issue at all, and it is already self-flagged and
resolved there -- the raw table is explicitly marked generator-dependent, and the canonical
catalogue is what's reported as the physical result used downstream. Separately checked
"argmax"/"witness" mentions elsewhere (e.g. R71.4's tabulated 209-way-tie / 800-sporadic-argmax
coordinates) -- these cite cell parameters `(q,t,p)` and aggregate fields (`lambda_max`,
`sporadic_fraction`, `confined_to_one_block`), not raw bitmask patterns, so they are covariant
per the table above and not flagged.

**Scope, stated honestly**: this is a grep-based search of ROUTES.md's own prose, not an
exhaustive semantic re-read of every underlying script/result file in `experiments/`. A banked
claim that leans on a generator-dependent observable *without saying so* in ROUTES.md's own
text (unlike R102, which does say so) would not be caught by this method. No such claim was
found by the search actually performed.

## Files

- `experiments/covariance_audit.py` -- the script (cites B6 and R102, runs the new aggregate-
  field test, builds the classification table)
- `experiments/results_covariance_audit.json` -- full data
