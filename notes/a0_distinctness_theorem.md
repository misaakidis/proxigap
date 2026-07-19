# A0(5) upgraded to a theorem: the family {𝓕_j} is pairwise distinct up to rank-1 twist

*2026-07-20. Monodromy thread. Script: `experiments/a0_distinctness_theorem.py`
(all identities verified to `1e−10`).*

> **Relation to prior work (added after the fact, honest cross-reference).**
> Twist-distinctness (FKM Def. 2.1(4) / A0(4)/(5)) was **already derived** by the
> parallel track hours earlier in `A0_is_katz_tiep_family.md §7.3`, via the
> hypergeometric isomorphism classification (`𝓕_j ≅ 𝓕_{j'}⊗L ⟺ β_j²=β_{j'}² ⟺
> j=j'`, ESDE Cor. 8.5.3.1). I did not read that note before proving this, so the
> commit message's "was measured" framing is **wrong** — it was already derived.
> What this note adds is an **independent, elementary** proof (nested Gauss/Jacobi
> collapse + one classical Weil bound, no hypergeometric machinery) that works
> **directly on the `t`-line sheaf `𝓕_j`** — so it **avoids the `[2]`-pullback
> `G_geom`-transfer caveat** that §7.3/§4 explicitly carries. That caveat-removal
> is the genuine (modest) contribution; the result itself is not new.

## Statement

Let `p` odd, `d ∣ p−1`, `ρ` a character of `𝔽_p^×` of order `d`, and for `j ≢ 0`
let `𝓕_j` be the rank-2 `t`-line sheaf with trace `T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a)
ψ(a + t a^2)` (`a0_monodromy_family.md`: geometrically irreducible, `det 𝓕_j =
L_{ρ^{2j}} ⊗ W` with `W = L_{ψ(−1/4t)}` the **`j`-independent** wild factor).

> **Theorem (A0(5)).** For `j ≢ j' (mod d)` there is **no** rank-1 sheaf `L` with
> `𝓕_j ≅ 𝓕_{j'} ⊗ L` geometrically. The bound behind this is
> `|D_χ(j,j')| ≤ 2\,p^{3/2}` for the (at most two) candidate twists `χ`, **uniform
> in `d`**, where `D_χ(j,j') := Σ_{t≠0} T_j(t)\overline{T_{j'}(t)}\,\overline{χ(t)}`.

An isomorphism would force `|D_χ| = |Σ_{t≠0}|T_{j'}(t)|^2| = p(p−1) ∼ p^2` (the
sheaf norm; the trace functions would agree up to a weight-0 scalar). Since
`2p^{3/2} < p(p−1)` for `p ≥ 7`, no isomorphism exists. This is exactly the GKR
distinctness hypothesis, now unconditional.

## Proof

**Step A — determinant reduction (algebra).** If `𝓕_j ≅ 𝓕_{j'} ⊗ L` with `L` rank
1, then on determinants `L_{ρ^{2j}} ⊗ W = L_{ρ^{2j'}} ⊗ W ⊗ L^{⊗2}`, so
`L^{⊗2} ≅ L_{ρ^{2(j−j')}}` geometrically. Hence `L` is **tame Kummer** (`L^{⊗2}`
tame everywhere ⟹ `Swan L = 0`), `L = L_χ` with `χ^2 = ρ^{2m}`, `m := j−j'`. There
are exactly two solutions:

  `χ ∈ { ρ^m,\quad ρ^m·η }`,  `η =` the quadratic character.

This replaces A0's scan over *all* multiplicative twists by a **two-candidate**
check.

**Layer 1 — an exact Gauss factorization** (verified `≤ 3·10^{−10}`). For `χ`
nontrivial, `Σ_{t≠0} \overline{χ}(t)ψ(tv) = χ(v)g(\overline{χ})` (`v≠0`) and
`Σ_{t≠0}\overline{χ}(t)=0`. Expanding `T_j\overline{T_{j'}}` and summing `t` first,

  `D_χ = g(\overline{χ})·B`,  `B := Σ_{a,b∈𝔽_p^×} ρ^j(a)ρ^{−j'}(b)ψ(a−b)χ(a^2−b^2)`.

**Layer 2 — a Gauss/Jacobi collapse** (verified `≤ 2·10^{−11}`). Substitute
`a = r b`. Because `χ^2 = ρ^{2m}` for **both** candidates (`η^2 = 1`), the `b`-sum
is a Gauss sum: with `ν := ρ^{3m}`,

  `B = g(ν)·J`,  `J := Σ_{r≠0} ρ^j(r)·χ(r+1)·[χ·\overline{ν}](r−1)`.

**Layer 3 — one classical Weil bound.** `J` is a one-variable sum of three Kummer
characters at the **distinct** points `r = 0, −1, +1`. Their product is

  `ρ^j · χ · χ\overline{ν} = ρ^j·χ^2·ρ^{−3m} = ρ^{\,j+2m−3m} = ρ^{\,j−m} = ρ^{j'} ≠ 1`

(`j' ≢ 0`; **verified symbolically in the script**). A three-point multiplicative
character sum with **nontrivial product** obeys Weil/Schmidt: `|J| ≤ 2\sqrt p`
(measured `|J|/\sqrt p ≤ 1.99` over all cases). Therefore

  `|D_χ| = |g(\overline{χ})|·|g(ν)|·|J| = \sqrt p·\sqrt p·|J| = p·|J| ≤ 2\,p^{3/2}.`

Since a rank-1-twist isomorphism forces `|D_χ| ∼ p^2`, none exists. ∎

**Two boundary cases, both harmless.**
- `ν = ρ^{3m}` trivial (only when `3 ∣ d` and `m ∈ {d/3, 2d/3}`): the `b`-sum is
  `−1`, so `B = −Σ_r ρ^j(r)χ(r^2−1)`, a two-Kummer Weil sum, `|B| ≤ 2\sqrt p`,
  giving the *smaller* `|D_χ| ≤ 2p` (tested `d = 9`).
- `χ = ρ^m·η` trivial (only the `η`-candidate at `m = d/2`, `d` even, since
  `ρ^{d/2}=η`): `L` is the **trivial** twist, i.e. the untwisted question
  `𝓕_j ≅ 𝓕_{j'}`, settled by **A0(2)**: `|Σ_t T_j\overline{T_{j'}}| = p^{3/2}`
  exactly. (Routed to A0(2) in the script; the factorization needs `χ` nontrivial.)

## What this closes, and what it does not

- **Closes** the `[GAP]` at `M1_goursat_2kappa.md §6.2` / `a0_monodromy_family.md
  §5` labelled "no hidden rank-1-twist isomorphisms [measured]" and A0's "Upgrade
  (5) to a theorem". The GKR package's distinctness hypothesis is now proved,
  **uniformly in `d`** (the bound `2p^{3/2}` has no `d`-dependence). The conjugation
  family `𝓕_{−j} ≅ [−1]^*D(𝓕_j)` is correctly *not* a counterexample: it is not a
  pure rank-1 twist (the `[−1]^*` pullback), and the theorem shows even `j' = −j`
  admits no pure twist — consistent with §9's "`j`, `−j` distinct projective
  classes".
- **Does not** by itself give (H²)/`H^2_c = 0`. GKR still needs (A2) `G_geom ⊇ SL_2`
  and its **finite-branch exclusion** (`a0_monodromy_family.md §5(2)`, still a
  write-up), plus the multi-sheaf FKM Prop 1.1 assembly (`M1_gap62_...`). This
  theorem removes the distinctness hypothesis from that list; those remain.
- **Honest scope.** The only non-elementary input is the Weil bound `|J| ≤ 2\sqrt p`
  for a three-point Kummer sum with nontrivial character product — classical
  (Weil 1948; Schmidt, *Equations over Finite Fields*, Ch. II). Layers 1–2 are exact
  algebraic identities, machine-verified. No growing-parameter monodromy is
  consumed: the whole proof is fixed-dimension, which is why it is `d`-uniform.

## Status

| step | status |
|---|---|
| Step A: two candidate twists `χ ∈ {ρ^m, ρ^m η}` | **[THEOREM]** — determinant algebra |
| Layer 1: `D_χ = g(\overline χ)·B` | **[THEOREM]**, verified `3·10^{−10}` |
| Layer 2: `B = g(ν)·J` | **[THEOREM]**, verified `2·10^{−11}` |
| Layer 3: `|J| ≤ 2\sqrt p` (product `= ρ^{j'} ≠ 1`) | **[THEOREM]** — classical Weil/Schmidt |
| trivial-`χ` / trivial-`ν` boundary cases | **[THEOREM]** — A0(2) / two-Kummer Weil |
| **A0(5): no rank-1-twist isomorphism, `d`-uniform** | **[THEOREM]** — was `[MEASURED]` |
| (H²)/GKR overall | still open: needs (A2) finite-branch exclusion + FKM assembly |
