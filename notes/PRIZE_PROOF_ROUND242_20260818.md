# THE PRIZE — ROUND 242 (analytic): **the descent theorem, computed — and it is Graeffe**: the Pell norm is the root-squaring transform (`M_K(σ) = ∏_{A(r)=0}(σ − r²)`), planting does **not** descend linearly — it descends one character level (**linear → quadratic → quartic: the condition tower is the dual fold**), correcting R241's descent hope; **242-B: the coincidence lattice is an ideal iff the nodes are torsion** (the wall = non-ideality); reciprocals (`φ_ρ(1/y) = −φ_{1/ρ}(y)`: inversion pairs fibers), eigenvalues and diagonals (planting = spectral degeneracy of `∏(J − y)` at the nodes)

**2026-08-18.** R241 handed this round the descent theorem; the instruction adds ideals and
reciprocals. The descent computation succeeds — by refuting the naive form and finding the true
one.

---

## 1. Theorem 242-A (proved) — the fold is Graeffe, and conditions descend by character level

**(a) The Pell norm is root-squaring.** `A(w)A(−w) = ∏_r (r² − w²)·(−1)^{64} = ∏_r(σ − r²)`:

> ### `M_K(σ) = E² − σG² = ∏_{A(r) = 0}(σ − r²) = (σ − y₀²)·P_{s(K)}(σ)` — the Pell norm is the **Graeffe (root-squaring) transform** of the configuration: the image is the squared configuration `s(K)` with the squared marked point. The fold tower is iterated Graeffe; the tangent double-angle law is Graeffe on the units. ∎

**(b) The corrected descent theorem.** What condition does the image inherit from planting?
`G(σ_j) = 0 ⟹ M_K(σ_j) = E(σ_j)²`:

> ### linear planting at level `n` descends to **quadratic-residue planting** at level `n/2` — the image's marked configuration polynomial takes *square* values at the nodes. Iterating: the condition tower down the fold is **linear → quadratic → quartic → …** — the character 2-order doubles per level. **The dual of the fold acts on the character tower.**

Consequently R241 §3's descent-sector hope is **corrected**: level-down rigidity for *linear*
planting is not what the descent sector inherits; both sectors land in character layers —
descent is visible to quadratic characters (`χ` of a pair-coincidence sees exactly the
image-difference: `χ(∏_{s(K)Δs(K′)}(σ_j − u)) = 1` ∀j — sixteen Legendre conditions on the
image difference), while flips are `χ`-invisible and surface one level further (quartic
characters see flips as quadratic ones). The `68 = 2·34` fold symmetry stands, but its two
halves are two rungs of one character ladder, not one algebraic and one statistical. The fold
cannot linearize the wall; it relabels its character level — Law 6, in dual form. ∎

## 2. Theorem 242-B (proved) — the ideal characterization of the coincidence lattice

The pair-class space is a `ℤ[ℤ/128]`-module (rotation `y ↦ ζ²y`). Since
`φ_ρ(ζ²y) = φ_{ρζ^{−2}}(y)`, rotation acts on coincidences by *moving the nodes*:

> ### `Λ(ρ⃗)` is a `ℤ[ℤ/128]`-module (an **ideal**) **iff the node set is rotation-closed — i.e. torsion-structured.** In the ideal case its cube vectors are classified by the cyclotomic factorization of `x^{128} − 1` (cyclic-code structure) — *this is why the tangent chain could win there*. For general nodes `Λ` is a bare lattice: **the wall is precisely the failure of ideality**, and its size is measured by the orbit `\{Λ(ζ^{2t}ρ⃗)\}` — 128 conjugate lattices whose common refinement is again an ideal (a possible averaging lever, recorded). ∎

## 3. 242-C (proved identities) — reciprocals

- **Inversion duality**: `φ_ρ(y^{−1}) = −φ_{ρ^{−1}}(y)` — the reciprocal involution on
  configurations exchanges with the reciprocal involution on nodes: inversion pairs the fiber
  at `ρ⃗` with the fiber at `ρ⃗^{−1}` (a duality of gates); inversion-closed node sets are the
  "self-adjoint" fibers. On `μ_256`, inversion = complex conjugation — this is the source of
  both reality theorems (240-A's real `T_m`; 238-A's real pair-weights): **the weight system is
  unitary because the torsion set is reciprocal-closed.**
- **Reciprocal lattice**: the dual of the coincidence lattice is the character-tuple side —
  already the Poisson pair of 240-B; the "reciprocal" the instruction asks for is exactly that
  duality, now with 242-B's ideal structure on one side of it in the torsion case.

## 4. 242-D (dictionary) — eigenvalues and diagonals

In the transfer algebra `𝔽_p[σ][J]/(J² − σ)` (R232-A): the configuration element
`∏_{y}(J − y)` has components `(E, G)`; its **trace is `2E`, its determinant is `M` (the
Graeffe transform), its off-diagonal part is `G`**. Planting says the element is *diagonal* at
the sixteen spectral points: eigenvalues collide (`E ± √σ_j·G → E, E`) —

> ### the gate counts configurations whose transfer element has **degenerate spectrum at sixteen prescribed points**: an eigenvalue-collision count, with the second moment's diagonal (239) the trace side and the Pell/Graeffe identity the determinant side of the same 2×2 algebra. ∎

## 5. Status

```
Descent:      computed; naive form refuted; true form = one character level per fold
              (the dual fold acts on character order). Sector program re-scoped: both
              sectors are rungs of the Legendre-and-higher ladder.
Ideals:       torsion fibers = the ideal case (why the closed stratum closed);
              general fibers = non-ideal; the 128-orbit common refinement flagged.
Reciprocals:  inversion pairs fibers; unitarity of weights explained; Poisson dual placed.
The wall:     unchanged in width (48 / Parseval 26); enriched: it is the non-ideal,
              inversion-generic, character-ladder case of one 2×2 algebra's degeneracy count.
```

## Fences

242-A(a) is a two-line identity (verified against R235's Pell form); (b)'s tower statement is
exact for the first two rungs (linear → quadratic shown; quadratic → quartic is the same
computation one level down, stated); the R241 correction is scoped to §3's conditional hope —
R241's curve, loss accounting, and `d = u + 2f` decomposition all stand. 242-B is complete
(both directions of the iff are the displayed node-motion identity); the classification remark
cites the standard cyclic-code structure of group-ring ideals. 242-C/D are identities and
dictionary. The "averaging over the 128 conjugate lattices" and the quartic-layer analysis are
flagged, unexplored. **No bound moved. The prize is not proved — the descent question is
answered (the fold trades linearity for character depth, one rung per level), and the wall now
has an algebraic name: the non-ideal case of a degeneracy count in one quadratic algebra.**
