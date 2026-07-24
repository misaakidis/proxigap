# Index-3 Soft uniqueness (exhaustive on reachable dens≥6)

**Date:** 2026-07-24  
**Status:** Soft is the unique index-3 dens≥6 Softish cell among all idx-3 pairs with `p≤120` / ops-reachable fibre.

## Census (widened)

All pairs with `(p−1)/n = 3`, even `n∈[12,60]`, `p=3n+1` prime, fibre ops≤5e8:

| (n,p) | m6min | W(m6) | Softish |
|-------|-------|-------|---------|
| (20,61) | 10 | −0.27 | no |
| (22,67) | 8 | 0.61 | no |
| **(24,73)** | **7** | **2.64** | **yes** |
| (26,79) | 7 | 1.30 | no |
| (32,97)…(60,181) | ≤6 | ≤1.45 | **no** |

Closest cool runner-up: `(52,157)` with `W(m6)=1.45`. No ops-skipped dens≥6 cells in range.

**Only Softish cell: `(24,7,73)`.**

Tied to polarization (`c1_index3_polarize.md`): Soft = unique mid-band cell with
`W(P²R^{m−2})>1.5` / `ΔPR≳2.8`.

## Lemma shape (emp → prove)

```text
(index=3) ∧ (dens≥6 at m) ∧ (W(m)>2.2)  ⟹  (n,m,p)=(24,7,73)
```
(machine-checked for even `n≤60`, ops≤5e8).

**Caveat (do not overclaim globally):** `W>2.2` alone is **not** Soft/HC₂
outside index-3 / near-threshold dens. Counterexample:
`(36,7,73)` (idx=2, dens≈183, F≈0.19) has `W≈2.97` but `κ₄/σ⁴≈0.53`
(`hc2_ok`). Soft Exc remains the unique mid-band **HC₂ violator**;
the load-bearing Soft predicate is still `κ₄>3` / `m<cool_k`, with `W`
as a useful index-3 near-threshold fingerprint.

Lift direction (ops≤1e8, mid `F`, dens≥6, `n≤38`):  
`W≤2.2 ⇒ κ₄≤3` has **0 holes**; Soft unique for `W>2.2 ∧ κ₄>3`.

Proof routes:

1. **Finite check** on idx-3 pairs (above) + dens/ops cutoff.
2. **Structural:** bound `W(P²R^{m−2})≤1.5` unless `(n,p)=(24,73)`.

## Files

- `experiments/c1_index3_polarize.py`, `c1_soft_P2R_driver.py`
- `notes/c1_index3_polarize.md`, `c1_soft_arith_close.md`
