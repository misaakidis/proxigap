# Subgroup projector — π₁ as index-many twisted two-term sums

*2026-07-24. Script: `experiments/c1_subgroup_projector.py`.
Parent: `c1_lit_map_wick.md`. C1 [OPEN].*

---

## 1. Identity  [DERIV + checked]

Let `H=μ_n ⊂ 𝔽_p^×`, `index=(p−1)/n`. Characters trivial on `H`
(`μ_n ⊂ ker χ`) form a group of order `index`:

```text
χ_ℓ(g^k) = exp(2πi ℓ k / index),   ℓ = 0,…,index−1.
```

Indicator and completion:

```text
1_H(a) = (1/index) Σ_ℓ χ_ℓ(a),
π₁(u,v) = Σ_{a∈H} ψ(ua+va²)
        = (1/index) Σ_ℓ G_{χ_ℓ}(u,v),
G_χ(u,v) := Σ_{a=1}^{p−1} χ(a) ψ(ua+va²).
```

Each `G_χ` is a **full-field** generalized quadratic / two-term exponential
sum (Weil `|G_χ|≲2√p`). Soft has **index=3** ⇒ only **three** summands.

Checked on Soft/liq/idx-3/★/tiny: max `|π₁−rec| ≲ 1e-12` on M.

Galois (idx=3): `G₂(u,v) = conj(G₁(−u,−v))`.

(Caveat: do **not** sum `n` characters of “order | n” — that is the
projector onto nth **powers**, not onto `ker(x↦x^n)=μ_n`.)

---

## 2. Empirics  [EMP] — corrected scaling

Split `π₁ = P + R` with `P = G₀/index`, `R = π₁−P`.
(**Bug fixed:** earlier draft scaled by `1/n`, which made Soft “W≈W(R)”
spurious.)

| cell | idx | e(P)% | e(R)% | `W` | `W(P)` | `W(R)` | **ΔPR** |
|---|---|---|---|---|---|---|---|
| Soft `(24,73)` m=7 | 3 | **34%** | **66%** | **2.64** | 17.5 | **−0.12** | **+2.76** |
| liq m=8 | 3 | 34% | 66% | 1.60 | 6.3 | +0.62 | +0.99 |
| `(22,67)` m=7 | 3 | 34% | 66% | −0.59 | 14.1 | −0.21 | −0.38 |

**Read:**

- Principal carries ~1/3 of `L²` (not negligible — earlier ~0.5% was the `/n` bug).
- Soft residual alone is **cool**; Soft heat is **ΔPR = W−W(R)** —
  principal perturbs residual (see `c1_index3_polarize.md`).
- Index-3 alone ≠ Soft.

---

## 3. Reduction for proofs

```text
W(m) = E₄( ( (1/idx) Σ_{ℓ=0}^{idx−1} G_{χ_ℓ} )^m  / m!  · 1_M ).
```

For Soft-class `idx=3`:

```text
π₁ = (G₀ + G₁ + G₂)/3 = P + R,
```

and Soft = constructive **P–R / three-way** interference at `m=7`
(`Δloo≈4.76`, `ΔPR≈2.76`), unique in mid-band dens≳6.

---

## 4. Status

| claim | status |
|---|---|
| projector identity | **[DERIV]** |
| Soft `W ≈ W(residual)` | **[FALSE]** — scaling bug; residual alone cool |
| Soft = ΔPR / Δloo spike | **[EMP]** — `c1_index3_polarize.md` |
| Soft uniqueness via cross control | **[OPEN]** next: bound `ΔPR` / `Δloo` off Soft |

C1 [OPEN].
