# SOFT_B (24,7,73) — M-heavy off-axis orbit, not ★-type

*2026-07-24. Script: `experiments/softb_2473_diagnose.py`.
Parent: `c1_rethink_midband.md`. C1 [OPEN].*

---

## 1. Why this cell matters

Mid-band condensation list had one **F<1** member:

| cell | dens | F | Taylor-(B) | N̄/poisMax |
|---|---|---|---|---|
| **(24,7,73)** | 7.6 | **0.64** | FAIL (κ₄/λ=121 vs need 16) | **1.048** |
| ★(32,8,97) | 122 | 0.76 | FAIL | **0.988 ≤ 1** |

Same certificate shape as Exc_B (Fano OK, Taylor fails), but **max breaks**.
Cannot be absorbed as “L4 exception with max still OK.”

---

## 2. Structural diagnosis  [EMPIR]

| | (24,7,73) | (24,8,73) liquid | (24,12,73) liquid | ★(32,8,97) |
|---|---|---|---|---|
| Q | **0.018** | 0.017 | 0.016 | **0.618** |
| M | **0.627** | 0.531 | 0.326 | 0.142 |
| max geometry | **off-axis** μ₂₄-orbit | off-axis orbit | **s₂=0** orbit | **s₂=0** orbit |
| # at N̄ | 24 = n | 24 | 24 | 32 |
| axis m₄ share | **0** | 0.03 | 0.19 | 0.56 |
| L_max (A coset) | 0.27 | 0.27 | 0.26 | **1.93** |
| N̄/pois | **1.048** | 0.884 | 0.917 | 0.988 |

**Disease ≠ ★.** ★ is Q-heavy quadratic-axis / η / L≈1.93. (24,7,73) is
**M-heavy** (mixed `u,v≠0` mass), with κ₄ and max driven by an **off-axis**
full μ_n-orbit under

    (s₁,s₂) ↦ (λ s₁, λ² s₂),   λ∈μ_n.

Checked: the 24 max sites are exactly one such orbit (`equal=True`); `s₂`
takes 12 distinct nonzero values. Neighbor liquid `(24,8,73)` has the same
off-axis orbit geometry but stays under poisMax.

FALSE condensates also sit on a single μ_n-orbit (on- or off-axis):

| cell | orbit | axis? | F |
|---|---|---|---|
| (24,11,193) | n=24 | off | 2.11 |
| (32,8,353) | n=32 | on s₂=0 | 2.48 |

---

## 3. Consequences  [DERIV]

1. **Unifying max geometry:** in all checked cells, fibre max is attained on
   **exactly one** μ_n-scaling orbit of size n. On-axis = special case s₂=0.
2. **Two mid-band failure modes:**
   - **Fano FALSE** (F≥1), usually N̄>poisMax;
   - **SOFT_B** `(24,7,73)`: F<1, M-dominated, off-axis orbit overflows poisMax.
3. **(A2) M is P0 for mid-band**, not (A1)/Q or ★-style axis η. Bounding mixed
   mass (or the off-axis orbit height) is the lever for `(24,7,73)`.
4. Dense Exc_B={★} stays a max-OK L4 exception; mid-band needs a separate
   Exc_mid list including at least the condensation table in
   `c1_rethink_midband.md`, with `(24,7,73)` as the Fano-OK condensate.

---

## 4. Next

1. Bound / classify off-axis orbit height `max_O G|_O` for M-heavy mid cells.
2. Fano split census: confirm SOFT_B uniqueness of `(24,7,73)` in dens∈[6,18).
3. Do not recycle ★ axis/η/Newton tools as the primary attack here.

C1 [OPEN].
