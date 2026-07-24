# Rethink — Soft ladder vs arithmetic self-averaging (C1)

*2026-07-24. Corrects Soft/Wick P0 relative to proximity-gaps goal.*

---

## 1. What C1 is

**Arithmetic self-averaging:** for fixed disorder (prime / generator),
quenched `Λ_max = max_z G(z)` tracks the annealed scale, up to a sparse
classified Exc family — the gate for proximity / list past Johnson
(`THE_RESIDUE.md`, `glass_reading_of_self_averaging.md`).

The dens≥6 Soft certificate is a **finite mid-band instance** of that shape:

```text
N̄ ≤ poisMax  except Soft=(24,7,73)   under F<0.9
```

It is **not** THE_RESIDUE `(R)` at critical `n∼√p`, and it does **not**
remove the annealed→quenched `log n` / `log p` union factor
(`self_averaging_gate_after_two_tracks.md`).

```text
Proximity / list past Johnson
  → C1 self-averaging (quenched tracks annealed)
       → THE_RESIDUE (R) at n∼√p          [OPEN, prize-facing]
       → dens≥6 max≤pois + Exc           [emp almost closed]
            → Soft Wick / π₁ / c111d     [Exc anatomy only]
```

---

## 2. Soft/Wick: help vs drift

| Work | Helps C1? | Why |
|---|---|---|
| Soft = unique `N̄>pois` mid dens≥6 | **Yes** | Exc classification |
| Soft = unique `κ₄>3` / `c111d>2` | weakly | why Soft fails HC₂; optional |
| Prove `W≤2.2` via Weil / `P²R` / idx≥4 | **low leverage** | sufficient fingerprint ≠ quenched=annealed |
| Lift `W→E₄¹→κ₄` | medium | only if HC₂→max is the bulk proof |
| Soft π₁ / Δloo / Fourier gadgets | **drift** | past diminishing returns |

**Does Soft/Wick close the gap?** No. It closes (emp) a dens≥6 max
certificate with one Exc. The prize-facing gap remains mean→max on fibres
for one `p`.

---

## 3. Prefer measuring (C1-native)

1. **Column SA ratio:** fix even `n`, dens-eligible `m`, vary `p≡1 (mod n)`;
   plot `N̄/λ` and `N̄/pois`. Soft should be an in-column defect.
2. **EV residual:** Soft unique for `N̄ > λ+√(2λ log N_z)`? (Note: current
   `poisMax` *is* that EV formula — report margins / uniqueness.)
3. **Skip:** Soft polarization, `W(P²R)`, idx≥4 Weil unless EV/HC₂→max is
   chosen as the bulk proof.

---

## 4. P0 (updated)

1. Finite Soft Exc uniqueness for `max≤pois` (keep; no new Soft gadgets).
2. Column SA + EV evidence scripts (this rethink).
3. Only then HC₂→max if fourth-moment control is needed for the bulk.

Demote Soft Wick lemmas L2–L5 to **optional Exc anatomy**.

Scripts: `experiments/c1_column_sa_ratio.py`, `c1_ev_residual.py`.

## 5. Measurement snapshot (ops≤2e8 mid-band)

**Column SA** (`c1_column_sa_ratio.py`): Soft unique Exc (`N̄/pois=1.0475`).
On `n=24`, Soft is the only cell with `N̄>pois`; liquid `(24,8,73)` is
0.884. Other columns max `N̄/pois ≤ 0.999` (tightest cool: `(32,11,449)`).
Soft is an **in-column defect** on the `n=24` class.

**EV residual** (`c1_ev_residual.py`): `poisMax` ≡ classical EV
`λ+√(2λ log N_z)`. Soft unique violator. Looser `loglog` scale has **48**
violators — Exc policy must stay at full `log N_z`, not loglog. Cool max
`N̄/pois=0.9986` (margin ~1). Soft `N̄/λ=1.586` vs cool max `1.376`.

**Read:** dens≥6 C1 shape holds emp with Soft Exc; next P0 is prove bulk
`N̄≤pois` off Soft (EV / HC₂), not Soft Wick anatomy.

Status: C1 [OPEN].
