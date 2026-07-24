# Soft Exc taxonomy — classical SOFT_B vs near-FALSE

*2026-07-24. Script: `experiments/c1_soft_taxonomy.py`.
Parents: `c1_spike_discrepancy.md`, `softb_2473_diagnose.md`, `c1_dp_quotient_census.md`.
C1 [OPEN].*

Scope: dens≥6, even `n∈[12,32]`, ops≤2e8 (285 cells).

---

## 1. Class counts  [EMP]

| class | def | count |
|---|---|---|
| OK | F<1, Taylor-(B), N̄≤pois and ≤pois_orb | 147 |
| FALSE | F≥1 | 110 |
| SOFT_nearF | `0.85≤F<1`, N̄>pois | **11** |
| STAR_orb | F<1, N̄≤pois, N̄>pois_orb | 12 |
| SOFT_B | F<1, ¬Taylor-(B), max OK both baselines | 4 |
| SOFT_classical | `F<0.85`, N̄>pois | **1**: `(24,7,73)` |

---

## 2. Two soft diseases (not one)

### Classical SOFT_B — singleton

`(24,7,73)`: F=0.64, **Q≈0.02**, **M≈0.63**, **var_frac=0.156**, off-axis,
`z=4.72`, N̄/pois=1.048.

Orbit heights: max=103 (`1.59λ`), 2nd=83 (`1.28λ`); **exactly one** orbit
above pois / pois_orb. Bulk median≈λ. Pure single-orbit spike on an
M-heavy liquid background.

### Near-FALSE soft — family of 11

| pattern | value |
|---|---|
| F | `0.90–0.99` (just under 1) |
| var_frac | `0.002–0.008` (**FALSE-like**) |
| z | `5.0–7.2` (FALSE-like) |
| members | `(28,14,673)`, `(30,10,421)`, `(30,13,661)`, `(32,*,449)` ×7, `(32,10,769)` |

These are **FALSE condensates with Fano slightly under 1**, not relatives of
`(24,7,73)`. No variance concentration; max is a mild extreme of a
heavy-tailed / supercritical field.

---

## 3. Separating predicate  [EMP]

| cut | SOFT_c | SOFT_n | FALSE Exc | OK |
|---|---|---|---|---|
| `var_frac≥0.08` | **1/1** | **0/11** | **0/83** | 28/147 |
| `var_frac≥0.10` | **1/1** | 0/11 | 0/83 | 26/147 |

`var_frac≥0.08` **perfectly separates classical SOFT_B from all other Exc_max**
on this band. OK hits are small-`p` liquids (few orbits ⇒ large naive
frac) with N̄≪pois — harmless for an Exc classifier.

Operational taxonomy for certificates:

    Exc_max = FALSE ∪ SOFT_nearF ∪ {(24,7,73)}
             = {F≥0.85 and N̄>pois} ∪ {(24,7,73)}.

Equivalently: **`F<0.85 ⇒ N̄≤pois` except `(24,7,73)`** on this scan.

---

## 4. `(24,7,73)` depth  [EMP]

Already M-heavy off-axis (`softb_2473_diagnose.md`). New: height profile
confirms **isolated** spike (gap max→2nd = 20 counts), not a broad high
tail. Proof target for this singleton: bound the max orbit height under
M-dominant Plancherel, or classify the dual orbit `(u,v)=(24,14)`-type
that carries the spike (automata plane max was off-axis).

---

## 5. `pois_orb` bookkeeping  [EMP]

| | pois | pois_orb |
|---|---|---|
| Exc | 95 | **123** |
| F<1 Exc | 12 | **24** |

★`(32,8,97)` ∈ STAR_orb (`N̄/pois=0.988`, `N̄/pois_orb=1.012`). Eleven other
STAR_orb cells are marginal Fano near-misses under the stricter baseline.

**Recommendation:** state C1 max against `pois_orb` (symmetry-honest), and
accept ★ as Exc_orb; or prove an EV law for μ_n-orbits that restores ★.

---

## 6. Certificate shape (revised)

On dens≥6 / ops≤2e8:

1. **`F<0.85 ⇒ N̄≤pois`** with sole exception **`Exc_classical = {(24,7,73)}`**.
2. **`F≥0.85`** cells with N̄>pois = FALSE ∪ near-FALSE — one supercritical
   family; do not split on the F=1 knife-edge.
3. Classical SOFT_B marked by **`var_frac≥0.08`** among Exc (unique).
4. Under `pois_orb`, add STAR_orb (incl. ★) to the exceptional list, or
   change the baseline.

---

## 7. Status / next

| item | status |
|---|---|
| near-FALSE = FALSE-adjacent | **[EMP]** |
| classical SOFT_B singleton + vf separator | **[EMP]** |
| `F<0.85⇒max OK` except `(24,7,73)` | **[EMP]** on scan |
| prove (1) or bound `(24,7,73)` orbit height | **[OPEN]** P0 |
| pois_orb theorem / ★ policy | **[OPEN]** |

C1 [OPEN].
