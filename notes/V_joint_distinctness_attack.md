# Joint 2^κ distinctness of `[2]_*𝒢_J`: algebraic half reduces to A0+Goursat; mixing stays Layer 2

*2026-07-20. Face (2) of the Target E open core, after the diagonal `[2]`-descent /
`[−1]`-distinctness theorem (`V_minus1_distinctness_theorem.md`,
`V_two_pushforward_proof_attempt.md`). **Attack: reduce algebraic joint distinctness of
the `2^κ` signed pushforward pieces to finitely many A0-type index checks + banked
GKR/I3, via the reindexing `𝓕_j^{[−1]} ≅ 𝓕_{−j}⊗L'`. Outcome: the reduction is LIVE for
the algebraic statement (generic `J`: theorem-shaped; colliding `J`: criterion sharp,
verified). It does NOT close the joint half of the loss-free descent — that half is the
coset large sieve, and reindexing shows the expanded family is the same as `{𝒢_J}`.
Status: algebraic within-`J` **LIVE**; Layer-2 mixing **BLOCKED** (same open core).**
Experiment: `experiments/V_joint_distinctness_reindex.py`.*

## 1. The single cleanest open statement (after `[−1]`-distinctness)

Diagonal `[2]`-descent is unconditional (`V_minus1_distinctness_theorem.md`):
`[2]_*𝓕_j = 𝓕_j ⊕ 𝓕_j^{[−1]}` has `G_geom = SL₂×SL₂`. The joint half
(`V_two_pushforward_proof_attempt.md` Step 2; `fold_structure_ramifications.md` §2)
asks about the `2^κ` pieces of the tensor pushforward

> `H_{J,ε} := ⊗_{i=1}^κ 𝓕_{j_i}^{ε_i}`, `ε ∈ {±1}^κ`,
> `𝓕_j^+ := 𝓕_j`, `𝓕_j^- := 𝓕_j^{[−1]}`.

After `[−1]`-distinctness, the `(ℤ/2)^κ`-related pairs inside one `J` are already
non-isomorphic at the *factor* level. What remained was phrased as "cross-`J` /
joint non-conspiracy." Splitting algebra from mixing:

> **(JD-alg, algebraic).** For fixed non-degenerate `J`, the pieces `{H_{J,ε}}_ε` are
> pairwise non-isomorphic up to rank-1 twist, except exactly when two sign patterns
> determine the same projective multiset of factors.
>
> **(JD-mix, open core).** Square-root cancellation of the coset sum of Frobenius
> pairings among the family `{H_{J,ε}}` (equivalently `{𝒢_J}`), uniformly at
> `d ≈ √p` — i.e. Layer 2 (`layer2_what_we_know.md`).

**(JD-alg) is no longer the load-bearing open statement** (see §2–§3). The single
cleanest open statement still standing after `[−1]`-distinctness is:

> **Open (JD-mix / Layer 2).** With `𝒢_J = ⊗_{i≤κ} 𝓕_{j_i}` the usual twist tensors
> (`κ=3` prize),
> `\big|\sum_{(J;J')\ \mathrm{non\text{-}paired}} ⟨𝒢_J,𝒢_{J'}⟩\big|
> \le C^κ\,\mathrm{poly}(s)\,d^{\,2κ−3/2}\,p^{κ−1/2}`
> uniformly for `d ≈ √p` — the coset large sieve / joint non-conspiracy of the family.
> Equivalently: the joint half of the loss-free `[2]`-descent of Layer-2 mixing.

(The signed expansion does not enlarge the family beyond `{𝒢_J}` — §2.)

## 2. Attack: reindex signed pieces → unsigned tensors + finite multiset checks

**Banked input** (`V_minus1_distinctness_theorem.md`):

> `𝓕_j^{[−1]} ≅ 𝓕_{−j} ⊗ L'`, `L' = (det 𝓕_{−j})^{−1} = L_{ρ^{2j}}⊗W^{−1}`.

Therefore, for every sign pattern `ε`,

> `H_{J,ε} ≅ 𝒢_{ε·J} ⊗ L_ε`, `ε·J := (ε_1 j_1,…,ε_κ j_κ)`,
> with `L_ε` an explicit rank-1 product of the `L'` twists.

So the `2^κ` signed pieces of one `[2]_*𝒢_J` are, up to twist, just the ordinary
tensors `𝒢_{ε·J}` obtained by independently flipping signs of the indices. In
particular the `[2]`-expanded family `{H_{J,ε}}_{(J,ε)}` is twist-equivalent to a
subfamily of `{𝒢_J}_J` — **no new sheaves**.

**Finite A0-type criterion.** By banked Layer-1 GKR/I3 (pairwise projective
distinctness A0(5) + Goursat on generic classes; `layer2_monodromy_attempt.md` Step 1,
`M1_goursat_2kappa.md`):

> `𝒢_A ≅ 𝒢_B ⊗ L` (some rank-1 `L`) ⟺ the index multisets match (paired).

Hence for fixed `J`:

> `H_{J,ε} ≅ H_{J,ε'} ⊗ L` ⟺ `{ε_i j_i} = {ε'_i j_i}` as multisets mod `d`.

Checking (JD-alg) is a **finite combinatorial comparison** of the `2^κ` sign
patterns' index multisets — `O(4^κ)` equality checks of residues mod `d`, the same
comparisons A0(5) already reasons about. No new Weil bound is required.

**Generic vs colliding.**

- **Generic `J`:** all `|j_i|` distinct and no `j_i + j_k ≡ 0 (mod d)`. Then every
  nontrivial sign flip changes the multiset ⇒ all `2^κ` pieces are pairwise
  twist-distinct. **(JD-alg) = THEOREM** from A0(5) + `[−1]`-reindex + GKR/I3.
- **Colliding `J`:** e.g. `κ=2`, `J=(1,−1)`. Flipping both signs yields
  `(−1,1)`, same multiset ⇒ `H_{J,(+,+)} ≅ H_{J,(−,−)}` (literally equal traces
  after commuting factors). (JD-alg) fails exactly on those pairs — predicted, not
  a conspiracy.

## 3. Experimental check (`experiments/V_joint_distinctness_reindex.py`)

| case | observation | reading |
|---|---|---|
| reflection / reindex, `κ=1` | max err `≲ 10^{−12}` (`p∈{41,73,97,113}`) | identity live at traces |
| GENERIC `J=(1,2)`, `κ=2` | max off-diag / diag `∈ [0.07,0.22]`; no multiset collision | pieces distinct; ratio drops with `p` |
| COLLIDING `J=(1,−1)`, `κ=2` | collide-off / diag `= 1.0000` exactly; other off-diag smaller | multiset criterion **sharp** |

Decisive: the hoped algebraic reduction is not optional bookkeeping — when the
multiset collides, the correlation is exactly the diagonal (isomorphism), and when
it does not, the correlation is off-diagonal. A0+Goursat + reindex correctly
classifies every pair.

## 4. Status: LIVE / DEAD / BLOCKED

| claim | status |
|---|---|
| `𝓕_j^{[−1]} ≅ 𝓕_{−j}⊗L'` ⇒ signed pieces = reindexed `𝒢_{ε·J}` | **LIVE** — banked + verified |
| (JD-alg) for generic `J` ⟸ finite multiset checks + A0(5) + GKR/I3 | **LIVE** — theorem-shaped; `κ=2` verified |
| Multiset criterion sharp on colliding `J` | **LIVE** — collide-off/diag `=1` exact |
| A0+Goursat algebraic distinctness ⇒ loss-free `[2]`-descent of **mixing** | **BLOCKED** — (JD-alg)≠(JD-mix); expanded family ⊆ `{𝒢_J}` |
| (JD-mix) / Layer 2 coset large sieve at `d≈√p` | **OPEN** — unchanged; Routes A/C/D closed (`layer2_what_we_know.md`) |
| Packaged C&E / FKM tool for the coset sum | **DEAD** — `lit_sweep16_CE_FKM_largesieve.md` |

**Verdict.** The attack **succeeds** at discharging the algebraic reading of "joint
`2^κ` distinctness" as a finite A0+Goursat check (and shows the `[2]`-pushforward
creates no new algebraic family). It **fails** as a route to the joint half of the
loss-free descent: that half is (JD-mix), identical to Layer 2 after reindexing.
Not a re-run of Routes A/C/D — those attacked coset averaging / joint law of `W(t)` /
reality of `d`; this attack closed the algebraic face of Step 2 and pinned the
remainder as the already-named large sieve.

## 5. Next action — done / pivot

**(JD-alg) banked** as `notes/V_JD_alg_lemma.md` (generic `J`: all `2^κ` pieces
twist-distinct; colliding pairs by multiset equality; A0(5) + `[−1]`-reindex +
GKR/I3 only). Algebraic `2^κ`-distinctness is no longer open.

**Pivot (JD-mix).** Resonant-class degeneration (`layer2_monodromy_attempt.md` §3)
identifies (JD-mix) with the additive seed Vinogradov / conic `O(1)`. Gas-class
ratio census (`targetE_gas_ratio_census.md`) is **DEAD**, so the live face is the
collision conic (`conic_subgroup_problem.md`), not excess-class formulas.

Do **not** re-prove the diagonal `[2]`-descent or `[−1]`-distinctness; do **not**
re-run Routes A/C/D.
