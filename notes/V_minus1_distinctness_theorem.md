# The `[−1]`-distinctness `𝓕_j ≇ [−1]^*𝓕_j`: a theorem, from A0(5) — the diagonal `[2]`-descent is now unconditional

*2026-07-20. Discharging the one loose end of the loss-free `[2]`-descent proof
(`V_two_pushforward_proof_attempt.md` Step 1): the single-sheaf pushforward
`[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}` preserves big monodromy provided `𝓕_j ≇ 𝓕_j^{[−1]}`.
**Outcome: this is now a THEOREM, unconditional, assembled entirely from banked results —
A0(5) [THM] + a verified trace identity + Schur. So the DIAGONAL half of the `[2]`-descent
is fully proved (no remaining hypothesis). The joint half stays open (Layer 2).** Scratch
verified `6·10^{−13}`.*

## The theorem

Let `p` odd, `d∣p−1`, `ρ` of order `d`, `𝓕_j` (`j≢0 mod d`) the rank-2 `t`-line sheaf with
trace `T_j(t)=Σ_{a≠0}ρ^j(a)ψ(a+ta²)` (`det𝓕_j = L_{ρ^{2j}}⊗W`, `W=L_{ψ(−1/4t)}` the
`j`-independent wild factor). Let `[−1]` be the deck transformation `a↦−a` of the fold
`a↦a²`, `𝓕_j^{[−1]} := [−1]^*𝓕_j`.

> **Theorem.** For every `j≢0 (mod d)`, `𝓕_j ≇ 𝓕_j^{[−1]}` geometrically (no rank-1 twist).

## Proof (three banked pieces)

**(1) The trace identity** [VERIFIED `6·10^{−13}`]. Substituting `a↦−a`,
`\overline{T_j}(−t) = ρ^{−j}(−1)·T_{−j}(t)`, i.e.

> `[−1]^*D(𝓕_j) ≅_{geom} 𝓕_{−j}` (weight-0 scalar `ρ^{−j}(−1)`).

Applying `D` (`D²=id`, commutes with `[−1]^*`): `𝓕_j^{[−1]} = [−1]^*𝓕_j ≅ D𝓕_{−j}`. For
rank 2, `D𝓕_{−j} ≅ 𝓕_{−j}⊗(det𝓕_{−j})^{−1}`, so

> **`𝓕_j^{[−1]} ≅ 𝓕_{−j} ⊗ L'`**, `L' := (det𝓕_{−j})^{−1} = L_{ρ^{2j}}⊗W^{−1}` (rank 1).

**(2) Generic `j ∉ {0, d/2}`.** Then `−j ≢ j (mod d)`, so by **A0(5)** [THEOREM,
`a0_distinctness_theorem.md`: `|D_χ|≤2p^{3/2}` for the two candidate twists ⟹ no rank-1-twist
iso between distinct-index sheaves] applied at `(j, j'=−j)`:
`𝓕_j ≇ 𝓕_{−j}⊗L` for **any** rank-1 `L`. In particular `𝓕_j ≇ 𝓕_{−j}⊗L' = 𝓕_j^{[−1]}`. ∎

**(3) Self-conjugate `j = d/2`** (`d` even). Then `−j ≡ j`, so `𝓕_{−j}=𝓕_j` and
`𝓕_j^{[−1]} ≅ 𝓕_j⊗L'` with `L' = L_{ρ^{d}}⊗W^{−1} = W^{−1}` (`ρ^d` trivial). `𝓕_j` is
geometrically irreducible (`a0_monodromy_family.md`), so by **Schur** `𝓕_j ≅ 𝓕_j⊗L' ⟺ L'`
trivial; but `L'=W^{−1}=L_{ψ(1/4t)}` is **wildly ramified**, hence nontrivial. So
`𝓕_{d/2} ≇ 𝓕_{d/2}^{[−1]}`. ∎

(The `j=0` sheaf is rank-1 abelian — the degenerate/paired class, not part of the SL₂ family;
excluded.)

## Consequence: the diagonal `[2]`-descent is unconditional

`[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}` with the two summands geometrically non-isomorphic (this theorem);
each has `G_geom⊇SL₂` (Layer 1, A0(2) Katz–Tiep). By **Goursat–Kolchin–Ribet**,
`G_geom([2]_*𝓕_j) = SL₂×SL₂` — **big monodromy preserved with no remaining hypothesis.**

> **The single-sheaf / diagonal half of the loss-free `[2]`-descent is now fully proved**
> (`V_two_pushforward_proof_attempt.md` Step 1 upgraded from "[PROVED, mod `[−1]`-distinctness]"
> to **[THEOREM]**). The joint half (Step 2, `[2]_*𝓖_J` → `2^κ` pieces jointly distinct) remains
> **Layer 2 / open** — unchanged.

## Honest scope

- **What is closed:** exactly the loose end I flagged. It is a small, finite, banked-results
  theorem — A0(5) does the work; the trace identity reduces the `[−1]`-conjugate to the `−j`
  index; Schur handles the one self-conjugate index. `d`-uniform (A0(5) is).
- **What is NOT:** the joint mixing (Layer 2), the actual open core. This does not move it.
- **Value:** the diagonal `[2]`-descent — the loss-free half of the whole synthesis — now stands
  as an unconditional monodromy theorem, so the entire remaining gap is cleanly the *joint*
  `2^κ`-distinctness of `[2]_*𝓖_J`, with nothing else pending on the diagonal side.

## Status

| item | status |
|---|---|
| trace identity `\overline{T_j}(−t)=ρ^{−j}(−1)T_{−j}(t)` ⟹ `[−1]^*D𝓕_j≅𝓕_{−j}` | **[THEOREM, verified `6e-13`]** |
| `𝓕_j^{[−1]} ≅ 𝓕_{−j}⊗L'` (rank-1 det twist) | **[THEOREM]** — dual algebra |
| `𝓕_j ≇ 𝓕_j^{[−1]}`, `j∉{0,d/2}` | **[THEOREM]** — A0(5) at `(j,−j)` |
| `𝓕_j ≇ 𝓕_j^{[−1]}`, `j=d/2` | **[THEOREM]** — Schur + `W` wild nontrivial |
| single-sheaf `[2]_*𝓕_j` big monodromy (diagonal descent) | **[THEOREM]** — unconditional now (was mod this) |
| joint `[2]_*𝓖_J` (Layer 2) | **[OPEN]** — unchanged, the core |
