# Lift margins — `W → E₄¹ → κ₄` (emp close + defect split)

*2026-07-24. Scripts: `experiments/c1_exc_lift_verify.py`,
`c1_soft_arith_close.py`. Parents: `c1_approach_review_ladder.md`,
`c1_index3_soft_unique.md`. C1 [OPEN].*

---

## 1. Soft = unique HC₂ violator  [EMP]

Mid dens≥6, `F∈[0.15,0.9)`, ops≤5e8 (114 cells):

```text
κ₄/σ⁴ > 3  ⟺  Soft = (24,7,73)   (κ₄/σ⁴ ≈ 4.52)
max κ₄ among cool = 2.34 at (22,11,89)
```

Certificate Exc remains that singleton at HC₂ layer through the cert ops band.

---

## 2. Lift hole-free + margins  [EMP]

Ops≤2e8 mid-band (114 cells, 113 with `W≤2.2`):

| implication | holes | cool margin |
|---|---|---|
| `W≤2.2 ⇒ E₄¹≤3` | **0** | max E₄¹ = **2.65** (liquid `(24,8,73)`) |
| `E₄¹≤3 ⇒ κ₄≤3` | **0** | — |
| `W≤2.2 ⇒ κ₄≤3` | **0** | max κ₄ = **2.34** |

Soft layers: `W=2.64`, `E₄¹=4.34`, `κ₄=4.52` (all supercritical).

---

## 3. Defect split (analytic handle)

With `θ = m arg π₁` and flat trial `w¹ = |π₁|^m / m!`:

```text
E₄(w¹ e^{iθ}) = W(m)     identically
E₄¹ = E₄(|B| e^{iθ}) = W(m) + Δ_amp
```

`Δ_amp` = fourth-moment defect from replacing flat `|π₁|^m` by dual amplitude `|B|`.

| cell | W | E₄¹ | **Δ_amp** | κ₄ |
|---|---|---|---|---|
| Soft | 2.64 | 4.34 | **+1.70** | 4.52 |
| liquid | 1.60 | 2.65 | +1.04 | 0.27 |
| cool idx-3 | 0.61 | 0.06 | −0.55 | ok |
| `(36,7,73)` W-hot | 2.97 | 0.81 | **−2.17** | 0.53 |

So:

- Soft is hot at `W` **and** amplitude makes it worse (`Δ_amp>0`).
- High-dens idx-2 `(36,7,73)` is hot at `W` but `|B|` **cools** E₄¹/κ₄
  — why `W>2.2 ⇏ Soft` globally.
- Lift proof can target: on dens≥6 mid-band off Soft,
  `Δ_amp ≤ 3 − W` whenever `W≤2.2` (emp: liquid is tightest,
  `3−W≈1.40 > Δ_amp≈1.04`).

Sharper emp bound on the same band:

```text
W≤2.2  ⇒  Δ_amp ≤ 1.05     (max = 1.043 at liquid; Soft = 1.70)
W≤2.2  ⇒  E₄¹ ≤ 2.65 < 3   (room 0.35 at liquid)
```

Only cool cell with `Δ_amp>1` is liquid `(24,8,73)`.

Newton polarization (ops≤1.5e8 mid-band):

```text
c111d := 4⟨(π₁^m)³, δw e^{iθ}⟩ / S₂(|B|)²   (leading cross)
c111d > 2  ⟺  Soft
cool max c111d = 1.75 (liquid); Soft = 2.57
cool: E₄¹ ≤ W + 1.05     (0 holes at 1.05; liquid = 1.043)
```

So Soft’s lift failure is the same spike: hot `W` **and** `c111d>2`.
Cool lift = bound `c111d` (or `Δ_amp`) under `W≤2.2`.

---

## 4. Proof plan (refined)

1. **Exc (HC₂):** Soft unique `κ₄>3` mid dens≥6 — emp ops≤5e8; keep as
   finite check + optional index≥4 / large-dens decay.
2. **Ladder:** `W(m)≤2.2` off Soft (idx-3 finite Soft; bound elsewhere).
3. **Lift:** `W≤2.2 ⇒ E₄¹≤3` via controlling `Δ_amp = E₄¹−W`
   (Newton split / `|B|/(|π₁|^m)` moments) then `E₄¹≤3 ⇒ κ₄≤3`
   (already dual identity territory).
4. **HC₂→pois:** existing `C_*` path.

Do **not** treat `W>2.2` as Soft globally — use HC₂ or
`dens≥6 ∧ m<cool_k` / idx-3 Softish.

---

## 5. Status

| claim | status |
|---|---|
| Soft unique HC₂ mid dens≥6 ops≤5e8 | **[EMP]** |
| lift hole-free ops≤2e8 + margins | **[EMP]** |
| `E₄(w¹e^{iθ})=W`, Soft = `Δ_amp>0` | **[DERIV]+[EMP]** |
| Soft unique `c111d>2`; cool `Δ_amp≤1.05` | **[EMP]** |
| analytic `c111d` / `Δ_amp` bound | **[OPEN]** next |
| `W≤2.2` off Soft | **[OPEN]** |

C1 [OPEN].
