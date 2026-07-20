# Proving the Gaussian via monodromy Layer 2: how far the argument genuinely reaches, and the exact gap

*2026-07-20. Attempting the deepest open core — the Gaussian equidistribution
`|P(ξ)|/√s → complex Gaussian`, equivalently `(V)`/Layer 2, via the Tannakian
monodromy route (`moment_assembly_w2.md`, `layer2_what_we_know.md`,
`tannakian_assembly_identify.md`). **Honest outcome: the monodromy argument
provably reaches the PER-CLASS near-orthogonality (via Goursat–Kolchin–Ribet on
the banked Layer 1 + twist-distinctness), but that is exactly Layer 1 / the
triangle bound `d^5`. The Gaussian needs the SUMMED cancellation `d^5→d^4`, which
is NOT per-class orthogonality but a LARGE SIEVE over the growing tensor family
`{𝓖_J}` — and that large sieve, uniform in `d` at critical density `d≈√p`, is the
irreducible open core. I did not prove it; I sharpened it, and unified two of its
six faces.** No new claim is banked as proved.*

## The target, sheaf-theoretically

`R_k = (1/p²)Σ_ξ |P(ξ)|^{2k}`, and `R_k = k!s^k(1+o(1)) = D_k` is the complex-Gaussian
moment law (`E|Z|^{2k}=k!`). By the assembly identity **[THM, verified]**
(`moment_assembly_w2.md` §1), at `k=3`:

  `F_3(J;J') = ⟨C3_J, C3_{J'}⟩ / (p²(p−1)^4)`,  `C3_J = M_{j_1}⊛M_{j_2}⊛M_{j_3}`,
  `M_j[χ] = g(ρ^jχ²)g(χ̄)`,

and `C3_J = Mellin(𝓖_J)`, `𝓖_J = 𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}` (tensor of the Gauss-pair /
hypergeometric kernel sheaves). So the Gaussian `⟺` **Tannakian orthogonality of
distinct `𝓖_J`** (Katz *Convolution and Equidistribution*).

## Step 1 — what the banked edges DO give (per-class, via GKR)

Layer 1 **[THEOREM]**: each `𝓕_j` is irreducible with `G_geom ⊇ SL₂` (Katz–Tiep). Twist-
distinctness A0(4)/(5) **[THEOREM]**: the `𝓕_j` are pairwise geometrically non-isomorphic
up to rank-1 twist. Then **Goursat–Kolchin–Ribet** gives, for a *generic* class
(`j_1,j_2,j_3` distinct):

- `𝓖_J = 𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}` is **irreducible** (external tensor of irreducibles),
  `G_geom(𝓖_J) = ` image of `SL₂×SL₂×SL₂` under `V⊠V⊠V` — this is **I2**;
- `𝓖_J ≅ 𝓖_{J'}` geometrically `⟺` the index multisets match `⟺ J∼J'` (paired) — **I3**;
- so for non-paired generic `(J;J')`, `𝓖_J⊗𝓖_{J'}^∨` has **no trivial geometric
  sub-object**, hence by Weil II `⟨C3_J,C3_{J'}⟩ = O(\mathrm{rank}·√{\#pts})` — the pure
  **square-root / Weil** scale, no main term.

**This is real and follows from banked edges.** But note precisely what it is:
per-class `|⟨C3_J,C3_{J'}⟩| ≲ p^{6}(p−1)^{3}` (Cauchy–Schwarz / Weil scale) — which is
**Layer 1 / the triangle bound `|NP| ≤ d^5 p^{7/2}`**, already banked. GKR upgrades the
per-class *statement* to genuine orthogonality-of-irreducibles, but the *bound it yields
after summing pointwise* is still the triangle.

## Step 2 — where it stops: the sum, not the term (the large sieve)

The Gaussian needs `|Σ_{(J;J')\,\mathrm{non\text{-}paired}} F_3| ≤ d^{4}p^{7/2}` — one
factor of `d` **below** the triangle. Summing the per-class Weil bounds gives
`Σ ~ d^{2κ−1}·p^{κ−1/2} = d^5 p^{7/2}` (triangle) — the extra `d`-saving must come from
**cancellation among the `~d^{2κ−1}` classes**, not within each. That is a
**large-sieve / second-moment statement over the family `{𝓖_J}`**:

> **The open core, sharply.** Bound `Σ_{J,J'}|⟨C3_J,C3_{J'}⟩|` by exploiting that the
> `𝓖_J` are *spread out* in the Tannakian group `G_arith` — a large sieve for the triple
> Gauss-pair convolutions, **uniform in `d`** as the family grows, at `d≈√p`.

This is **face (d)** (FKM sums-of-products) `=` **face (c)** (Tannakian orthogonality):
the same large sieve. GKR handles per-class (I2/I3); the **rate uniform in `d` (I4)** is
what is open — and it is open because the family size (`~d^{2κ−1}` sheaves) grows *as
fast as* the cancellation target, so this is a large sieve where **#sheaves ≈ conductor**
— the critical-density frontier. FKM's large sieve is packaged for *fixed* families /
bounded conductor; the growing-family-at-`√p` version is `[NOT FOUND]` (lit_sweep13,
lit_sweep15; Katz C&E predicts cross-orthogonality but "not packaged for `C3_J`").

## Step 3 — where the resonant classes send it back to the additive `O(1)`

The sum is *not* only over generic classes. **Degenerate/resonant classes** (repeated
indices, e.g. `(0,1,1)`) make `𝓖_J` **reducible** — `𝓕_j⊗𝓕_j ⊃ 𝟙 ⊕ Sym²` contains a
rank-1 (trivial-ish) constituent — so distinct resonant `𝓖_J, 𝓖_{J'}` can **share** that
constituent, giving a genuine main term. `prove_B2_assemble.md §3.1` **[THM]**: on the
matched cosets the twist sum degenerates to the pure counting weight `d^5`, and **`NP` IS
the seed Vinogradov error of `μ_s`**. So the resonant-class constituents *are* the
subgroup additive structure:

> **The AG large sieve and the additive `O(1)` are the same open statement, and they
> meet exactly at the resonant classes** — the shared rank-1 tensor constituents on
> matched cosets are the subgroup Vinogradov count. This is `layer2_what_we_know.md` §1.5
> made mechanical: the degenerate tensor pieces reproduce `max N = O(1)`.

So even the "reduce to generic + bound resonant separately" plan closes the loop back to
the additive core — consistent with every face being one statement.

## Honest verdict

- **Not proved.** The Gaussian = Layer 2 = the assembly conjecture is the open core; this
  note did not close it, and no banked or external tool does (`lit_sweep15/19`,
  first-class-only proof).
- **What genuinely advanced:** the monodromy argument's *per-class* step (I2/I3) is banked
  via GKR on Layer 1 + twist-distinctness — but that is the triangle, not Layer 2. The
  gap is now correctly named: **a `d`-uniform Tannakian/FKM large sieve for triple
  Gauss-pair convolutions at critical density** (unifying faces (c) and (d)), whose
  resonant-class part *is* the additive `O(1)` (unifying with the additive face). One
  genuine class is proved (`first_class_theorem.md`, `d=4`); the frontier is the rank-2
  (odd-`j`, Salié) kernels and, above all, the uniformity as `#sheaves ≈ conductor`.
- **Why it is genuinely hard (not just unfinished):** a large sieve needs the family to be
  *sparser* than the conductor; here they scale together at `d≈√p`. That coincidence is
  the same `√p` wall as Bourgain P5 — the monodromy route does not evade it, it *is* it,
  now stated Tannakianly.

## Status

| item | status |
|---|---|
| assembly identity; `⟺` Tannakian orthogonality of `𝓖_J` | **[THM]** (`moment_assembly_w2.md`) |
| per-class I2 (irreducibility) / I3 (non-iso), generic classes, via GKR | **[banked]** from Layer 1 + twist-distinctness — but `=` triangle `d^5` |
| Layer 2 `d^4` `=` a `d`-uniform large sieve over `{𝓖_J}` (I4) | **[OPEN]** — the irreducible core |
| faces (c) Tannakian `=` (d) FKM large sieve `=` additive `O(1)` (resonant classes) | **[DERIV]** — unified here |
| the Gaussian / Layer 2 proved | **[NO]** — one class only; `#sheaves≈conductor` = the `√p` wall |
