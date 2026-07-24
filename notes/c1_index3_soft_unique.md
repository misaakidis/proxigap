# Index-3 Soft uniqueness (exhaustive on reachable dens≥6)

**Date:** 2026-07-24  
**Status:** Soft is the unique index-3 dens≥6 Softish cell among all idx-3 pairs with `p≤120` / ops-reachable fibre.

## Census

All pairs with `(p−1)/n = 3`, even `n∈[12,36]`, `p` prime ≤109:

| (n,p) | m6min | W(m6) | first m with W≤2.2 | Softish |
|-------|-------|-------|--------------------|---------|
| (20,61) | 10 | −0.27 | 10 | no |
| (22,67) | 8 | 0.61 | 8 | no |
| **(24,73)** | **7** | **2.64** | **8** | **yes** |
| (26,79) | 7 | 1.30 | 7 | no |
| (32,97) | 6 | −0.15 | 6 | no |
| (34,103) | 6 | 0.64 | 6 | no |
| (36,109) | 6 | 0.00 | 6 | no |
| (12,37),(14,43) | — | — | — | no dens≥6 |

Softish := dens≥6 at some `m` with `W(m)>2.2` before the ladder cools.

**Only `(24,73)`.** Neighbor `(26,79)` also hits dens at `m=7` but `W(7)=1.30≤2.2`.

Tied to polarization (`c1_index3_polarize.md`): Soft = unique mid-band cell with
`W(P²R^{m−2})>1.5` / `ΔPR≳2.8`.

## Lemma shape (emp → prove)

```text
(index=3) ∧ (dens≥6 at m) ∧ (W(m)>2.2)  ⟹  (n,m,p)=(24,7,73).
```

Proof routes:

1. **Finite check** on the 9 idx-3 pairs (above) + argue no larger `p` with
   index=3 and dens≥6 at small `m` can heat (Weil decay of `W` as `p` grows
   at fixed `n`, or dens forces `m` large enough that Wick cools).
2. **Structural:** bound `W(P²R^{m−2})≤1.5` unless `(n,p)=(24,73)`.

For C1 certificate, route 1 + existing cool-gap census (ops≤5e8) may already
suffice as **Exc = {(24,7,73)}** with machine-checked Soft uniqueness.

## Files

- `experiments/c1_index3_polarize.py`, `c1_soft_P2R_driver.py`
- `notes/c1_index3_polarize.md`, `c1_soft_arith_close.md`
