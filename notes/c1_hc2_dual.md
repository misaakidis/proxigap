# HC₂ dual expansion — M 4-linear form and cancellation

*2026-07-24. Script: `experiments/c1_hc2_dual.py`.
Parent: `c1_hc_kappa4.md`. C1 [OPEN].*

---

## 1. Exact dual formulae  [DERIV]

`A = fft2(G)`, `B = A` with DC removed, `X = G − μ`, `μ = C/p²`:

    S₂ := Σ|B|²,
    Σ_s X(s)² = p^{-2} S₂,

    S₄ := Σ_{ξ₁+ξ₂+ξ₃+ξ₄=0} B_{ξ₁} B_{ξ₂} B_{ξ₃} B_{ξ₄}
        = Σ_η (B∗B)(η)\,(B∗B)(−η),

    Σ_s X(s)⁴ = p^{-6} S₄.

Wick / Gaussian benchmark: `S₄ = 3 S₂²`. Define excess

    E₄ := S₄ − 3 S₂².

Then full-grid `κ₄^{full}/(σ^{full})⁴ = E₄/S₂²`.

Checked: convolution formula matches `Σ X⁴` to `1e-14` on `p=17`.

**Relation to certificate κ₄** (nonzero sites, mean `λ`): on typical dens≥6
cells, `E₄/S₂² ≈ κ₄/σ⁴` (median absolute gap `0.007`; `107/161` within
`0.05`). Outliers are **ultra-dense / tiny-F** cells (`p∼n`, `F≪1`) where
`G(0,0)` vs `λ` distorts full-grid vs nonzero — not the mid-band soft spike.

At `(24,7,73)`: `E₄/S₂² = 4.551`, `κ₄/σ⁴ = 4.52` — agreement.

---

## 2. Band split  [EMP]

Write `B = B_Q + B_U + B_M`. Pure-band 4-linear forms:

| cell | κ₄/σ⁴ | E₄/S₂² | `\|pure_M\|/S₂²` | resid/S₂² | f_M |
|---|---|---|---|---|---|
| liquids | ~0–0.3 | ~0–0.3 | **2–3** | cancels | ~0.8–1 |
| ★ | 1.16 | 1.20 | **0.09** | 1.02 (Q-driven) | 0.19 |
| **(24,7,73)** | **4.52** | **4.55** | **6.44** | 1.11 | 0.97 |
| FALSE | ~0–0.4 | varies | ~1–2 | — | — |

**Mechanism of classical SOFT_B:** the **pure-M** 4-fold sum is huge
(`6.44 S₂²`) and **does not cancel** against cross/residual terms enough,
leaving `E₄ ≈ 4.55 S₂²`. Liquids can have `pure_M ∼ 2–3 S₂²` but residual
brings `E₄` down to `≲0.3 S₂²`.

★ is different: kurtosis from **Q residual**, not pure-M (matches axis
disease).

---

## 3. What a dual proof must do

**(HC₂-dual).** For dens≥6, `F<0.9`, except `(24,7,73)`:

    E₄  ≤  3 S₂²
    (i.e. S₄ ≤ 6 S₂²),

which yields full-grid HC₂ and, off the tiny-F artifact list, nonzero-site
HC₂.

Equivalent combinatorial target: **M-band 4-linear form cancels** unless
phases align as at `(24,7,73)`.

Crude majorants fail:

- `|S₄| ≤ (Σ|B|)⁴` — uselessly large
- `|pure_M|/S₂² ≤ 3` — false for some OK liquids (`max |pure_M|/S₂² ∼ 15`
  off SOFT) that still cancel in `E₄`
- So the lemma is about **cancellation**, not smallness of pure-M alone

---

## 4. Proof sketch (M-cancellation)

1. Scale dual orbits: `B(λu,λ²v)=B(u,v)`. Fold to `ν` dual reps.
2. On each dual orbit, `B` values are Newton images of
   `π_k = Σ_a ψ(k(ua+va²))` — Gauss-sum controlled (`|π_k|≲2√p`).
3. The 4-fold sum over M is a sum over quadruples of dual orbits with
   vector sum 0. Off alignment, character-sum cancellation ⇒
   `S₄^M = 3 (S₂^M)² + O(error)`.
4. Error term controlled by max `|B|` / discrepancy of M-phases.
5. Exceptional alignment at `(24,7,73)`: already know max site is
   **97.9% M-ifft** — same alignment that inflates `S₄^M`.

This reconnects HC₂ to the Newton/Gauss toolkit, with the new
normalization `E₄/S₂²` instead of raw `|A|` or `κ₄/λ`.

---

## 5. Status

| claim | status |
|---|---|
| `S₄` convolution formula | **[DERIV+checked]** |
| `E₄/S₂² ≈ κ₄/σ⁴` mid-band | **[EMP]** |
| SOFT = uncancelled pure-M 4-fold | **[EMP]** |
| liquids = pure-M cancelled by residual | **[EMP]** |
| prove `E₄≤3 S₂²` for `F<0.9` off SOFT | **[OPEN] P0** |
| tiny-F full-grid artifacts | exclude or use nonzero-site κ₄ |

C1 [OPEN].
