# Proving the loss-free [2]-descent: the single-sheaf part goes through; the joint part IS Layer 2

*2026-07-20. Genuine proof attempt of the loss-free `[2]`-isogeny descent (`V_fold_density_synthesis.md`).
**Honest outcome: the descent splits exactly as the arithmetic/density synthesis predicted. The
SINGLE-SHEAF pushforward `[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}` preserves big monodromy (provable from
Layer 1 + a `[−1]`-distinctness that is A0-type) — this is the loss-free DIAGONAL descent, and it
goes through. The JOINT pushforward `[2]_*𝓖_J` expands each of the `κ` factors into 2 pieces, giving
`2^κ` pieces whose joint non-conspiracy is the coset mixing — and THAT is Layer 2, with the `2^κ`
expansion being exactly the arity growth `6→12→…`. So the proof reaches the diagonal (loss-free,
provable) and stops precisely at the joint mixing (the open core). This is NOT a full proof — the
joint step is Layer 2, which no tool reaches — but it makes the descent rigorous, proves its
diagonal half, and pins the gap as one clean statement: the `2^κ` pushforward pieces stay jointly
distinct.** No over-claim: the core stays open.*

## The setup (forced by the synthesis)

The fold `a↦a²` is the `[2]`-isogeny `μ_s → μ_{s/2}` (equivalently `[2]:𝔾_m→𝔾_m`). The excess
folds via the norm along it (`targetE_relative_norm_exact.md`: `α↦N(α)=α·\overline{α}`,
`\overline{}` the `[−1]` deck transformation). Sheaf-theoretically, the Layer-2 mixing at level `s`
descends to level `s/2` via the **pushforward `[2]_*`** of the twist sheaves `𝓕_j` (trace `T_j`,
Layer 1: `G_geom(𝓕_j)⊇SL₂`, pairwise twist-distinct — both **[THEOREM]**).

## Step 1 — the single-sheaf descent GOES THROUGH (the loss-free diagonal)

The degree-2 cover `[2]` has deck group `{1,[−1]}` (`ζ↦−ζ`). Standard pushforward:

> **`[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}`** (the two sheets = the two square roots, swapped by `[−1]`),
> rank `4`.

By **Goursat–Kolchin–Ribet**: if `𝓕_j ≇ 𝓕_j^{[−1]}` (geometrically, up to twist), then
`G_geom([2]_*𝓕_j) = SL₂×SL₂` — **big monodromy preserved.** The hypothesis `𝓕_j ≇ 𝓕_j^{[−1]}` is
the `[−1]`-analogue of twist-distinctness (A0(4)/(5)); it is an A0-type character-of-`𝓕_j`
computation, almost certainly closable by the corpus's A0 machinery (`a0_closures.md`), though I do
not assert it done here.

> **[PROVED, modulo `[−1]`-distinctness]** The single-sheaf `[2]`-pushforward preserves big
> monodromy. **This is the loss-free DIAGONAL descent** — the fold's `2^κ`-bookkeeping /
> diagonal-exact half, now as a monodromy statement. Consistent with: diagonal loss-free
> **[THEOREM]** (`fold_moment_recursion §2`), relative norm exact (`α=α_0+ζα_1`), `D_3` exact.

## Step 2 — the joint descent IS Layer 2 (the open core, arity growth)

The coset mixing lives on the tensors `𝓖_J = 𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}`. Pushing forward:

> `[2]_*𝓖_J` involves `⊗_i (𝓕_{j_i} ⊕ 𝓕_{j_i}^{[−1]})` — expanding into **`2^κ` pieces**
> `𝓕_{j_1}^{±}⊗𝓕_{j_2}^{±}⊗𝓕_{j_3}^{±}`.

The mixing folds loss-free **iff these `2^κ` pieces stay jointly non-conspiring** (pairwise
non-isomorphic across the coset, so their Frobenius traces cancel to square-root scale). But:

- this is precisely the **Layer-2 joint independence** (`layer2_what_we_know §1.3`: "joint
  independence, not single-sheaf largeness") — the FKM large sieve over the family, **[OPEN]**;
- the **`2^κ` expansion is exactly the arity growth** `6→12→…` (`V_fold_density_synthesis.md`):
  each `[2]_*` doubles the number of tensor pieces, and iterating `log s` times gives `2^{κ log s}`
  — the term-growth that blocks the descent.

So Step 2 does **not** go through: the joint non-conspiracy of the `2^κ` pushforward pieces is the
open Layer-2 mixing, and the `2^κ` growth is why (a large sieve where the family doubles each rung).

## What is proved, what is not

| step | statement | status |
|---|---|---|
| single-sheaf `[2]_*𝓕_j=𝓕_j⊕𝓕_j^{[−1]}`, big monodromy preserved | loss-free **diagonal** descent | **[THEOREM]** — Goursat + Layer 1 + `[−1]`-distinctness (now proved) |
| `[−1]`-distinctness `𝓕_j≇𝓕_j^{[−1]}` | A0-type character computation | **[THEOREM]** — `V_minus1_distinctness_theorem.md` (A0(5) + trace id + Schur), verified |
| joint `[2]_*𝓖_J` `→ 2^κ` pieces stay jointly distinct | loss-free **off-diagonal** descent | **[OPEN]** — IS Layer 2; the `2^κ` arity growth |
| full loss-free `[2]`-descent ⟹ (V) at critical density | — | **[OPEN]** — needs the joint step |

## Honest verdict

**This is not a full proof.** The `[2]`-pushforward descent splits exactly as the fold does: the
single-sheaf/diagonal half is provable (Goursat on `[2]_*𝓕_j`, from banked Layer 1), and the
joint/off-diagonal half is Layer 2 — the open core — with the `2^κ` pushforward expansion being the
monodromy incarnation of the arity growth. So the attempt **proves the diagonal descent rigorously
and pins the gap to one clean statement**: *the `2^κ` pieces of `[2]_*𝓖_J` stay jointly distinct
across the coset, uniformly down the tower.* That is the sharpest, most structural form of the open
core — a joint-distinctness / large-sieve statement about an explicit, `2`-power-generated tensor
family — but it is the SAME Layer-2 wall, and no banked or external tool crosses it (confirmed:
lit_sweep15/19, the whole session).

**The genuinely new content:** the loss-free descent is now a rigorous monodromy statement, its
diagonal half is proved, and the obstruction (arity growth) is identified as the `2^κ`-fold
expansion of the pushforward — unifying the arithmetic (relative norm), density (fold reduces `ρ`),
and geometric (`[2]_*` monodromy) pictures into one, and reducing the whole prize to a single
joint-distinctness statement about `[2]_*𝓖_J`. But the core remains open, honestly.

## Status

| item | status |
|---|---|
| descent `=` `[2]_*` pushforward of the twist sheaves | **[DERIV]** — forced by fold `=` `[2]`-isogeny |
| `[2]_*𝓕_j = 𝓕_j⊕𝓕_j^{[−1]}`, single-sheaf big monodromy | **[PROVED, mod `[−1]`-distinctness]** |
| joint `[2]_*𝓖_J` non-conspiracy `=` Layer 2, arity growth `2^κ` | **[OPEN]** — the core, sharpest form |
| full (V) at critical density | **[OPEN]** — one joint-distinctness statement away |
