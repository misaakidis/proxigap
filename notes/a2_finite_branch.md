# A2 completed: the finite branch of Larsen is excluded — `G_geom(𝓕_j) ⊇ SL₂`

*2026-07-20. Monodromy thread. Corroboration: `experiments/a2_finite_branch.py`.*

> **Relation to prior work (added after the fact, honest cross-reference).** The
> finite branch was **already closed by citation** hours earlier by the parallel
> track: `A0_is_katz_tiep_family.md §6` (Katz–Tiep Rem. 10.2.5) gives
> `G_geom(F(2,1,ρ^j)) = {γ∈GL₂ : det γ^p = 1}`, **infinite for `p>5`,
> unconditionally** — so "the dihedral/imprimitive exclusion is unnecessary". I
> did not read that note first, so the commit's "completes A2" framing overstates:
> A2 was already citation-closed. What this note adds is an **independent,
> elementary, self-contained** exclusion (`M₄=2` + Larsen + wild-inertia element
> order) that needs only `p≥7` and A0's structural facts — no Katz–Tiep
> identification. Corroborative, not gap-closing.

## What was open

A0(3) proves `M₄(j) → 2` and, by **Larsen's alternative**, the geometric monodromy
`G_geom(𝓕_j)` is *adjoint-irreducible* — so its projective image is **not cyclic
and not dihedral**. Larsen's alternative leaves exactly two branches:

  `M₄ = 2  ⟹  G_geom ⊇ SL₂   OR   G_geom is finite.`

A0 excluded dihedral (`M₄ = 3`) but left the **finite branch** as a "to be written
carefully" closure. This note writes it.

## The exclusion

**Step 1 — a finite adjoint-irreducible projective image is `A₄`, `S₄`, or `A₅`.**
The finite subgroups of `PGL₂(\overline{ℚ_ℓ})` are `C_n`, `D_n`, `A₄`, `S₄`, `A₅`
(Klein). Adjoint-irreducibility (`M₄ = 2`, i.e. the 3-dimensional adjoint `Sym²`
is irreducible) is **primitivity**: it fails for `C_n` (abelian ⟹ reducible) and
for `D_n` (`Sym²` of the 2-dim dihedral rep contains the sign line ⟹ `M₄ = 3`).
So if `G_geom` were finite, its image in `PGL₂` is one of

  `A₄, S₄, A₅`,  of orders `12, 24, 60`, with **element orders `≤ 5`**

(`A₄→3, S₄→4, A₅→5`; verified in the script). In particular, for `p ≥ 7` none of
them contains an element of order `p`.

**Step 2 — `𝓕_j` is projectively wild at `∞`.** From A0: `𝓕_j` is rank 2 with
`Swan_∞(𝓕_j) = 1`, the two `∞`-breaks equal to `1/2`. Its determinant
(`a0_monodromy_family.md` E4) is

  `det 𝓕_j = L_{ρ^{2j}} ⊗ L_{ψ(−1/4t)}`,

and `L_{ψ(−1/4t)}` is **regular (unramified) at `t = ∞`** — as `t→∞`,
`−1/4t → 0`, so `ψ(−1/4t) → 1`. Hence `det 𝓕_j` is **tame at `∞`**,
`Swan_∞(det 𝓕_j) = 0`. Writing the two break-`1/2` wild characters of `𝓕_j` at `∞`
as `ξ₁, ξ₂`, the determinant's wild part is `ξ₁ξ₂`; tameness of `det` forces
`ξ₁ξ₂ = 1`, i.e. `ξ₂ = ξ₁^{−1}`. The projective (adjoint) local monodromy at `∞`
is then governed by `ξ₁/ξ₂ = ξ₁²`, a **nontrivial break-`1/2` character**. So

  `Swan_∞(ad⁰ 𝓕_j) > 0`:  the wild inertia `P_∞` acts **nontrivially through `PGL₂`**.

**Step 3 — contradiction.** `P_∞` is a pro-`p` group. If `G_geom` were finite, the
image of `P_∞` in `PGL₂` would be a **nontrivial finite `p`-group** (nontrivial by
Step 2), hence contain an element of order `p`. But Step 1 says the projective
image is `A₄/S₄/A₅`, whose element orders are `≤ 5 < p` for `p ≥ 7`. Contradiction.

Therefore `G_geom(𝓕_j)` is **infinite**, and by Larsen's alternative (the surviving
branch) `G_geom ⊇ SL₂`. ∎

## Corroboration (script)

- **`M₄ → 2`** re-confirmed: `M₄ = ⟨|T_j|⁴⟩/⟨|T_j|²⟩² ∈ [1.93, 2.01]` across
  `p ∈ {41,73,97,113}`, all `j` — the big-monodromy value.
- **Infinite monodromy signature.** The number of distinct normalized traces
  `T_j(t)/\sqrt p` equals `p−1` **exactly** (all values distinct) for
  `p` up to `809`. A finite group `G` admits at most `#\{conjugacy classes\} ≤ |G|`
  distinct traces — a constant independent of `p`. Linear-in-`p` growth is
  incompatible with finite monodromy, corroborating the structural argument.
- Element orders of `A₄,S₄,A₅` are `3,4,5` — the arithmetic of Step 1.

## Status and consequence

| step | status |
|---|---|
| `M₄ = 2` + Larsen ⟹ `⊇ SL₂` or finite | **[FACT-L]** (A0 E3) |
| finite adjoint-irred `PGL₂` image ∈ `{A₄,S₄,A₅}`, orders `≤ 5` | **[THEOREM]** — Klein / primitivity |
| `Swan_∞(𝓕_j)=1`, `Swan_∞(det)=0` ⟹ projectively wild at `∞` | **[THEOREM]** — A0 E4 + `ψ(−1/4t)` regular at `∞` |
| `P_∞` (pro-`p`) nontrivial in `PGL₂` ⟹ order-`p` element, `p≥7` impossible | **[THEOREM]** |
| **finite branch excluded ⟹ `G_geom(𝓕_j) ⊇ SL₂`** | **[THEOREM]** — this note |

**Consequence.** The monodromy package for the family `{𝓕_j}` is now fully proved:

| input | status |
|---|---|
| A1 geometric irreducibility | theorem (A0 E1) |
| **A2 `G_geom ⊇ SL₂`** | **theorem** (A0 E3 + **this note**) |
| A3 `det = L_{ρ^{2j}} ⊗` (`j`-indep. wild) | theorem (A0 E4) |
| **A0(5) pairwise distinct up to rank-1 twist** | **theorem** (`a0_distinctness_theorem.md`) |

All four are `d`-uniform. **Cross-ref added 2026-07-20 (third track):** the assembly is *already*
discharged — `M1_gap62_fkm_source_read.md` §10.3/§11 matches every hypothesis of
FKM Prop. 1.1 and ESDE Prop. 1.8.2 and concludes *"nothing on this list is now
unobtainable."* The remaining constant `C₀` is now also explicit
(`notes/layer1_explicit_C0.md`, `C₀ = 4`). What is left of Layer 1 is write-up
plus the axis terms at general `κ`; Layer 2 is untouched.

What remains for **Layer 1 / (H²)** is only the
**multi-sheaf FKM Prop 1.1 assembly** — turning the per-sheaf `H²_c`-vanishing
criterion into the `2κ`-tensor statement via Goursat–Kolchin–Ribet
(`M1_goursat_2kappa.md §6.2`, `M1_gap62_fkm_source_read.md`), which is a
source-grounded citation task, not new geometry. Then **Layer 2** (the `κ`-uniform
mixing across the twist coset) is the remaining open core.

## Pointers

- M. Larsen, "On the conjugacy of element-conjugate homomorphisms" / the fourth-
  moment alternative; N. Katz, *Larsen's Alternative, Moments, and the Monodromy of
  Lefschetz Pencils* (in *Contributions to automorphic forms...*, 2004).
- F. Klein, finite subgroups of `PGL₂`; the primitivity dichotomy.
- Grothendieck–Ogg–Shafarevich (Swan conductor and Euler characteristic);
  Katz, *GKM* §1 (wild inertia, breaks, `Swan(det)`).
