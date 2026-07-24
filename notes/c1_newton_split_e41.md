# Newton split — Soft is elevated E₄(π₁ⁿ); unique above 2.2

*2026-07-24. Script: `experiments/c1_newton_split_e41.py`.
Parents: `c1_e41_bound.md`, `c1_pi2_unlock.md`. C1 [OPEN].*

---

## 1. Split  [DERIV + checked]

On M: `w=|B|`, `w¹=|π₁|^m/m!`, `δw=w−w¹`, `θ=m arg π₁`.

```text
Bh = w e^{iθ},   W¹ = w¹ e^{iθ} = π₁^m / m!,   D = δw e^{iθ}.
S₄(Bh) = S₄(W¹) + 4⟨W¹³,D⟩ + 6⟨W¹²,D²⟩ + 4⟨W¹,D³⟩ + S₄(D).
```

Polarization identity holds to `≲1e-13` on mid-band.

---

## 2. Soft vs liquid  [EMP]

| piece | liquid | Soft | Δ |
|---|---|---|---|
| `E₄¹` (full) | 2.65 | **4.34** | +1.69 |
| **`E₄(W¹)=E₄(π₁^m/m!)`** | 1.60 | **2.64** | **+1.04** |
| `E₄(D)` | 0.57 | 0.58 | ~0 |
| cross `/S₂²` | 3.93 | 4.82 | +0.88 |
| of which `4⟨W¹³,D⟩` | 1.75 | **2.57** | **+0.82** |

Soft excess is **not** pure-`δw` (identical). It is elevated **leading
Gauss field** `E₄(π₁^m)` plus elevated `⟨(π₁^m)³, δw e^{iθ}⟩`.

Prior “Soft = only cross” was too strong; refine: Soft = hot `π₁^m`
**and** constructive coupling to `δw`.

---

## 3. Clean Soft detector  [EMP — sharp]

Mid-band `F∈[0.15,0.9)`, 114 cells:

| cut | # | Soft? |
|---|---|---|
| `E₄¹ > 3` | 1 | only Soft |
| **`E₄(π₁^m/m!) > 2.2`** | **1** | **only Soft** |
| `E₄(π₁^m/m!) > 2.0` | 2 | Soft + `(26,7,53)` (E₄¹=1.37 OK) |

So the π₁-only field already isolates Soft at threshold 2.2 — **no `|B|`
needed** for the detector. Full `E₄¹>3` still the certificate target;
`E₄(π₁^m)` is the analytic core.

`corr(E₄¹, E₄(π₁^m)) = 0.60` on mid-band (best single piece).

---

## 4. Refined P0

**(Gauss leading Wick).** dens≥6, mid `F<0.9`, off Soft:

```text
E₄( 1_M · π₁^m / m! )  ≤  2.2
```

(or ≤2.5 with room). Here `π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²))`.

This is a **pure character-sum / Weil** object on M — no fibre `G`, no
`e_m`. Soft `(24,7,73)` is the unique mid-band cell with
`E₄(π₁^m/m!)=2.64>2.2`.

**(Lift).** Under that bound, control cross `⟨(π₁^m)³, δw e^{iθ}⟩` using
`|δw|≤w¹+|B|` Newton remainder to push full `E₄¹≤3`. Empirically Soft’s
cross is also large; off Soft, `E₄(π₁^m)≤2.2` may already force `E₄¹≤3`
(check: only Soft has `E₄¹>3`).

---

## 5. Status

| claim | status |
|---|---|
| polarization split exact | **[DERIV]** |
| Soft δw-Wick same as liquid | **[EMP]** |
| Soft unique `E₄(π₁^m)>2.2` | **[EMP]** |
| Soft = δw-only disease | **[REFUTE]** |
| prove `E₄(π₁^m 1_M)≤2.2` off Soft | **[OPEN] P0** |

C1 [OPEN].
