# π₂-unlock census — E₄¹>3 is Soft; π₂ cures liquids

*2026-07-24. Script: `experiments/c1_pi2_unlock.py`.
Parents: `c1_newton_truncation.md`, `c1_newton_ustat.md`. C1 [OPEN].*

---

## 1. Closed form  [DERIV]

Newton truncation at `p_{j>2}=0` is the exponential formula

```text
e_m^{(2)} = [t^m] exp(p₁ t − p₂ t²/2)
          = Σ_{k=0}^{⌊m/2⌋} (−p₂/2)^k / k! · p₁^{m−2k} / (m−2k)!.
```

Checked vs Girard recurrence. Leading piece `e_m^{(1)}=p₁^m/m!`.
Write `ζ = p₂/p₁²`; the unlock is the phase of `e^{(2)}/e^{(1)}` as a
series in `ζ`.

---

## 2. Soft vs liquid  [EMP]

| | liquid `(24,8,73)` | Soft `(24,7,73)` |
|---|---|---|
| `E₄ᴹ` | 0.31 | **3.82** |
| `E₄¹` (π₁ phase) | 2.65 | **4.34** |
| `E₄²` (π₁+π₂ phase) | **0.05** | 2.80 |
| mass `|Δφ|=|arg e²−arg e¹|` | 1.23 | 1.06 |
| `Re ζ` | −0.008 | −0.008 |

π₂ **cures** the liquid π₁-majorant (`2.65→0.05`). Soft only
**partially** cools (`4.34→2.80`); actual `E₄ᴹ` stays on the π₁ lock.

`Re ζ` / `|ζ|` do **not** separate Soft vs liquid — unlock is not a
mean-`ζ` shift on M.

---

## 3. Mid-band census (114 cells, `F∈[0.15,0.9)`)

| cut | # | who |
|---|---|---|
| **`E₄¹ > 3`** | **1** | **only Soft** |
| `E₄² > 3` | 3 | `(22,11,89)`, `(26,7,79)`, `(20,10,41)` — all **κ₄/σ⁴≤2.34**, N̄/pois≤0.91 |
| `unlock` (`E₄¹>3∧E₄²≤3`) | 1 | Soft (partial) |

So the Soft detector simplifies to:

```text
E₄( |B_M| · exp(i m arg π₁) )  >  3
```

— no need for `close(E₄ᴹ,E₄¹)`. The three `E₄²>3` cells are a
**different** (HC₂-safe) π₂ artifact; ignore for Soft classification.

`corr(E₄ᴹ, E₄²)=0.88` (tracks site excess); `corr(E₄ᴹ, E₄¹)=0.14`.

---

## 4. Refined P0

**(π₁-majorant bound).** dens≥6, mid `F<0.9`, off `(24,7,73)`:

```text
E₄¹ := E₄( |B_M| e^{i m arg π₁} )  ≤  3.
```

Empirically equivalent to HC₂ on this band (Soft is the unique violator of
both). Liquids with elevated but subcritical `E₄¹` (e.g. 2.65) are then
finished by π₂ (`E₄²≲1`).

**(π₂-unlock, secondary).** When `E₄¹` is large but ≤3, the `ζ`-series
rotates the phase enough that `E₄²≤3` and actual `E₄ᴹ≤3`. Soft is the
alignment where this rotation fails to pull actual `arg B` off `m arg π₁`.

Analytic inputs: Weil on `(π₁,π₂)` for mixed `ξ∈M`, dual-orbit fold,
explicit `e_m^{(2)}(ζ)` phase.

---

## 5. Status

| claim | status |
|---|---|
| `e_m^{(2)}=[t^m]exp(p₁t−p₂t²/2)` | **[DERIV]** |
| liquid cured at r=2 | **[EMP]** |
| Soft unique with `E₄¹>3` | **[EMP]** |
| Soft detector needs `close(·)` | **[WEAKEN]** — `E₄¹>3` enough |
| mean `ζ` Soft separator | **[REFUTE]** |
| prove `E₄¹≤3` off Soft | **[OPEN] P0** |

C1 [OPEN].
