# Index-3 Soft = principal–residual interference spike

**Date:** 2026-07-24  
**Status:** Soft uniquely maxes Δloo and ΔPR among idx-3 mid-band. Emp-sharp Soft certificate.

## Setup

Index = `(p−1)/n = 3` ⇒ three characters `χ₀,χ₁,χ₂` trivial on `μₙ`, and

```text
π₁ = (G₀ + G₁ + G₂)/3 = P + R,
P = G₀/3,   R = (G₁ + G₂)/3.
```

Galois: `G₂(u,v) = conj(G₁(−u,−v))` (checked ∞-norm ~1e-12).

Polarize / leave-one-out:

```text
W_loo(ℓ) := E₄( ((Σ_{j≠ℓ} Gⱼ)/3)^m / m!  on M )
Δloo     := W(π₁^m) − mean_ℓ W_loo(ℓ)
ΔPR      := W(P+R) − W(R)     # principal perturbs residual
```

Script: `experiments/c1_index3_polarize.py`.

## Correction — earlier “W≈W(R)” was a bug

`c1_subgroup_projector.py` scaled principal by `1/n` instead of `1/index`.
For Soft that made “residual” ≈ π₁, so `W(R)≈W` spuriously.
Correct split (Soft m=7):

| field | W |
|-------|---|
| π₁ = P+R | **2.64** |
| R alone | **−0.12** (cool) |
| P alone | 17.5 (hot, ~34% L² mass) |
| **ΔPR** | **+2.76** |

Soft heat is **not** native to the residual; tiny-mass principal **perturbs** a cool residual into a hot field.

## Soft vs cool (m=7, idx=3)

| tag | cell | W | WR | **ΔPR** | **Δloo** |
|-----|------|---|----|---------|----------|
| Soft | (24,7,73) | **2.64** | −0.12 | **+2.76** | **+4.76** |
| cool | (22,7,67) | −0.59 | −0.21 | −0.38 | +1.47 |
| liq | (24,8,73) | 1.60 | +0.62 | +0.99 | +3.58 |
| coolb | (26,7,79) | 1.30 | −0.16 | +1.47 | +3.26 |

Leave-one-out W is ~−2 everywhere — dropping any `G_ℓ` kills Soft heat. Soft needs the full triple.

## Soft uniqueness (emp, ops≤2e8)

Among index-3 cells with dens≳6 and mid `F∈[0.15,0.9)`:

```text
W > 2.2   ⟺   Soft = (24,7,73)
```

Soft also uniquely maxes both **ΔPR** (+2.76) and **Δloo** (+4.76). Next ΔPR is `(22,9,67)` at +1.89.

Even sharper on the driver term alone (ops≤3e8, dens≥6 idx=3):

```text
W( binom(m,2) P² R^{m−2} / m! ) > 1.5   ⟺   Soft
```

Structural reading:

```text
Soft  ⟺  dens≥6 mid-band index-3 cell where principal–residual
         interference ΔPR spikes (~2.8) at the dens-hitting m.
```

Index≥4 Soft-shaped cells absent in census (only `(24,73)` has cool-gap>0). Remaining Soft problem = **bound ΔPR / three-way cross forms at idx=3**.

## Driver degrees (binomial `(P+R)^m`)

Leave-out ΔW by principal degree `k` in `binom(m,k) P^k R^{m-k}/m!`:

| k | Soft ΔW_drop | Soft mass | cool ΔW_drop |
|---|--------------|-----------|--------------|
| 0 (pure R) | +0.40 | 0.05 | +0.15 |
| 1 | +0.63 | 0.32 | **−1.23** |
| **2** | **+1.19** | **0.42** | −0.87 |
| **3** | **+1.49** | 0.18 | −0.07 |
| ≥4 | small | tiny | small |

Soft heat lives in **P²R⁵** and **P³R⁴** (phase-aligned with π₁^m). On cool `(22,67)`, the same low-k mixers are **destructive**.

Fourier of Soft `T₂=P²R⁵`: mild DC spike (~1.5% energy) — **not** Soft-unique
(liquid DC even larger). Soft vs cool separator is full `W(T₂)`, not DC alone.

## Next (ordered)

1. Bound `W(P² R^{m−2})≤1.5` for idx-3 dens≥6 off Soft — Weil / Deligne on
   the 4-linear form of twisted two-term sums `(G₀,G₁,G₂)`, or Soft-unique
   arithmetic of `(n,p)=(24,73)`.
2. Keep `W≤2.2 ⇒ κ₄≤3` lift for the cool chamber (0 holes mid-band).
3. Avoid further Soft microscopy (DC, circ gadgets) unless a bound needs it.

## Files

- `experiments/c1_index3_polarize.py`
- `experiments/c1_soft_P2R_driver.py`
- `experiments/c1_subgroup_projector.py` (fixed `/index` scaling)
- `notes/c1_subgroup_projector.md`
