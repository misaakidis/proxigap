# C1 remaining lemmas (emp → prove)

*2026-07-24. After Soft fingerprint + lift split. C1 [OPEN].*

Certificate target:

```text
dens≥6, F<0.9  ⟹  N̄ ≤ poisMax,   except Soft = (24,7,73).
```

Emp chain (all mid-band ops≤2e8–5e8, 0 holes where claimed):

```text
N̄≤pois  ←  κ₄/σ⁴≤3  ←  E₄¹≤3  ←  W≤2.2 ∧ Δ_amp≤1.05
                ↑ Soft unique κ₄>3     ↑ Soft unique W>2.2 (idx=3)
                                       ↑ Soft unique c111d>2
```

## Lemmas still needed

| # | statement | emp status | attack |
|---|---|---|---|
| **L1** Soft Exc | dens≥6 mid ∧ (`κ₄>3` ∨ `W>2.2`∧idx=3 ∨ `c111d>2`) ⇒ Soft | unique through ops≤5e8 / idx-3 n≤60 | finite check + dens decay |
| **L2** Ladder idx≥4 | dens≥6 mid ∧ idx≥4 ⇒ `W≤2.2` (emp max≈1.0) | solid | Weil avg of ≥4 twisted two-term sums |
| **L3** Ladder idx=2 | dens≥6 mid ⇒ HC₂ (even if `W` reheats) | `Δ_amp`/`c111d` save | or bound `W` |
| **L4** Ladder idx=3 | dens≥6 mid ∧ (n,p)≠(24,73) ⇒ `W≤2.2` | Softish only Soft | Soft = `P²R` / ΔPR spike |
| **L5** Lift | `W≤2.2` ⇒ `E₄¹≤3` via `Δ_amp≤1.05` or `c111d≤1.75` | 0 holes; liquid tight | bound `⟨(π₁^m)³,δw e^{iθ}⟩` |
| **L6** Dual | `E₄¹≤3` ⇒ `κ₄≤3` | 0 holes | dual identity / Newton |
| **L7** HC₂→max | `κ₄≤3` ∧ `F<0.9` ⇒ `N̄≤pois` | Soft unique violator | existing `C_*` |

## Prefer order

1. **L1+L4** as finite Soft (already almost closed).
2. **L2** (largest emp room).
3. **L5** (liquid margin 0.35 on E₄¹).
4. **L6–L7** (closer to existing dual work).

Do not reopen Soft microscopy. Scripts: `c1_exc_lift_verify.py`,
`c1_lift_c111d.py`, `c1_index3_soft_unique.md`.
