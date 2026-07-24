# (P1) Newton majorant — formulas, census, certificate limits

*2026-07-24. Script: `experiments/c1_newton_majorant.py`.
Parents: `c1_directions_review.md` (P1), `a1_newton_gauss_S.md`. C1 [OPEN].*

---

## 1. Formulas  [DERIV]

Power sums `π_k(u,v) = Σ_{a∈μ_n} ψ(k(ua+va²))` (plane), or
`π_k = S(kv)` on `Γ=μ_{n/2}` (axis, even `n`). Newton–Girard gives `e_j=B(·,j)`.

Majorant recurrence (all signs positive):

    j ê_j = Σ_{k=1}^j ê_{j−k} |π_k|,     ê_0=1.     (refined)

Uniform `P=max_k|π_k|`:

    ê_j = [t^j](1−t)^{−P} = C(P+j−1, j).

| object | majorant |
|---|---|
| plane `A=e_m` | `ê_m` |
| axis `A=Σ e_j e_{m−j}` | `Σ ê_j ê_{m−j}` (= `C(2P+m−1,m)` if uniform) |
| genfcn form | `[t^m] exp(σ Σ |π_k| t^k/k)` with `σ=1` plane / `σ=2` axis |

Checked: refined ≡ genfcn numerically; uniform closed form matches
`Σ êûni êûni`.

---

## 2. Empirics  [EMP]

| cell | class | axis L | axis L_ref | ratio | plane L_ref | notes |
|---|---|---|---|---|---|---|
| `(24,8,73)` | liquid | 0.27 | **0.33 CERT** | 1.24 | 0.10 CERT | |
| `(24,12,73)` | liquid | 0.26 | **0.75 CERT** | 2.89 | 0.21 CERT | |
| `(32,8,193)` | liquid | 0.63 | 4.47 FAIL | 7.09 | 0.16 CERT | maj too loose on axis |
| `(32,8,257)` | liquid | 1.11 | 2.40 FAIL | 2.17 | 0.05 CERT | |
| `(32,8,97)` ★ | SOFT_B | 1.93 | 2.14 FAIL | **1.11** | 0.22 CERT | banked `P=6.93`, `maj_uni=1.90e5` ✓ |
| `(24,7,73)` | SOFT_B | 0.27 | **0.30 CERT** | 1.12 | 0.09 CERT | **not** in maj-FAIL residue |
| `(24,12,193)` | FALSE | 3.89 | 63 FAIL | 16.2 | 4.55 FAIL | |
| `(32,8,353)` | FALSE | 3.51 | 4.43 FAIL | 1.26 | 0.13 CERT | |
| `(32,10,449)` | softExc | 2.48 | 5.29 FAIL | 2.13 | 0.15 CERT | |
| `(30,10,421)` | softExc | 0.39 | **0.93 CERT** | 2.37 | 0.43 CERT | Exc_max but maj CERT |
| `(28,14,673)` | softExc | 4.31 | 62 FAIL | 14.4 | 0.28 CERT | |

Plane maj beats trivial `C(n,m)` by **~30–270×**. Refined ≪ uniform
(often 5–20× tighter).

---

## 3. Certificate tests — verdict

| hoped use | result |
|---|---|
| Residue of `L_maj>1` = `{★,(24,7,73)}` | **[REFUTE]** — SOFT_B axis/plane CERT; many OK liquids FAIL axis `L_ref` |
| `λ + maj_A` bounds `N̄` | useless (`maj ≫ √(λ log N_z)`) |
| Crude Plancherel `F ≤ M²/(p² λ)` | useless (`F_maj ~ 10¹–10⁴`) |
| Pointwise dual bound beating `C(n,m)` | **[EMP]** holds |
| Tightness at ★ | **[EMP]** refined ratio **1.11** |

So (P1) is a **correct dual majorant**, not yet a fibre-max or Fano
certificate. The directions-review residue test fails because the obstruction
to max is orbit-spike / discrepancy accumulation, not raw Newton size of the
worst dual point (SOFT_B’s dual `L` is liquid-scale).

---

## 4. What this changes for direction

1. **Keep (P1) as lemma infrastructure** — prove
   `|B(j)|≤ê_j(|π|)`, `|A|≤maj`, with Weil `P≲2√p` or exact `|π_k|` from
   Gauss sums. Feeds any later average / L⁴ / discrepancy argument.

2. **Do not expect uniform-P or max-maj alone to close C1 max.** Need either
   - (D2) smaller *effective* `P` from angular discrepancy, or
   - average of `|A|²` over dual orbits (not `max|A|`), or
   - the empirical spike lemma `F<1 ∧ z_max≤4.5 ⇒ N̄≤pois`.

3. **SOFT_B is invisible to axis Newton maj** (CERT) — same lesson as Coh /
   automata: off-axis / orbit-height disease.

---

## 5. Status

| item | status |
|---|---|
| Newton majorant formulas | **[DERIV+EMP]** |
| ★ sanity (`P≈6.93`, maj≈1.9e5 uni / 6.8e4 ref) | **checked** |
| maj as max / Fano certificate | **[REFUTE]** (too loose / wrong residue) |
| next | (D2) discrepancy→effective P, or prove `z_max` spike bound |

C1 [OPEN].
