# E₄¹ bound probes — Soft needs many-orbit |B|×π₁ interference

*2026-07-24. Script: `experiments/c1_e41_bound.py`.
Parent: `c1_pi2_unlock.md`. C1 [OPEN].*

---

## 1. Target

Prove mid-band `F<0.9`, dens≥6, off Soft:

```text
E₄¹ = E₄( |B_M| exp(i m arg π₁) )  ≤  3.
```

Empirically Soft is the unique violator (`E₄¹=4.34`).

---

## 2. What does **not** explain Soft  [EMP / REFUTE]

| probe | Soft | liquid `(24,8,73)` | separates? |
|---|---|---|---|
| dual IPR of `|B|` | 0.090 | 0.094 | **no** |
| `E₄¹` with **flat** `|B|`, π₁ phases | **−0.12** | 0.46 | Soft *cancels* when mass flattened |
| top-4 orbits only `E₄¹` | 1.21 | 1.38 | both subcritical |
| `corr(log\|B\|, log\|π₁\|^m)` | 0.72 | 0.70 | **no** |
| MC `wcos` of `m Σ arg π₁` on random quads | unstable | unstable | **no** (do not use) |
| all-phase-0 `|B|` Wick `E₄_abs` | ~80 | ~68 | useless maj |

So Soft is **not**: dual mass concentration, pure π₁-phase geometry, leading-Newton
magnitude lock of `|B|`, or a 1–4 orbit phenomenon.

---

## 3. What Soft is  [EMP]

- Full-plane `E₄¹=4.34`; needs **≳8** top orbits to approach that
  (top8≈3.33, top16≈3.31). Liquid top8≈3.08 but full `E₄¹` only 2.65 —
  residual orbits **cancel** for liquid, **add** for Soft.
- Soft = constructive many-orbit interference of `|B|e^{im arg π₁}` on
  additive M-quadruples; liquid = same ingredients with cancelling residual.

`corr(E₄¹, top4_E₄¹)≈0.59` on mid-band — partial, not a certificate.

---

## 4. Analytic shape for P0

Write `w_ξ = |B_ξ|`, `θ_ξ = m arg π₁(ξ)` (orbit-constant under
`(u,v)↦(λu,λ²v)`). Then

```text
S₄¹ = Σ_{ξ₁+ξ₂+ξ₃+ξ₄=0} w₁w₂w₃w₄ exp(i(θ₁+θ₂+θ₃+θ₄)).
```

Need `S₄¹ ≤ 6 S₂²` off Soft (`E₄¹≤3 ⇔ S₄¹≤6 S₂²`).

Proof route (not |B|-IPR):

1. Expand `w_ξ = |e_m(ξ)|` via Newton; split `w = w^{(1)} + δw` with
   `w^{(1)}=|π₁|^m/m!`.
2. Bound the pure-`w^{(1)}` form using Weil `|π₁|≲2√p` and additive
   structure of `arg π₁` on M (may be ≤3 automatically — Soft’s flat
   `|B|` trial already ≤0).
3. Soft excess lives in **cross terms** `w^{(1)}`–`δw` and `δw`–`δw`
   with π₁ phases — i.e. where `|e_m|` deviates from leading while
   **keeping** π₁ phase. Control those cross forms under `F<0.9`.

This matches empirics: flat `w` kills Soft; full `w` with π₁ phase creates it.

---

## 5. Status

| claim | status |
|---|---|
| Soft unique `E₄¹>3` | **[EMP]** |
| Soft = IPR / flat-π₁ / top-4 / `|B|~|π₁|^m` | **[REFUTE]** |
| Soft = many-orbit `|B|×π₁` interference | **[EMP]** |
| prove `S₄¹≤6 S₂²` via Newton split | **[OPEN] P0** |

C1 [OPEN].
