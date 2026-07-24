# Rethink — Soft ladder vs arithmetic self-averaging (C1)

*2026-07-24. Corrects Soft/Wick P0 relative to proximity-gaps goal.
Aligned with **tex Part I** (`tex/sections/10`–`13`) and Hamiltonian notes.*

---

## 1. What C1 is (Part I, authoritative)

**Arithmetic self-averaging** ([`tex/sections/13-self-averaging-conjecture.tex`](../tex/sections/13-self-averaging-conjecture.tex), Conj.~SA):

```text
Exc(2^v; p) ≤ C · 8^v
  for p ≡ 1 (mod 2^v),  p ≍ 4^v
⟺  Rk3(μ_n) ≤ C' n³   at critical density n ≍ √p.
```

Formulas ([`10-system-and-decomposition.tex`](../tex/sections/10-system-and-decomposition.tex)):

```text
P(t,u) = Σ_{a∈μ_n} e^{2πi (ta+ua²)/p}          (= π₁ of Soft notes)
Rk3(μ_n) = (1/p²) Σ_{t,u} |P(t,u)|⁶
         = #{(a,b)∈μ_n³×μ_n³ : Σa=Σb, Σa²=Σb²}
Dk3(n) = 6n³ − 9n² + 4n                         (diagonal, exact)
Exc(n;p) = Rk3 − Dk3                            (non-diagonal; char-0 vanishes)
```

Annealed ([`12-annealed-theorems.tex`](../tex/sections/12-annealed-theorems.tex)):
`Ē_v = avg_p Exc ≍ n² = N₃` (random prediction); Conj asks only the weaker
quenched `Exc ≤ C n³`.

**Spectral formulation** (related, not equivalent): twisted sums
`T_j(t) = Σ_{a∈μ_n} χ^j(a) e(a+ta²)`; near-diagonal second moment of
correlations `⟨C_J, C_{J'}⟩` over admissible multi-indices.

**Boundary** ([`11-boundary.tex`](../tex/sections/11-boundary.tex)): pointwise route
`Rk3 ≤ (max|P|)² · Rk2` needs `max|P| ≪ √n`; emp off-axis
`max|P| ≈ √(n log n)` ⇒ `Rk3 ≪ n³ log n` (one-log loss). Second+fourth+max
alone cannot prove Conj (extremal barrier).

**Hamiltonian** ([`notes/our_hamiltonian.md`](our_hamiltonian.md)):
`H(δ)=Σ_{j≤w}|S_j(δ)|²`; collisions = ground states; `Λ_max` = ground-state
degeneracy. C1 = that degeneracy self-averages over prime disorder.

**List link** ([`20-list-and-fiber.tex`](../tex/sections/20-list-and-fiber.tex)):
`Σ_z (#fibre_3(z))² = Rk3/36 + O(n²)` — so `Rk3 ≪ n³` controls the
**second moment** of `m=3` fibres, not `max_z` at general `m`.

---

## 2. dens≥6 Soft certificate — cousin, not Conj:SA

```text
N̄ ≤ poisMax  except Soft=(24,7,73)   under F<0.9, dens≥6
```

| | Part I Conj:SA | Soft dens≥6 max |
|---|---|---|
| Object | `Exc(n;p)` / `Rk3` | `N̄ = max_z G_m(z)` |
| Density | `n ≍ √p` (critical) | dens≥6 mid-band |
| Statistic | 6th moment of `P=π₁` | max fibre height |
| Soft Wick `W(π₁^m)` | same `P`, wrong use | Exc anatomy only |

Soft/Wick accidentally touched Part I’s spectral field `P=π₁`, but for
fibre-max kurtosis — **not** `Exc` / `Rk3`. It does **not** close Conj:SA
or remove the one-log residual of the pointwise route.

```text
Proximity / list past Johnson
  → C1 = Conj:SA  Exc≤C n³ / Rk3≤C'n³     [OPEN — Part I]
       → Var_p[Exc] / spectral near-diag   [Part I remarks]
       → dens≥6 max≤pois + Soft Exc        [emp cousin; secondary]
            → Soft Wick / c111d            [cut — diminishing returns]
```

---

## 3. Soft/Wick: help vs drift

| Work | Helps Conj:SA? | Why |
|---|---|---|
| Soft = unique `N̄>pois` mid dens≥6 | weakly (cousin Exc) | mid-band max certificate only |
| Soft = unique `κ₄>3` / `c111d>2` | no | HC₂ anatomy |
| Prove `W≤2.2` / `P²R` / idx≥4 | **no** | wrong theorem |
| Soft π₁ gadgets | **drift** | `P` matters as `\|P\|⁶`, not Wick of `P^m` |

---

## 4. Prefer measuring (C1-native = Part I)

1. **`Exc(n;p)/n³` column** (primary): `p≡1 (mod n)`, `p∈[n²,4n²]`;
   scripts already exist — `experiments/excess_variance.py`,
   `excess_measure_fit.py` (`R3_excess`). Snapshot:
   `experiments/c1_part1_sa_snapshot.py`.
2. **`Var_p[Exc]/Ē²`** (Part I remark): Chebyshev almost-all path; status
   UNDETERMINED (`notes/variance_of_excess.md`) — do not fake SA from
   biased sampling.
3. **Pointwise EV of `P`:** confirm `max_{t,u≠0}|P| / √(n log n) → O(1)`;
   closes Conj only up to the known one-log interpolation loss.
4. **dens≥6 `N̄/pois`:** secondary cousin certificate
   (`c1_column_sa_ratio.py`, `c1_ev_residual.py`). Soft = in-column defect.

**Skip:** Soft polarization, `W(P²R)`, idx≥4 Weil as P0.

---

## 5. P0 (updated)

1. **Part I:** control quenched `Exc` (variance route and/or sixth-moment /
   spectral near-diag beyond the extremal barrier).
2. dens≥6 Soft Exc uniqueness for `max≤pois` (keep as parallel emp certificate).
3. Soft Wick L2–L5 demoted to optional Exc anatomy.

---

## 6. Measurement snapshots

### dens≥6 cousin (ops≤2e8 mid-band)

**Column SA** (`c1_column_sa_ratio.py`): Soft unique Exc (`N̄/pois=1.0475`);
in-column `n=24` defect; other columns ≤0.999.

**EV residual** (`c1_ev_residual.py`): `poisMax≡EV`; Soft unique; loglog has
48 violators — keep full `log N_z`.

### Part I Conj:SA (`c1_part1_sa_snapshot.py`, critical window)

| v | n | mean/n³ | max/n³ | relvar | hit |
|--:|--:|--------:|------:|------:|----:|
| 4 | 16 | 0.012 | 0.141 | 9.86 | 0.13 |
| 5 | 32 | 0.029 | 0.141 | 1.95 | 0.39 |
| 6 | 64 | 0.013 | 0.281 | 11.2 | 0.30 |
| 7 | 128 | 0.005 | 0.040 | 3.52 | 0.40 |

`max Exc/n³` stays O(1) on this sample (Conj-shaped); `mean/n³` small;
`relvar` not clearly →0 (see `variance_of_excess.md`).

Status: C1 / Conj:SA **[OPEN]**. dens≥6 Soft certificate emp-ready as cousin.
