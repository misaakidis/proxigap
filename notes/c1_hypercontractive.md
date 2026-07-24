# Hypercontractive constant C_* — lemma shape for liquid⇒max

*2026-07-24. Script: `experiments/c1_hypercontractive.py`.
Parent: `c1_rethink_concentration.md`. C1 [OPEN].*

---

## 1. Definition  [DEF]

Centered fibre `X = G − λ` on the `N_z` nonzero sites (or on `ν` orbit
heights). With variance proxy `σ² = Fλ = ‖X‖₂²`:

    ρ_k := ‖X‖_{2k} / (√k · σ),     k=1,2,…
    C_* := max_{k=2,…,6} ρ_k.

Subgaussian / Bonami-type behaviour ⇒ `C_* = O(1)` absolute.
Bernstein + union bound then give `N̄ ≤ pois_F` (and ≤`pois` when `F≤1`).

---

## 2. Empirics  [EMP]

### Key cells

| cell | class | F | C_* (site) | N̄/pois | N̄/pois_F |
|---|---|---|---|---|---|
| liquids | OK | 0.3–0.6 | **0.92–0.95** | <1 | <1 |
| FALSE | F≥1 | 2–2.5 | **0.93–1.15** | >1 | often ≤1 |
| ★ | soft maxOK | 0.76 | 1.15 | 0.988 | 1.003 |
| **(24,7,73)** | classical soft | 0.64 | **1.54** | 1.048 | 1.123 |
| near-FALSE | softExc | ~0.9–1 | **1.37–1.44** | >1 | >1 |

FALSE is again gaussian **relative to F**; soft Exc inflate `C_*`.

### Census `F<0.9`, ops≤2e8 (161 cells)

| | C_* (site) | C_* (orbit) |
|---|---|---|
| min / med / p90 / max | 0.78 / 0.93 / 1.12 / **1.54** | 0.79 / 0.93 / 1.13 / 1.53 |

**Certificate cut:**

    C_* ≤ 1.5  ∧  F<0.9   ⟹   N̄ ≤ poisMax

on this band: **0 exceptions**. The unique F<0.9 Exc `(24,7,73)` has
`C_*=1.54`. Next-worst `(26,13,157)` has `C_*=1.49` and N̄/pois=0.935.

Even `C_*≤1.2` already certifies 151/161 Fano cells with 0 Exc inside.

Orbit-level `C_o` tracks `C_s` almost exactly (equal-size orbits).

---

## 3. Lemma to prove  [OPEN]

**(HC½).** There is an absolute constant `C≤3/2` such that for all prize
cells with `F<0.9` except `Exc_HC = {(24,7,73)}`,

    ‖G−λ‖_{2k}  ≤  C √k  ‖G−λ‖_2     for all k=1,…,O(log N_z).

**(Cor).** Under (HC½), optimizing the moment Markov bound recovers
`N̄ ≤ λ + O(√(Fλ log N_z))`; when `F≤1` this is `≤ poisMax` up to the
implied `O(1)` (check constants: need `C√2 ≤ √2` i.e. `C≤1` for a sharp
pois, or absorb into a slightly softer baseline / finite check).

**Remark on constants.** Empirically liquids have `C_*<1`, so the
Markov→pois pipeline is comfortable. The cut `C≤1.5` is for *classification*
of the spike; the proof may aim for `C=1` on a large subclass and
finite-check the rest with `C∈(1,1.5]`.

---

## 4. Why this is the right P0 (vs prior levers)

| prior | issue |
|---|---|
| Newton maj / Coh | bound dual `|A|`, not site moments of G |
| D* discrepancy | weak correlation with L |
| var_frac / z cuts | ≡ Exc, not a reduction |
| raw pois_F | fails on small-F liquids (proxy too tight) |

`C_*` measures **hypercontractive deficit** — exactly the obstruction
pois_F / moment ladder need. It separates `(24,7,73)` from all other
F<0.9 cells at a clean numerical cut.

---

## 5. Proof avenues

1. **Boolean / Fourier on μ_n.** Write indicators of m-subsets as
   degree-m functions on `{0,1}^n`; push forward by `(Σa, Σa²)`.
   Bonami–Beckner on the cube ⇒ HC for each character level; need to
   control the histogram coordinates jointly.

2. **U-statistic / sampling w/o replacement.** Serfling + moment
   comparisons for sampling; fibre bin = U-stat of additive features.

3. **Dual route.** Express site moments via Plancherel of `A`; HC on
   G ↔ decay of high moments of the dual. Soft spike = M-block
   phase alignment (already 97.9% of N̄ at `(24,7,73)`).

---

## 6. Status

| claim | status |
|---|---|
| `C_*≤1.5 ∧ F<0.9 ⇒ N̄≤pois` (ops≤2e8) | **[EMP]** |
| unique Fano Exc has max `C_*=1.54` | **[EMP]** |
| (HC½) absolute | **[OPEN] P0** |
| sharp constant for pois (need C≲1) | **[OPEN]** |

C1 [OPEN].
