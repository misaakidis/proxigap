# A0 closures: C1 and C2 — Layer 1 becomes a theorem-with-one-writing-task

*2026-07-19. The two closures left open by `a0_monodromy_family.md`. C1 is
proved with a closed form (verified 1e−13, `experiments/a0_closures.py`);
C2 is proved from E4's determinant structure. Consequence at the end.*

## Closure C1 — no hidden rank-1-twist isomorphisms [THM]

**Claim.** For `j ≢ j' (mod d)`, there is no geometric isomorphism
`𝓕_j ≅ 𝓕_{j'} ⊗ L` with `L` rank 1, other than the conjugation family
`(j' = d−j` with `t ↦ −t` and duality) already in the pairing bookkeeping.

**Proof.** By E4, `det 𝓕_j` and `det 𝓕_{j'}` share the same wild factor
`L_{ψ(−1/(4t))}`; comparing determinants forces `L^{⊗2}` Kummer, hence `L =
L_χ` tame. It then suffices to bound the twisted cross-moments below the
norm scale `p²` an isomorphism forces (`T_j = c·χ(t)T_{j'}` pointwise would
give `|S_χ| = Σ|T_{j'}|² ∼ p²`). Orthogonality in `t` and the substitution
`a = bx` give the **exact factorization** (verified to 1e−13):

  `S_χ := Σ_{t≠0} T_j\,\overline{T_{j'}}\,\overline{χ}(t)
   \;=\; g(\overline{χ})\;g(μ)\;J`,  `μ := ρ^{j−j'}χ^2` (nontrivial case),

  `J = Σ_{x≠0,±1} ρ^j(x)\,χ(x+1)\,(χ\overline{μ})(x−1)` —

a Jacobi-type sum with three fixed points, so `|J| ≤ 2\sqrt p` by Weil
(degeneration needs `ρ^j` trivial — excluded). Hence `|S_χ| ≤ (2+o(1))
p^{3/2}` for every `χ` — measured max exactly `2.000·p^{3/2}`, saturating
the constant. The `μ`-trivial degenerate `χ` (≤ 2 of them) give `O(p)`
(measured ≤ 0.19·p^{3/2}). Same computation with `T_{j'}(−t)` covers the
other orientation, with the single degeneration at `j' = d−j` — the known
involution. `p^{3/2} ≪ p²`: no isomorphism. ∎  *(Uniform in `d`: the only
`d`-dependence is which characters appear, never the bound.)*

## Closure C2 — Larsen's finite branch is empty for p ≥ 7 [THM]

**Claim.** `G_{\mathrm{geom}}(𝓕_j)` is not finite (`j ≢ 0`, `p ≥ 7`).

**Proof.** By E4 the determinant restricted to inertia at `t = 0` contains
`L_{ψ(−1/(4t))}` — an Artin–Schreier character whose inertia image has
order `p`. So the image of `I_0` in `GL_2`, hence `G_{\mathrm{geom}}`,
contains an element `g` of order divisible by `p`. `g` is not scalar: the
local structure at `0` is (tame line) ⊕ (wild line) — the trace extends to
`t = 0` with the finite value `g(ρ^j)` while `\det` is wild, which is
impossible for a scalar (isotypic) wild action. So `g` has order `p` in
`PGL_2`. If `G_{\mathrm{geom}}` were finite and irreducible: its projective
image is cyclic (excluded: irreducibility, E1), dihedral (excluded: `M_4 =
2`, E3), or `A_4, S_4, A_5` — of orders `12, 24, 60`, none divisible by any
prime `p ≥ 7`. Contradiction. ∎

## Consequence: the Layer-1 theorem (statement)

> **Theorem (Layer 1, modulo the GKR write-up).** For every prime `p ≥ 7`,
> every `d | p−1`, and every `j ≢ 0 (mod d)`: `𝓕_j` is geometrically
> irreducible of rank 2 with `G_{\mathrm{geom}} ⊇ SL_2` (E1 + E3 + C2),
> pairwise non-isomorphic even up to rank-1 twist except the conjugation
> involution (E2 + C1), with determinant `= (\text{Kummer depending on }j)
> ⊗ L_{ψ(−1/(4t))}` (E4). Consequently, by Goursat–Kolchin–Ribet, for every
> non-paired selection-allowed tuple `(J;J')` avoiding `0`-slots the tensor
> `⊗_i 𝓕_{j_i} ⊗ D(𝓕_{j'_i})` has no trivial subquotient, i.e.
> `H^2_c` vanishes, and FKM Prop 1.1 gives
> `|F_3(J;J')| ≤ C\,p^{5/2}` with `C` **absolute** — uniform in `d`, for
> every class. `0`-slots are peeled by the exact rank-1 closed form
> (Theorems 1, 2, D′ pattern).

**Status ledger.**

| ingredient | status |
|---|---|
| E1, E2 (exact moment identities) | [THM] — one-line orthogonality proofs |
| E3 (`M_4 = 2 + O(p^{-1/2})`, all `j`) | [THM modulo the fixed-quadric Weil II citation — same input as Thm 1's `W`] |
| E4 (det model) | [MEASURED exact; DERIV via stationary phase — to be written, standard] |
| C1 | **[THM]** — closed form, sharp constant 2 |
| C2 | **[THM]** — given E4's inertia statement |
| GKR product step (invariants of ⊗ = pairings only) | [write-up; standard given the above] |

The remaining writing tasks (E4's derivation, the GKR paragraph) are
mechanical. **The program's open mathematics is now Layer 2 alone** — the
coset equidistribution ask of `monodromy_w2_problem.md`.
