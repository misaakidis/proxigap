# THE PRIZE — ROUND 683 (2026-08-29): **THE ADJOINT** — certificates are functionals, so compute `Ψ*`; the ε-theorem and the root certificate become one line each

**Symbolic round — no computations run.** Continues R682 (visibility). Certificates are functionals
annihilating `im Ψ`, so the right object is the adjoint of `Ψ`, not `Ψ`.

---

## 1. THE ADJOINT `[P]`

Pairing `⟨f,g⟩ = Σ_t f_t g_t`. Adjoints of the three pieces:
multiplication by `e` ↦ multiplication by the reflection `ê(x) = e(x^{-1})`;
`σ₃ ↦ σ_{3^{-1}}` (since `(σ₃d)_t = d_{3^{-1}t}`);
squaring `d ↦ d²` ↦ the **index-halving pullback** `(√μ)_s := μ_{2s}` (from
`(d²)_t = d_{t/2}+d_{t/2+h/2}` for even `t`). Hence

> ### `Ψ^*(λ) = σ_{3^{-1}}(λ) + √(ê₁·λ) + ê₂·λ`

> ### **λ certifies ⟺ `Ψ^*(λ)` vanishes on `S`, and `λ(F) = 1`.**

(`Ψ` is defined on `V = span\{x^p : p ∈ S\}`, so annihilating `im Ψ|_V` is exactly "the adjoint
image is supported off `S`".)

## 2. THE ε-THEOREM, IN ONE LINE `[P]`

For `λ = ε` (the all-ones vector `Z`): `σ_{3^{-1}}Z = Z`; `ê₂Z = ε(e₂)Z`; `ê₁Z = ε(e₁)Z` so
`√(ê₁Z) = ε(e₁)Z`. Therefore

> ### `Ψ^*(ε) = (1 + ε(e₁) + ε(e₂))·Z = 0`, **because the phase forces `ε(e₁)+ε(e₂) = 1`.**

The mass law is not an ingredient of the ε-theorem's proof — it **is** the ε-theorem, read through
the adjoint. (Both mass branches work: `(1,0)` and `(0,1)`.)

## 3. THE ROOT CERTIFICATE, LIKEWISE `[P]`

⟨3⟩-orbits are `σ₃`-stable, so `σ_{3^{-1}}χ_O = χ_O` and

> ### `Ψ^*(χ_O) = χ_O·(1 + ê₂) + √(ê₁·χ_O)`.

At the bottom of the tower `e₁ → 0` and `e₂ → 1`, so **`Ψ^*(χ_O) = 0` for every orbit** — the
invariance on which the entire kill rests, in one line instead of a separate argument. Away from
the bottom, both surviving terms carry a deep factor (`v(1+e₂) ≥ 1`, `v(e₁) ≥ 1`), which is the
adjoint form of "the builder's leverage lives only in the middle levels".

## 4. THE CERTIFICATE SEARCH, RESTATED `[P]`

> Find `λ` with `supp(Ψ^*λ) ∩ S = ∅`.

This is a **support** condition, not a rank computation — the same species as R661's proof, which
is now visible as the `λ = ` (a single coefficient) case. Combined with R682: visibility says which
`λ` can see a given carry depth; the adjoint says which `λ` annihilate the image. A certificate
needs both, and the two conditions are computable from the ledger without touching `Ψ` itself.

## 5. WHAT IT DOES NOT GIVE

No new kill. `codim ≥ 2` (banked) still rules out any single universal `λ`; the adjoint reorganises
the per-member search and explains the two certificates we have, rather than producing a third.

## 6. STATUS

`[P]` §§1–4 (adjoint identities; the two corollaries). Asserts owed: the three adjoint formulas on
random inputs; `Ψ^*(ε) = 0` and `Ψ^*(χ_O) = 0` at the bottom; and the support criterion of §4
against the known certificates at `h = 16, 32`.

**Safety(3) is not proved; the prize is not proved.**
