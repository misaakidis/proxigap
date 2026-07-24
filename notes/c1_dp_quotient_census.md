# DP census + quotient / orbit baseline

*2026-07-24. Script: `experiments/c1_dp_quotient_census.py`.
Parents: `c1_directions_review.md` (#1,#4,#6), `c1_automata_formulas.md`.
C1 [OPEN].*

---

## 1. Infra  [EMP]

Fibre `G` via Pascal DP (backward knapsack on `(j,s₁,s₂)`), cost
`O(n m p²)`. Full dens≥6 / even `n∈[12,32]` / `C≤1.2e7` (91 cells): **3s**
(was ~22 min by enumeration).

`--no-cmax --ops-max 2e8`: **285 cells in ~80s**, including `(32,16,*)` etc.

---

## 2. Quotient diagnostics  [EMP]

| statistic | definition | result |
|---|---|---|
| `F_O` | Fano of orbit heights `{g_O}` | `≈ F` (equal-size orbits) — **no new signal** |
| `F_bulk` | Fano after deleting max orbit | still `<1` at `(24,7,73)` — **D4 as stated REFUTED** |
| `pois_orb` | `λ + √(2λ log ν)`, `ν=#orbits` | honest independent-site count |
| `z_max` | `(N̄−λ)/√λ` | spike height in σ units |
| `var_frac` | fraction of site-Σ(g−λ)² in max orbit | large only for classical SOFT_B |

### C≤1.2e7 band (91 cells) — matches old census

- Exc_max = 7; unique `F<1` exception still `(24,7,73)`.
- ★: `N̄/pois=0.988` but **`N̄/pois_orb=1.012`** — under orbit baseline ★
  is a condensate (D6 bookkeeping).
- `(30,8,241)` also newly Exc_orb (`1.023`) while `N̄/pois=0.968`.
- `F<1 ∧ z≤4 ⇒ N̄≤pois`: **0 exceptions**; only `(24,7,73)` among F<1 has
  `z>4` (`z=4.72`, `var_frac=0.156`).

### Extended band (285 cells, ops≤2e8, no C-bound) — certificate breaks

| quantity | value |
|---|---|
| total | 285 |
| Exc_max | **95** |
| `F<1` Exc_max | **12** (was 1) |
| SOFT_B | 25 |

New `F<1` Exc_max (beyond `(24,7,73)`):

`(28,14,673)`, `(30,10,421)`, `(30,13,661)`, `(32,9–16,449)` family,
`(32,10,769)`.

These are **near-FALSE soft** (`F∈[0.90,0.99]`, `z∈[5,7]`, tiny
`var_frac~0.00x`) — different from classical SOFT_B’s concentrated spike
(`F=0.64`, `var_frac=0.16`).

`F<1 ∧ z≤4.5 ⇒ N̄≤pois`: **0 exceptions** on this 285-cell set (all 12 soft
Exc have `z≥4.72`). Sufficient liquid condition; residue = finite check on
`F<1 ∧ z>4.5`.

---

## 3. Directional consequences

1. **DP kills the C-bound — and the old Fano certificate with it.**
   `Exc_max^F={(24,7,73)}` was an artifact of `C≤1.2e7`. Large-`C` mid-band
   has a whole family of soft condensates (esp. `p=449` at `n=32`).

2. **D4 (Fano + F_bulk) REFUTED.** Quotient Fano equals site Fano; removing
   the max orbit does not expose a second entropy obstruction.

3. **D6 (orbit baseline) CONFIRMED as necessary bookkeeping.** ★ flips to
   Exc_orb; several near-miss FALSE become Exc_orb. State C1 max on
   `pois_orb` (or prove a symmetry-corrected extreme-value law).

4. **Refined orbit spike replaces D4.** Empirically
   `F<1 ∧ z_max ≤ 4.5 ⇒ N̄≤poisMax` on the scanned band — **later audited
   as mostly tautological** (`c1_spike_discrepancy.md`); contentful only for
   `z_pois<4.5`, where the unique Fano Exc is `(24,7,73)`.

5. **Priority shift.** Census is no longer “closed on enumerable band.”
   Need either (a) Newton majorant (P1) that covers large-C soft Exc, or
   (b) a theorem-level bound on near-FALSE soft + singleton SOFT_B — not a
   longer exception list.

---

## 4. Status

| claim | status |
|---|---|
| DP = G | **[EMP]** done |
| D4 F_bulk liquid predicate | **[REFUTE]** |
| D6 pois_orb; ★ flips | **[EMP]** |
| `F<1∧z≤4.5⇒max OK` (ops≤2e8) | **[EMP]** sufficient |
| full ops unbounded dens≥6 | remaining (ops≃86e9; optional) |
| P1 Newton majorant | **[EMP]** formulas; **[REFUTE]** as max/Fano cert — `c1_newton_majorant.md` |

C1 [OPEN].
