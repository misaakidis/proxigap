# THE PRIZE — ROUND 184: the Kleitman/Kruskal–Katona literature is **vacuous for 174-A′** — and the reason corrects R182's dictionary: the prize lives on the **Johnson scheme**, not the Hamming cube, whose continuous limit is the **sphere**

**2026-08-17.** R183 §4 suggested 174-A′ sits in the Sperner/Kleitman/Kruskal–Katona stability
literature. Checked. **It does not**, and the failure is instructive.

## 1. The literature is real and well-developed

- **Sperner stability** is active: near-maximum antichains are concentrated in central layers, with
  sharp thresholds for how many layers ([Dedekind/sparse-Sperner, arXiv:2411.03400](https://arxiv.org/abs/2411.03400);
  [random Sperner, arXiv:2205.11630](https://arxiv.org/abs/2205.11630)).
- **Kruskal–Katona stability** exists in the form 174-A′ would want — *"if the size is close to the
  maximum, the hypergraph is structurally close to the extremal one"*
  ([Keevash, *Shadows and intersections: stability and new proofs*](https://arxiv.org/abs/0806.2023);
  [*Stability theorems for some Kruskal–Katona type results*, arXiv:2006.04848](https://arxiv.org/pdf/2006.04848)).
- **Harper/vertex-isoperimetry stability in the cube**
  ([Keevash](https://people.maths.ox.ac.uk/keevash/papers/vip-journal.pdf)) is exactly the tool
  R164 reached for.

## 2. Why none of it bounds 174-A′

Valid supports form an **up-set** (if `U` supports a coset element, so does every `T ⊇ U`), so the
list is the antichain of *minimal* valid supports, and **purity says that antichain lies in one
layer** (R176). That is genuinely Sperner-shaped — but:

> ### Sperner bounds any antichain in `2^{[256]}` by `C(256,128) ≈ 2^{253.7}`. The crystal is `2^{125}`. The bound is **vacuous by 128 bits.**

The same holds for Kruskal–Katona and Kleitman: they bound families by the *ambient* slice, and our
ambient dwarfs the extremal object by more than the entire quantity in question. **The binding
constraint here is algebraic — one linear condition on elementary symmetric functions — not
order-theoretic**, and extremal set theory has no purchase on it.

What Sperner *does* give is descriptive, and R183 §1 stands: the crystal is the full `(1−ρ)`-layer
of the **pair** lattice (`M = 127` ground elements), maximal there by triviality — it is the whole
layer — and at `ρ = 1/2` that layer is the middle one. Naming, not bounding.

**And Keevash's cube-isoperimetry stability applies to R164's compression route — which R165
already refuted at word level** (lists are global, compressions local; the atomic move loses
47–49 of 65 units on the R125 extremal). So that door is closed independently.

## 3. The correction this forces on R182's dictionary

R182 paired the discrete side with the **Hamming scheme** (hypercube, Krawtchouk). That is the
wrong scheme. Our families are `d`-subsets of fixed size — they live on the **slice**, whose
association scheme is the **Johnson scheme `J(n,d)`**, with **Eberlein/dual-Hahn** eigenvalues, not
Krawtchouk. And the continuous limit of the Johnson scheme is not `ℝⁿ` but the **sphere
`S^{n−1}`**, with **Gegenbauer** polynomials.

| | R182 said | corrected |
|---|---|---|
| discrete object | hypercube `{0,1}ⁿ` | **slice `binom([n],d)`** |
| scheme | Hamming | **Johnson** |
| eigenbasis | Krawtchouk | **Eberlein / dual Hahn** |
| continuous limit | `ℝⁿ`, Hermite | **sphere `S^{n−1}`, Gegenbauer** |
| the LP there | Cohn–Elkies (lattice packing) | **Delsarte–Goethals–Seidel (spherical codes)** |

> ### This *tightens* R182 rather than undoing it. Delsarte's spherical-code LP and Cohn–Elkies's sphere-packing LP are the same machinery — Gegenbauer on the sphere, Gaussians in `ℝⁿ`, joined by the standard sphere→space limit. **So both halves of the prize are sphere-packing linear programming**: rung 3 on the sphere (via the Johnson scheme), the given-field residual in `ℝ^{128}` (via RSD). R182's claim of one duality survives; its coordinates were off by one scheme.

## 4. Where 174-A′ actually lives — and the campaign already found it

Stripped of the poset language, 174-A′ asks: *how many `d`-subsets of `μ_n` can satisfy one
prescribed linear condition on their elementary symmetric functions?* That is **subset counting
with a prescribed symmetric-function value over a finite field** — the polynomial-method /
inclusion-matrix-rank world, not extremal set theory. And that literature is exactly the one R172
§6 already identified: **Cheng–Wan and the Li–Wan sieve** (deep holes of RS codes ⟷ subset sums),
which solve the *dense* version and fail to transfer only because the prize sits at **mean one**,
where equidistribution has zero averaging margin.

So the literature search closes a loop rather than opening a door: the right reference was found
two rounds before it was looked for, and the obstruction is the one already recorded.

## 5. Net

- **Sperner / Kleitman / Kruskal–Katona stability: checked, real, and vacuous here** (by 128 bits).
  R183 §4's suggestion is withdrawn.
- **Keevash's cube isoperimetry** fits R164's compression route, already refuted in R165.
- **R182's dictionary is corrected**: Johnson, not Hamming; Gegenbauer on the sphere, not Krawtchouk
  on the cube — and the correction *strengthens* the unification, since both sides become
  sphere-packing LP.
- **174-A′'s real home is Cheng–Wan/Li–Wan**, with the mean-one obstruction already priced (R172 §6).

## Fences

§1's citations are from search results, read at abstract level — the stability statements are as
summarised there, not verified line by line against the papers. §2's "vacuous by 128 bits" is an
exact comparison of `C(256,128)` with the crystal's `C(127,63)`. §3's scheme correction is standard
association-scheme theory (Johnson ⟷ Eberlein/Hahn; sphere ⟷ Gegenbauer); the sphere→`ℝⁿ` limit
joining Delsarte to Cohn–Elkies is standard but **no theorem is transported across it here**. §4
restates R172 §6. **No bound moved. The prize is not proved.**
