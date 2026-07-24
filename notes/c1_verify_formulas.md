# Formula verification — banked identities checked

*2026-07-24. Script: `experiments/c1_verify_formulas.py`. C1 [OPEN].*

**Result: 43/43 PASS** on cells `(16,8,17)`, `(24,7,73)`, `(24,8,73)`, `(32,8,97)`.

---

## Verified identities

| id | formula | residual |
|---|---|---|
| P1 | `Σ(G−μ)² = p^{-2} Σ\|B\|²` | `≲1e-14` |
| P2 | `Σ(G−μ)⁴ = p^{-6} S₄(B)` | `≲1e-14` |
| P3 | `E₄ = S₄ − 3 S₂²` | exact |
| C1 | `Σ_{∑ξ=0} A…A = p⁶ Σ_s G(s)⁴` | `≲1e-15` |
| S1 | `A(λu,λ²v)=A(u,v)` (`λ∈μ_n`) | `≲1e-11` |
| H1 | `ρ₂ = (3+κ₄/σ⁴)^{1/4}/√2` | `≲1e-12` |
| H2 | `E₄/S₂² = κ₄^{full}/σ⁴_{full}` | `≲1e-9` |
| A1 | `A_ψ(u,v) = fft2(G)(-u,-v)` | `≲1e-10` |
| N1 | Newton `e_j` = Pascal `B(j)` (axis) | `≲1e-13` |
| N2 | `\|A\| ≤ Newton maj ê_m` (sampled plane) | 0 violations |

**Convention:** numpy `fft2` uses `ω^{-}`; product/`ψ` uses `ω^{+}`. Magnitudes
agree; pointwise match is at antipodal frequency.

---

## SOFT `(24,7,73)` empirics re-confirmed

| claim | value |
|---|---|
| M-ifft / N̄ | **0.9792** (Q≈67, U≈65 ≈ λ) |
| `E₄/S₂²` | **4.5508** |
| nonzero `κ₄/σ⁴` | **4.5187** (>3, HC₂ fails) |
| liquid neighbor `(24,8,73)` `κ₄/σ⁴` | **0.2707** |

---

## Status

Banked HC / dual / Newton formulas used in the C1 spine are
**numerically sound**. Remaining gap is the unproved bound
`κ₄≤3(Fλ)²` / angular M-Wick — not a formula error.
