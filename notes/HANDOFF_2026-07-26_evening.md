# Handoff 2026-07-26 (evening) — orbit structure + STARK pricing

*Continues `HANDOFF_2026-07-26.md`. Session banks Theorem O, completes the `n=128` `T`
census, measures STARK gains, and re-routes the open obligation. Read
`c1_T_orbit_structure.md` + `stark_improvements_measured.md` first.
**Post-merge:** `origin/main` added Theorem M / fibre-count / Formulas 7–12 — see
`BRIDGE_main_fibre_count_H_dist.md` for the combined proof map.*

---

## Done this session

| item | where | tag |
|---|---|---|
| **Theorem O** — translations preserve collisions; stab size `∈{1,2}`; Aut-orbit sizes `∈{n/2,n,2n}` | `c1_T_orbit_structure.md` | **[THM]** |
| Corollary O′ — `Exc ≤ (9/2) T n²`, Conj:SA ⟺ `T/n` bounded | same | **[THM]/[EMP]** |
| `T` on **all 30** hot primes at `n=128` | `c1_T_orbit_count.py --hot 128` | **[MEASURED]** `max T/n = 1/16` |
| `T` on top-5 at `n=256` | same | **[MEASURED]** `max T/n = 0.094` at `65537` |
| **`h_max = 2`** on all window primes `n≤128` | `c1_T_orbit_structure.md` §6 | **[MEASURED]** 0 exceptions; candidate THM H |
| All collisions accidental; fibre-by-`v₂` ≤ 8 | same | **[MEASURED]** |
| Fibre census `n=16` | `c1_fibre_census.py` | **[MEASURED]** `Fib_window=992` (≠ `T`) |
| STARK bit/query gains | `stark_improvements_measured.md` | **[MEASURED]** |
| Corpus hygiene (`W≪n`, `0/5408`, `≪1/q`) | `c1_fold_sieve.md` §2.1/§2.4/§5/§6 | corrected |
| `c1_T_orbit_count.py` no longer runs cases on import; supports `--hot N` | experiments/ | — |
| Lemma M **FALSE**; gate retargeted to **Lemma M◦** (disjoint) | `thmH_dist_obstruction.md` | **[THM]/[OPEN]** |
| Merged main: Theorem M, fibre count, Formulas 7–12 | `BRIDGE_main_fibre_count_H_dist.md` | — |

## STARK improvements (the deployment number)

Conditional on Conj:SA for fold lines (unconditional for low-degree):

| | gain |
|---|---|
| ethSTARK @ published proven card | **`104 → 74` queries (≈29%)** for 100b |
| ethSTARK bits at fixed `s=104` | **+25.4 bits** (24% of capacity−Johnson gap) |
| Goldilocks Plonky3 at fixed `s=100` | **+9.1 bits** |
| BabyBear / KoalaBear | **EMPTY** (field-gated) |

## What remains for the proof

**For `n ≤ 128`:** Conj:SA with `C = 7` is a **theorem** (computer-assisted).
H_dist holds on every window prime (`verify_thmH_window.py`: 15+23+49+68 primes,
0 exceptions). Doubleton half + H° ⇒ SA already **[THM]**.

**For general `n` — two live gates (either closes Conj:SA):**

1. **Formula 11 lifts** (`exc_as_a_newton_fibre_count.md`): bound surviving
   sign-lifts of level-`n/2` sum-collisions by `O(n³)`. Preferred: avoids M◦;
   branch `A²=B²` already `O(n²)` unconditional.
2. **Lemma M◦** (`thmH_dist_obstruction.md`): `P⁺(M_n^◦) < n²` on pairwise-disjoint
   triangles ⇒ H_dist ⇒ occupancy form with `C=7`. Unrestricted Lemma M is **FALSE**
   (`65537 | G_△` at overlapping `n=64` triangle).

Also equivalent (main): Cor M′ sixth-moment bound; off-diagonal cosine sum over `W_off`.

Do **not** reopen: automata/`𝔽₂` on the odd coordinate, AD/Lehmer, ESS, unit-rigidity,
per-rep rates at large `n`, criticality-as-cause of the `n=64` spike, unrestricted
Lemma M, Ising framings that vary `n` instead of `γ=w/n`, fermionic twist.

## Scripts

```text
python3 experiments/c1_T_orbit_count.py --hot 128
python3 experiments/verify_thmH_gcd.py
python3 experiments/verify_thmH_window.py
python3 experiments/obstruction_M_n.py 16
python3 experiments/verify_lemma_M_circ.py refute
python3 experiments/verify_lemma_M_circ.py
python3 experiments/fri_pricing_table.py
```
