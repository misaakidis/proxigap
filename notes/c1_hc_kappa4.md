# HC proof attack — reduce k=2 to κ₄/σ⁴; reconnect to Taylor-(B)

*2026-07-24. Script: `experiments/c1_hc_kappa4.py`.
Parents: `c1_hypercontractive.md`, `c1_rethink_concentration.md`. C1 [OPEN].*

---

## 1. Exact identity  [DERIV]

Centered fibre `X=G−λ`, `σ²=m₂=Fλ`, `κ₄=m₄−3σ⁴`:

    ρ₂ = ‖X‖₄ / (√2 σ) = (3 + κ₄/σ⁴)^{1/4} / √2.

Checked numerically. Therefore

    ρ₂ ≤ C  ⟺  κ₄/σ⁴ ≤ (C√2)^4 − 3.

| C | κ₄/σ⁴ ceiling |
|---|---|
| 1.0 | 1.000 |
| 1.1 | ≈2.84 |
| 1.2 | 5.294 |
| 1.5 | 17.25 |

So **(HC at level k=2)** is exactly a bound on the **dimensionless kurtosis**
`κ₄/(Fλ)²` — not on `κ₄/λ` as in classical Taylor-(B).

---

## 2. Empirics  [EMP]

Key cells:

| cell | κ₄/σ⁴ | ρ₂ | C_* | R₄ (dual) |
|---|---|---|---|---|
| liquids | −0.1–0.3 | 0.92–0.95 | ~0.95 | ~0.25 |
| FALSE | ~0–0.4 | ~0.93–0.96 | ~1.0 | 0.30–0.37 |
| ★ | 1.16 | 1.01 | 1.14 | **0.45** |
| **(24,7,73)** | **4.52** | **1.17** | **1.50** | 0.25 (not special) |
| near-FALSE | 0.7–1.3 | ~1.0 | 1.2–1.3 | 0.28–0.33 |

F<0.9 census (161 cells, ops≤2e8):

| cut | # cells | Exc inside |
|---|---|---|
| **ρ₂≤1.1** | **160** | **none** |
| ρ₂≤1.0 | 145 | none |
| κ₄/σ⁴≤3 | 160 | none |
| κ₄/σ⁴≤1 | 145 | none |

`(24,7,73)` alone has `ρ₂=1.17>1.1` and `κ₄/σ⁴=4.52`. Next kurtosis
`(18,6,19)` at 2.66 is max-OK.

**Dual `R₄=(Σ|A|⁴)^{1/4}/(Σ|A|²)^{1/2}` does not mark SOFT_B** (0.245, same as
liquids). The spike is a **site-moment / phase-alignment** phenomenon, not
dual power concentration in `|A|`.

Crude Bonami `(q−1)^{m/2}` with `m=7..16` is exponentially useless — the
histogram coordinate is not a raw degree-`m` cube function with that HC
constant.

---

## 3. Sharpened lemma  [OPEN]

**(HC₂).** For prize cells with `F<0.9` except `{(24,7,73)}`,

    κ₄(G)  ≤  3 (F λ)²
    (equivalently ρ₂ ≤ 1.1, empirically; or ≤1 with a smaller certified set).

**(Cor, k=2 Markov).** `N̄−λ ≤ (N_z m₄)^{1/4} = ρ₂ √2 · σ · N_z^{1/4}`.
This alone is weaker than pois (`N_z^{1/4}` vs `√log N_z`); still need
either higher-`k` HC (full HC½) or a better max inequality. So HC₂ is
necessary progress (controls the soft spike) but **not sufficient alone**
for pois — keep full HC½ / optimize `k∼log N_z` as in `c1_hypercontractive.md`.

---

## 4. Reconnect to the old (B) program

Classical Taylor-(B) asked `κ₄/λ = O(λ/log p)` to feed a windowed L4⇒max
implication. That normalization mixes density into the threshold and failed
at ★ / SOFT_B for structural reasons.

The HC-normalized target `κ₄/(Fλ)² = O(1)` is:

- dimensionless and density-stable;
- exactly `ρ₂`;
- directly the soft-spike detector (`4.52` vs liquids `≲0.3`);
- compatible with proving HC via the same axis/M Plancherel expansions
  used for κ₄, but measuring the right ratio.

**P0 refinement:** prove `κ₄ ≤ 3 F² λ²` for `F<0.9` off `(24,7,73)`, using
M/Q decompositions + Newton on dual orbits; then lift to general `k` by
hypercontractive bootstrap or U-stat arguments.

---

## 5. Proof avenues (ordered)

1. **Express κ₄ via dual.** Expand `Σ(G−λ)⁴` in `A` (4-fold correlations).
   Bound under `F<0.9` using Weil on mixed character sums. Hard but native.

2. **U-statistic HC.** `G(s)` counts m-subsets mapping to `s`; variance and
   κ₄ have closed combinatorial formulae (Hoeffding decomposition). Serfling
   / incomplete U-stat moment bounds.

3. **Bootstrap from HC₂ to HC½.** If ρ₂≤1.1 and the field is log-concave or
   satisfies a Poincaré inequality, higher ρ_k stay bounded — check empirically
   whether ρ₂≤1.1 ⇒ C_*≤1.5 (almost: SOFT is the only ρ₂>1.1 in F<0.9).

Check: among F<0.9, is `ρ₂≤1.1 ⇒ C_*≤1.5` always? Yes vacuously on census
(only SOFT has ρ₂>1.1, and it has C_*=1.5). Among ρ₂≤1.1, max C_* is next
cells ~1.38–1.49 still ≤1.5. So **empirically HC₂ cut already implies the
C_*≤1.5 max certificate** on this band.

---

## 6. Status

| claim | status |
|---|---|
| ρ₂ ↔ κ₄/σ⁴ identity | **[DERIV+EMP]** |
| `ρ₂≤1.1 ∧ F<0.9 ⇒ N̄≤pois` | **[EMP]** (160/161 cells) |
| dual R₄ separates SOFT | **[REFUTE]** |
| crude Bonami degree-m | **[REFUTE]** as stated |
| prove `κ₄≤3 F²λ²` (HC₂) | **[OPEN] P0** |
| lift HC₂ → pois (higher k / bootstrap) | **[OPEN]** |

C1 [OPEN].
