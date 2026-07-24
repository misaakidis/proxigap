# Newton truncation — π₂ unlocks liquids; Soft stays locked

*2026-07-24. Script: `experiments/c1_newton_truncation.py`.
Parent: `c1_newton_ustat.md`. C1 [OPEN].*

---

## 1. Setup

`B_ξ = e_m(ω)`, `p_k = Σ_a ω_a^k = π_k(ξ)`. Newton–Girard truncation
`e_m^{(r)}` uses only `p_1,…,p_r`. Leading term:

```text
e_m^{(1)} = p_1^m / m!     (phase = m arg π₁).
```

`E₄^{(r)}` := Wick excess of `|B| · exp(i arg e_m^{(r)})` on M.

---

## 2. Spot: Soft vs liquid neighbor  [EMP — sharp]

| trunc | liquid `(24,8,73)` `E₄^{(r)}` | Soft `(24,7,73)` `E₄^{(r)}` |
|---|---|---|
| actual `E₄ᴹ` | **0.31** | **3.82** |
| r=1 (`π₁` only) | 2.65 | 4.34 |
| **r=2** (+`π₂`) | **0.05** | **2.80** |
| r=3 | 0.18 | **3.67** |

**Mechanism:**

- Liquids: the **π₂ correction alone** kills the bad π₁-majorant Wick
  (`2.65 → 0.05`). Higher terms stay calm.
- Soft: r=2 and r=3 **do not unlock** (`2.80`, `3.67` still ≫ 3). Soft is
  stable under low-order Newton truncation — a genuine π₁-dominated lock,
  not a missing single `p₂` magnitude effect.

Mass-weighted `|p₂|/|p₁|²` Soft/liq ≈ **0.134 / 0.125** (same). So the
unlock is **angular** (how `p₂` sits relative to `p₁` in Newton), not
`|p₂|` size. `|p₁|/√p` also matched (~0.95).

hiC `(22,11,89)`: r=1 fails to explain (`E₄¹≈−0.09` vs `11.63`); r=2
gives `4.70` — different disease.

---

## 3. Census lock1  [EMP]

Among mid-band `F∈[0.15,0.9)` (114 cells), `lock1` =
`(close(E₄ᴹ,E₄¹)<0.35) ∧ (E₄ᴹ>3)` hits **only Soft**.
`|p₁|`, `|p₂|/|p₁|²` do not correlate with `E₄ᴹ` (corr ≈ 0.2 / 0.0).

---

## 4. Lemma sketch (P0)

**(π₂-unlock).** For dens≥6, `F<0.9`, M-band, off Soft: the Newton
remainder after `p₁`,

```text
δe := e_m − p₁^m/m! ,
```

has argument such that `|B| e^{i arg(e_m)}` is Wick-bounded whenever
`|B| e^{i m arg p₁}` is not — already at the `p₂` term in the Girard
expansion, except at classified alignments.

Equivalent certificate form:

```text
E₄^{(2)} ≤ 3    ⇒    (empirically) E₄ᴹ ≤ 3 off Soft;
Soft: E₄^{(2)} ≰ 3.
```

Need: Weil control of `(p₁,p₂)` on M dual orbits + phase of the
degree-2 Newton polynomial in `(p₁,p₂)`, folded by `μ_n`-scaling.

---

## 5. Status

| claim | status |
|---|---|
| Soft = unique lock1 mid-band | **[EMP]** |
| liquid unlock at Newton r=2 | **[EMP]** |
| Soft stable through r=3 | **[EMP]** |
| unlock ≠ `|p₂|` magnitude | **[EMP]** |
| prove π₂-unlock off Soft | **[OPEN] P0** |

C1 [OPEN].
