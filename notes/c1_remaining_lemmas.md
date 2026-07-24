# C1 remaining lemmas — post rethink + Part I alignment

*2026-07-24. Parents: `c1_rethink_self_averaging.md`, tex Part I §§10–13.
C1 [OPEN].*

## Authoritative target (Part I)

```text
Conj:SA — Exc(2^v;p) ≤ C·8^v   (p≡1 mod 2^v, p≍4^v)
⟺ Rk3(μ_n) ≤ C'n³ at n≍√p
```

with `Rk3=(1/p²)Σ|P|⁶`, `P=Σ_{a∈μ_n}e(ta+ua²)`, `Exc=Rk3−Dk3`.

---

## P0 (load-bearing for Conj:SA)

| # | statement | status / attack |
|---|---|---|
| **P0-SA1** | Quenched `Exc≤C n³` | **[OPEN]** — Conj:SA |
| **P0-SA2** | `Var_p[Exc]/Ē² → 0` (or slow decay) | UNDETERMINED (`variance_of_excess.md`); even-spread only |
| **P0-SA3** | Spectral near-diag of twisted `⟨C_J,C_{J'}⟩` | Part I formulation; beyond extremal barrier |
| **P0-SA4** | Pointwise `max|P|≪√(n log n)` off-axis | emp fit; proves Conj only up to 1-log via interp |

Scripts: `excess_variance.py`, `excess_measure_fit.py`, `c1_part1_sa_snapshot.py`.

---

## Secondary (cousin dens≥6 max certificate)

| # | statement | status |
|---|---|---|
| **P0a** Soft Exc | dens≥6 mid ∧ `N̄>pois` ⇒ Soft | **[EMP]** |
| **P0b** Column SA / EV | Soft in-column; pois≡EV | **[EMP]** scripts |
| **P0c** Bulk max | dens≥6 mid off Soft ⇒ `N̄≤pois` | emp; prove if useful for prize map |

---

## Demoted (Soft Wick anatomy — not Conj:SA)

L2–L6 (`W≤2.2`, `c111d`, `P²R`, idx≥4 Weil): optional Soft fingerprints only.
Do not reopen Soft π₁ microscopy as P0.

---

## Prefer order

1. Part I **P0-SA1–SA4** (true C1 / proximity gate).
2. dens≥6 Soft Exc as parallel emp certificate if needed for mid-band max.
3. Soft Wick only if explicitly chosen for HC₂ path on dens≥6.

C1 / Conj:SA [OPEN].
