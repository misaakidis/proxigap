# Handoff 2026-07-26 (evening) — orbit structure + STARK pricing

*Continues `HANDOFF_2026-07-26.md`. Session banks Theorem O, completes the `n=128` `T`
census, measures STARK gains, and re-routes the open obligation. Read
`c1_T_orbit_structure.md` + `stark_improvements_measured.md` first.*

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

## STARK improvements (the deployment number)

Conditional on Conj:SA for fold lines (unconditional for low-degree):

| | gain |
|---|---|
| ethSTARK @ published proven card | **`104 → 74` queries (≈29%)** for 100b |
| ethSTARK bits at fixed `s=104` | **+25.4 bits** (24% of capacity−Johnson gap) |
| Goldilocks Plonky3 at fixed `s=100` | **+9.1 bits** |
| BabyBear / KoalaBear | **EMPTY** (field-gated) |

## What remains for the proof

**Single obligation:** prove `T(p) ≤ κ n` with absolute `κ` (measured: `κ ≤ 1/2` works
everywhere tested; `κ = 1/16` works except `7937`).

Best attack shape now:

> **Ideal injection.** Each Aut-orbit at the fixed embedding lands in the single prime ideal
> `𝔭₀ = ker(ζ↦ω)`. Prove `C_fibre(p,a) ≤ C` absolute (measured `≤ 8`) with `#\{a\}` bounded,
> using Weber `h⁺=1` + 3+3 sparsity. Character sums are Weil-vacuous here
> (`global_fourier_pincer.md`).
>
> **Also open:** write out Theorem H (`h_max=2`) via the degree-≤6 resultant on the pair-sum
> parameter `u` (empirically `≤ 6` valid `u` per bucket).

Do **not** reopen: automata/`𝔽₂` on the odd coordinate, AD/Lehmer, ESS, unit-rigidity,
per-rep rates at large `n`, criticality-as-cause of the `n=64` spike (tested, not confirmed).

## Scripts

```text
python3 experiments/c1_T_orbit_count.py --hot 128
python3 experiments/c1_T_orbit_count.py 256 65537
python3 experiments/c1_fibre_census.py 16
python3 experiments/fri_pricing_table.py
```
