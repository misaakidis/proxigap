# What the [2]-descent / reflection / relative-norm structure unlocks across the corpus

*2026-07-20. Surveying the ramifications of the session's new structure (the relative-norm fold,
the `[2]`-pushforward, the `[−1]`-distinctness, and the reflection trace identity). **Headline: the
fold `a↦a²` is now visible as the SINGLE unifying operation, appearing simultaneously as the
relative norm (arithmetic), the `[2]`-pushforward (monodromy), `χ↦χ²` in the assembly kernel
(Mellin-dual), the density-halving (regime), and the MCA rung (protocol) — and the reflection trace
identity forces a genuine new `(J,J')↦(−J,−J')` symmetry on the assembly Gram matrix [VERIFIED],
halving Layer 2's class pairs. Several concrete transformations and one partial reduction of the
open core follow.***

## 0. The anchor: a new symmetry of Layer 2 [DERIVED + VERIFIED]

The reflection trace identity `\overline{T_j}(−t)=ρ^{−j}(−1)T_{−j}(t)` (`V_minus1_distinctness_theorem.md`)
propagates through the assembly `⟨C3_J,C3_{J'}⟩=Σ_t T_J\overline{T_{J'}}` via `t↦−t`:

> **`⟨C3_J,C3_{J'}⟩ = ρ^{Σj−Σj'}(−1)\cdot\overline{⟨C3_{−J},C3_{−J'}⟩}`**, hence
> `|⟨C3_J,C3_{J'}⟩| = |⟨C3_{−J},C3_{−J'}⟩|`.

Verified exactly (`κ=1` and `κ=3`, machine precision). **So the entire Layer-2 Gram matrix has a
`(J,J')↦(−J,−J')` symmetry** — Layer 2 need only be proved for *half* the class pairs. It composes
with the already-banked `μ_s`-twist symmetry (`X_z=X_{ζz}`, Lean `Rigidity.lean`) and the paired-class
structure to further cut the independent content.

## 1. The assembly is INTRINSICALLY a fold (Mellin-dual `χ↦χ²`)

The assembly kernel is `M_j(χ)=g(ρ^jχ²)g(\overline χ)` — the `χ²` is the fold `a↦a²` seen on the
*character* side (Mellin-dual). So the `[2]`-descent (arithmetic `a↦a²`) and the assembly's `χ²` are
**the same fold, dualized.** Consequence: the `[2]`-pushforward acts *naturally* on the assembly
(it is not an external operation grafted on) — the twist sheaves `𝓕_j` are already `χ²`-fold objects,
which is *why* `[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}` decomposes cleanly. This explains the coincidences the
session kept hitting and says the fold-tower is the assembly's native recursion.

## 2. `[−1]`-distinctness → a PARTIAL reduction of the open joint distinctness

The open core (Layer 2) is: the `2^κ` pieces `𝓕_{j_1}^{±}⊗𝓕_{j_2}^{±}⊗𝓕_{j_3}^{±}` of `[2]_*𝓖_J`
stay jointly distinct. These `2^κ` pieces carry a `(ℤ/2)^κ` action (the per-factor `±`), and:

> **The `[−1]`-distinctness theorem handles the `(ℤ/2)^κ`-related pairs** — any two pieces differing
> by flipping signs on a subset of factors are non-isomorphic (each factor `𝓕_{j_i}≇𝓕_{j_i}^{[−1]}`,
> proved, plus twist-distinctness across factors).

So the *only* remaining open pairs are the **cross-`J`** ones (different index multisets), not the
`(ℤ/2)^κ`-symmetric ones. This does not close Layer 2, but it **removes the `2^κ`-arity pairs from the
open list** — the arity growth's "internal" pairs are handled; only genuine cross-class conspiracy
remains. A real (if partial) dent in the exact obstruction.

## 3. The relative norm = a reusable fold-transformation (beyond `R_3`)

`N(α)=α_0²−ηα_1²=α\overline{α}` turns any `a↦a²` fold into an *exact per-object* relative norm. It
applies verbatim to:
- **the twist sums `T_j`** (fold on `a` inside the sum → level-`s/2` norm form);
- **the MCA rung** `agr_n = 2\,agr^{(2)} + S` (`Rung.lean`) — the `S` sign-layer is the odd part
  `α_1`, so the rung IS `α↦(α_0,α_1)`, and `N` is its norm;
- **the condensate** `f(X)=h(X²)` pullbacks (`condensate_findings §2`) — the fold-invariant sublist
  is the `α_1=0` locus.

So the relative-norm identity is a **corpus-wide transformation**: wherever an `a↦a²` fold appears
(and it appears in *every* track — list, MCA, condensate), it now has an exact per-object norm form,
unifying their descent analyses under one algebraic map.

## 4. The A0(5) `D_χ` bound = a reusable distinctness engine

A0(5) proved 𝓕_j pairwise distinct via `|D_χ|≤2p^{3/2}` (Gauss/Jacobi collapse + one Weil bound);
this session *reused it verbatim* at `(j,−j)` for the `[−1]`-distinctness. The pattern —
**reduce any "these two sheaves are non-isomorphic" question to a `D_χ`-type nested-Gauss-collapse +
single Weil bound** — is now a proven, `d`-uniform engine. Candidate next targets: the curve-track
sheaves (fork #5, `CurveDichotomy.lean`), and *partial* cross-`J` tensor distinctness (§2's remaining
pairs), where a `D_χ`-for-tensors collapse might reach some cross-class pairs even if not all.

## 5. Density-halving = a general regime-connector

The fold halves `ρ=s/√p` (`V_fold_density_synthesis.md`). This is not specific to `R_3`: **any**
critical-density (`ρ≈1`) object with an `a↦a²` structure — the MCA list `Λ_max`, the condensate count,
the twist mixing — folds to lower `ρ`, connecting its open critical regime to its proved sparse
regime. A uniform "critical ⟸ fold ⟸ sparse" template, with the per-rung loss the only variable.

## 6. `[2]`-pushforward unifies the list and MCA folds; connects to `SelfInversive.lean`

The MCA rung (`agr=2agr²+S`, `Rung.lean`) and the list fold are both `[2]`-descents; the pushforward
`[2]_*` formalizes both as one sheaf operation. And the reflection identity `T_j(−t)∼\overline{T_{−j}}(t)`
is a **self-inversive functional equation** — the same shape as `SelfInversive.lean`'s objects — so the
twist family joins the corpus's self-inversive/functional-equation catalogue, a structure the Lean
side already reasons about.

## Net: the ramifications, ranked

| unlocked | status | value |
|---|---|---|
| assembly Gram `(J,J')↦(−J,−J')` symmetry | **[DERIVED+VERIFIED]** | halves Layer-2 class pairs |
| assembly is Mellin-dual to the fold (`χ²` in `M_j`) | **[OBSERVATION]** | fold-tower is the native recursion |
| `[−1]`-distinctness handles the `(ℤ/2)^κ` pieces of `[2]_*𝓖_J` | **[THEOREM-derived]** | removes arity pairs from the open list; cross-`J` only remains |
| relative norm = corpus-wide fold-transformation | **[DERIV]** | unifies list/MCA/condensate descents |
| A0(5) `D_χ` = reusable distinctness engine | **[METHOD]** | curve track; partial cross-`J` tensor |
| density-halving = general critical⟸sparse connector | **[TEMPLATE]** | applies to every track |

**The single inspiring statement:** the fold `a↦a²` is the corpus's fundamental operation, and this
session made it *exact and unified* — as the relative norm (arithmetic), the `[2]`-pushforward
(geometry), `χ²` (Mellin/assembly), density-halving (regime), and the MCA rung (protocol). The open
core is now the ONE place the fold's per-rung loss is not yet controlled — the cross-`J` joint
distinctness — with everything around it (diagonal descent, `(ℤ/2)^κ` pairs, the symmetries) proved
or handled. That is the most structured the problem has ever been.
