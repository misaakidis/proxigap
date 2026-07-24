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

(Caveat: do **not** sum `n` characters of “order | n” — that is the
projector onto nth **powers**, not onto `ker(x↦x^n)=μ_n`.)

---

## 2. Empirics  [EMP]

| cell | idx | e(principal)% | e(residual)% | `W` | `W(G₀/idx)` | `W(R)` |
|---|---|---|---|---|---|---|
| Soft `(24,73)` m=7 | 3 | 0.5% | **92%** | **2.64** | 17.5 | **2.65** |
| liq m=8 | 3 | 0.5% | 92% | 1.60 | 6.3 | 1.53 |
| `(24,97)` m=7 | 4 | 0.7% | 92% | 0.12 | 33.5 | 0.10 |
| `(22,67)` m=7 | 3 | 0.6% | 91% | −0.59 | 14.1 | −0.52 |

**Read:**

- Almost all `L²` mass of `π₁` is in the **nontrivial** `χ` (residual `R`).
- Soft’s `W(m) ≈ W(R)` — the Wick excess lives in the residual, not the
  principal two-term sum.
- Index-3 alone + residual dominance ≠ Soft (`(22,67)` also idx-3, `W<0`).
- Principal piece alone has huge `W0` but negligible mass — irrelevant to Soft.

---

## 3. Reduction for proofs

```text
W(m) = E₄( ( (1/idx) Σ_{ℓ=0}^{idx−1} G_{χ_ℓ} )^m  / m!  · 1_M ).
```

For Soft-class `idx=3`:

```text
π₁ = (G₀ + G₁ + G₂)/3,
```

and `W` is a 4-linear form in powers of these three Weil-sized fields.
Lit on **fourth moments of twisted two-term sums** applies to each `G_χ`;
the remaining task is controlling **cross terms** among `{G₀,G₁,G₂}` on M
— Soft = constructive cross interference at `m=7`.

---

## 4. Status

| claim | status |
|---|---|
| projector identity | **[DERIV]** |
| Soft `W ≈ W(residual)` | **[EMP]** |
| reduce Soft to 3-summand cross forms | **[OPEN]** next |
| Zhang-style identities for single `G_χ` | input, not enough alone |

C1 [OPEN].
