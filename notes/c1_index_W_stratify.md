# Index stratification of `W(m)` — danger is index ≤ 3

*2026-07-24. Mid dens≥6, `F∈[0.15,0.9)`, ops≤2e8. C1 [OPEN].*

---

## Census

| index | #cells | max W | W>2.2 |
|------:|-------:|------:|------:|
| 2 | 6 | 2.12 `(26,7,53)` | **0** |
| **3** | 18 | **2.64 Soft** | **1 = Soft** |
| 4 | 16 | 0.94 | 0 |
| 5 | 15 | 0.60 | 0 |
| ≥6 | 59 | ≤1.00 | 0 |

```text
index ≥ 4  ⇒  W(m) ≤ 1.01 < 2.2     [EMP, this band]
index = 2  ⇒  W(m) ≤ 2.12 < 2.2     [EMP, ops≤2e8 mid]
index = 3  ⇒  W>2.2  ⟺  Soft        [EMP; widen n≤60 in c1_index3_soft_unique]
```

Caveat: at larger ops, idx-2 can have `W>2.2` with cool κ₄
(e.g. `(36,7,73)`). Ladder for HC₂ still only Soft fails.

---

## Proof reduction

To get `W≤2.2` off Soft on the prize mid-band:

1. **Index ≥ 4:** prove `W(m)≤2.2` (room to 1.0 emp; checked maxW=1.004
   on ops≤1.5e8 mid). More characters in `π₁=(1/idx)Σ G_χ` → averaging;
   Weil/Deligne on fourth moments of many twisted two-term sums.
2. **Index = 2:** prove `W≤2.2` on dens≥6 mid ops-band, or accept that
   HC₂ survives via negative `Δ_amp` / `c111d` when `W` reheats.
3. **Index = 3:** Soft unique Softish (finite `n≤60`); Soft =
   `ΔPR` / `P²R^{m−2}` / `c111d>2` spike.

Lift (`c1_lift_margins.md`) then converts `W≤2.2` → HC₂ off Soft.

---

## Status

| claim | status |
|---|---|
| idx≥4 cool on mid ops≤2e8 | **[EMP]** |
| idx=3 Soft unique Softish | **[EMP]** |
| analytic idx≥4 `W` bound | **[OPEN]** P0 |
| idx=2 HC₂-safe when W-hot | **[EMP]** via `Δ_amp<0` |

C1 [OPEN].
