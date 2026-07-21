# Lemma (JD-alg): algebraic `2^κ`-distinctness of `[2]_*𝒢_J`

*2026-07-20. One-page bank of the algebraic half of joint `[2]`-pushforward
distinctness. Assembled from A0(5), the `[−1]`-reindex, and GKR/I3. Does **not**
claim Layer-2 mixing. Details/verification: `V_joint_distinctness_attack.md`,
`experiments/V_joint_distinctness_reindex.py`.*

## Setup

`p` odd, `d∣p−1`, `ρ` of order `d`, `𝓕_j` (`j≢0 mod d`) the Layer-1 rank-2 sheaves
(`G_geom ⊇ SL₂`, pairwise twist-distinct by A0(5) [THM]). Deck involution `[−1]`,
and ([THM], `V_minus1_distinctness_theorem.md`)

> `𝓕_j^{[−1]} ≅ 𝓕_{−j} ⊗ L'`, `L' = (det 𝓕_{−j})^{−1}`.

For `J = (j_1,…,j_κ)` with each `j_i ≢ 0`, and `ε ∈ {±1}^κ`, set

> `H_{J,ε} := ⊗_{i=1}^κ 𝓕_{j_i}^{ε_i}`, `𝓕_j^+ := 𝓕_j`, `𝓕_j^- := 𝓕_j^{[−1]}`,
> `ε·J := (ε_1 j_1,…,ε_κ j_κ)`, `𝒢_K := ⊗_i 𝓕_{k_i}`.

## Lemma

**(Reindex.)** `H_{J,ε} ≅ 𝒢_{ε·J} ⊗ L_ε` for an explicit rank-1 `L_ε` (product of the
`L'` factors for negative signs). In particular `{H_{J,ε}}_ε` is twist-equivalent to
a subfamily of `{𝒢_K}_K` — the `[2]`-expansion creates **no new** geometric classes.

**(Multiset criterion.)** By A0(5) + Goursat–Kolchin–Ribet / I3 [THM]:

> `H_{J,ε} ≅ H_{J,ε'} ⊗ L` (some rank-1 `L`)
> `⟺` `{ε_i j_i} = {ε'_i j_i}` as multisets in `(ℤ/d)^κ / S_κ`.

**(Generic `J`.)** If all `|j_i|` are distinct and no `j_i + j_k ≡ 0 (mod d)`, then
every nontrivial sign flip changes the multiset, hence the `2^κ` pieces
`{H_{J,ε}}` are pairwise non-isomorphic up to rank-1 twist.

**(Colliding `J`.)** Whenever two sign patterns determine the same multiset
(e.g. `κ=2`, `J=(1,−1)`, `ε=(+,+)` vs `(−,−)`), the corresponding pieces are
twist-isomorphic — and this is exact, not approximate (verified: collide-off/diag
`= 1` at traces).

## Scope

| claim | status |
|---|---|
| (JD-alg) generic `J` | **[THEOREM]** — A0(5) + reindex + GKR/I3 |
| Multiset criterion sharp on collisions | **[THEOREM]** — criterion; verified `κ=2` |
| Coset mixing / large sieve of `{𝒢_J}` at `d≈√p` | **not claimed** — that is (JD-mix) / Layer 2 |

**Consequence for the fold program.** Algebraic `2^κ`-distinctness is closed.
The joint half of the loss-free `[2]`-descent reduces exactly to (JD-mix), which
by resonant-class degeneration (`layer2_monodromy_attempt.md` §3,
`prove_B2_assemble.md` §3.1) **is** the additive seed Vinogradov / conic `O(1)`.
