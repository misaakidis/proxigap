# C1 remaining lemmas (emp → prove) — post rethink

*2026-07-24. After Soft fingerprint + self-averaging rethink.
Parent: `c1_rethink_self_averaging.md`. C1 [OPEN].*

Certificate target (mid-band instance of C1):

```text
dens≥6, F<0.9  ⟹  N̄ ≤ poisMax,   except Soft = (24,7,73).
```

Note: `poisMax = λ + √(2λ log N_z)` is the classical EV scale. This is
**not** THE_RESIDUE `(R)` at `n∼√p`.

Emp chain (optional anatomy in parentheses):

```text
N̄≤pois  ←  (κ₄≤3 ← E₄¹≤3 ← W≤2.2 / c111d) 
         ↑ Soft unique N̄>pois mid-band
```

## P0 (load-bearing)

| # | statement | status |
|---|---|---|
| **P0a** Soft Exc | dens≥6 mid ∧ `N̄>pois` ⇒ Soft | **[EMP]** ops≤5e8; keep finite |
| **P0b** Column SA / EV | Soft = in-column defect; pois=EV uniqueness | scripts `c1_column_sa_ratio.py`, `c1_ev_residual.py` |
| **P0c** Bulk max | dens≥6 mid off Soft ⇒ `N̄≤pois` | emp; prove via EV and/or HC₂→max if needed |

## Optional Exc anatomy (demoted — not P0)

| # | statement | emp | note |
|---|---|---|---|
| L2 | idx≥4 ⇒ `W≤2.2` | maxW≈1.0 | low leverage for C1 |
| L3–L4 | idx=2,3 ladder off Soft | Softish unique | Exc fingerprint only |
| L5–L6 | `W→E₄¹→κ₄` | 0 holes; `c111d>2`⟺Soft | only if HC₂ is bulk path |
| Soft π₁ / `P²R` / Δloo | Soft mechanism | emp | **cut** — diminishing returns |

## Prefer order

1. **P0a+P0b** — Exc uniqueness + column/EV evidence (this rethink).
2. **P0c** — prove bulk `N̄≤pois` (EV direct, or HC₂→max if fourth moments help).
3. Soft Wick L2–L6 only if P0c chooses the HC₂ path.

Do not reopen Soft microscopy. C1 [OPEN].
