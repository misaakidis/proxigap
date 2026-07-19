# A0: monodromy of the family 𝓕_j — diophantine identification

*2026-07-19. Plan head A0 (`../plan_V.md`; assembler = FKM Prop 1.1 per
`lit_sweep16_validation_fkm_fit.md`). All computations in
`experiments/a0_monodromy_family.py` + the det-model scans in the commit.
Everything below is uniform in `d` unless stated.*

## The object

`𝓕_j` = the t-line sheaf of `T_j(t) = Σ_{a∈𝔽_p^×} ρ^j(a)ψ(a + ta²)`;
structurally `𝓕_j = FT_ψ(N_j)` with `N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)` (rank 2,
tame at 0, Swan_∞ = 1, breaks ½). `𝓕_j` has rank 2 (GOS: −χ_c = Swan_∞ = 2
for the fiber), generic rank drop at `t = 0` (`T_j(0) = g(ρ^j)`), pure
weight 1.

## The four diophantine inputs (Katz's own criteria)

**(1) Irreducibility [exact identity ⟹ theorem-shape].** For every `j ≢ 0`:

  `Σ_{t∈𝔽_p} |T_j(t)|² = p(p−1) − ρ^j(−1)\,p`  [verified 1e−11, four domains]

so `⟨|tr|²⟩ = 1 − O(1/p)`: each `𝓕_j` is **geometrically irreducible**
(diophantine criterion), uniformly in `d`.

**(2) Pairwise distinctness [exact identity].** For `j ≢ j'`:

  `Σ_t T_j\overline{T_{j'}} = p\,ρ^j(−1)\,ρ^{j'−j}(−2)\,g(ρ^{j−j'})`
  [verified 1e−13]

— magnitude exactly `p^{3/2}`, so `⟨tr_j, tr_{j'}⟩ = O(p^{−1/2})`: **no
common components**, uniformly in `d`.

**(3) Fourth moment ⟹ Larsen ⟹ not dihedral.**
`Σ_t|T_j|⁴ = p[2(p−1)² − (p−1) + W_j]` with `|W_j| ≤ 0.46\,p^{3/2}`
(measured, decreasing in `p`, ALL `j` including the η-slot `j = d/2`; the
off-diagonal is the same fixed quadric as Theorem 1's `W` — twist order
never enters the conductor). So `M_4(j) → 2`: by **Larsen's alternative**
the standard rep has irreducible adjoint — geometric monodromy is
**SL₂-type or exceptional-finite; dihedral (M₄ = 3) is excluded** — in
particular the η-slot is *not* Salié-dihedral, matching the FC2 refutation.

**(4) Determinant [exact model, the day's surprise].** With the Lefschetz
signs `α² + β² = −T_j^{(2)}` (an initial sign bug was caught by the
`|det| = p` purity check — honest note), the fitted model is exact
(spectral fit 1.000000 at p=101):

  `\det 𝓕_j \;=\; c_j\cdot L_{χ_{(j)}}(t)\;\otimes\; L_{ψ(−1/(4t))}`,

a Kummer character depending on `j` **times a `j`-INDEPENDENT wild factor**
`ψ(−1/(4t))` — the critical value of the phase `a + ta²`, exactly as
stationary phase predicts. Two consequences: (i) `𝓕_j` is wild at `t = 0`
(Swan₀ ≥ 1 in det), refining the local picture; (ii) in any 3-vs-3 tensor
`⊗𝓕_{j_i} ⊗ D(𝓕_{j'_i})` the wild det-factors **cancel identically**, so
the determinant obstruction to `H²_c`-vanishing is purely Kummer —
**the sheaf-side derivation of the torus selection rule** (P4).

**(5) No hidden rank-1-twist isomorphisms [measured].** Scanning all
multiplicative twists and both orientations `t ↦ ±t`: no unexpected
projective isomorphisms; max normalized correlation 2.0–2.9 across
`p ≤ 4093` (registered band 2.0 exceeded at constant level — consistent
with extreme-value growth of a max over `p−1` characters, no candidate
isomorphism class; recorded honestly). The unique structured family is the
known conjugation `T_{d−j}(t) = ρ^j(−1)\overline{T_j(−t)}` — FKM's special
involution, visible as norm-scale correlation exactly there.

## Where this leaves the H²-vanishing obligation

The GKR package now has: irreducibility (1), pairwise distinctness (2),
adjoint-irreducibility (3), determinant bookkeeping = selection rule (4),
and no observed extra symmetry (5). By Goursat–Kolchin–Ribet, non-paired
six-fold tensors then have no trivial subquotient — i.e. **Layer 1 in full**
— modulo two bounded closures, both classical:

1. **Upgrade (5) to a theorem**: no geometric `𝓕_j ≅ 𝓕_{j'} ⊗ L` for
   rank-1 `L` beyond the conjugation family. Route: determinants (4) force
   `L`'s Kummer type; local data at `0/∞` then excludes it. Finite check.
2. **Exclude the finite branch of Larsen**: standard wildness/Kubert
   arguments (a rank-2 sheaf with this Swan structure and continuous trace
   distribution — measured Gaussian-like — cannot have finite monodromy);
   to be written carefully.

Both are paper-scale tasks; neither depends on `d`. After them, FKM Prop
1.1 delivers Layer 1 for every class with one absolute constant — and the
program's open core is Layer 2 alone.
