# PRIZE ROUND 586 — THE MERGE FRAME: the whole safety theorem is ONE inductive step (merge two pair-free children by a twisted product); the DEPTH RECURSION `v = 2·min + [tie]` is exact at every level of the tower, so the valuation is a MERKLE TREE with TieMin as the hash and a basis tie costs EXACTLY one step; the AIR pair couples `F_A` with the FRI FOLD of `F_B`, nondegenerate by the pair divisor; and the honest margins — max depth at `n=32` is now `30` of `32`

**2026-08-27. The requested frame, built: unique decoding on the smooth 2-adic domain as
building/verifying a Merkle tree from the horizon, FRI + AIR at every level, no sums, no counting,
no residues mod other primes, no archimedean place.** R584 §1 proved the split is self-similar and
R581 §3 computed its brackets; this round closes the loop into a single biconditional (the theorem
IS the merge step), proves an exact depth recursion that makes the tower's bookkeeping a literal
Merkle tree, identifies the AIR constraint as `F_A ×` (the FRI fold of `F_B`), and stress-tests the
one quantitative conjecture in play. Also recorded: the complex-base (CNS) exploration run before
this round, negative, and what it means. Verification: `experiments/r586_merge_census.py`,
`r586_depth_recursion.py`, `r586_tiemin_tree.py`, `r586_depth_hunt.py`, `r586_exact_margins.py`,
`r586_cns_negative.py`.

---

## 1. THE MERGE FRAME: the theorem is one inductive step `[P]`

Fix `n ≥ 8`, `h = n/2`. Split any configuration `U ⊆ μ_n` by position parity: even positions halve
to `A ⊆ μ_{n/2}`, odd positions to `B` with `U = A ⊔ ζB`, so `F_U(t) = F_A(t)·F_B(ζt)`. Because `h`
is even, antipodal pairs have positions of **equal** parity, hence

> ### `U` is pair-free ⟺ **both** `A` and `B` are pair-free — and every pair `(A, B)` of pair-free configurations on `μ_{n/2}` (masses arbitrary, empty allowed) arises this way, bijectively.

So, writing Rigidity(`n`) for "`e_j(U) ≠ 0` for every pair-free `U ⊆ μ_n` and every `1 ≤ j ≤ m`":

> ### **Rigidity(`n`) ⟺ MERGE(`n/2`)**: for all pair-free `A, B` on `μ_{n/2}`, every coefficient `c_1, …, c_m` of `F_A(t)·F_B(ζt)` is nonzero.

`B = ∅` recovers Rigidity(`n/2`) inside MERGE(`n/2`), so the induction is well-founded and the base
(`n = 4`: mass `≤ 2`, `e_1 = ±1±i`, `e_2` a unit) is inspection. **The entire safety theorem is the
single statement "every merge is rigid," applied down the tower.** The Merkle dictionary: leaves =
the signed cells (the word); an internal node = a merge; FRI = the fold structure of §3; AIR = the
bracket constraints; the horizon = the all-leaves-occupied tree (closed, B185); interior mass = the
same tree with empty leaves — **every internal node is still a full merge of its two children**,
which is the precise sense in which "every level is a new horizon."

In the `{1, ζ}` basis over `ℤ[ζ_{n/2}]`, with `X_j = Σ_{b even} ζ'^{b/2} e_{j−b}(A)e_b(B)` and
`Y_j = Σ_{b odd} ζ'^{(b−1)/2} e_{j−b}(A)e_b(B)` (R581 §3, all `j`):

> ### `c_j = X_j + ζY_j`, so `c_j = 0` ⟺ `X_j = Y_j = 0` — the merge fails only if the **pair** vanishes jointly.

One-line closures inside the frame: `j = 1` (both components are `e_1`'s — descend), `j = 2`
(`Y_2 = e_1(A)e_1(B)`, a product of nonzeros in a domain), `j = m` (`c_m` is a monomial; one
component is an *empty sum* — the structural vanishings of §4). `j = 3` gives B172's pair.

## 2. THE DEPTH RECURSION — the valuation is a Merkle tree `[P; verified 355k + 20k, zero violations]`

> ### **Lemma (depth recursion).** For `x = x_0 + ζ_n x_1`, components in `ℤ[ζ_{n/2}]`, not both `0`: if `v'(x_0) ≠ v'(x_1)` then `v(x) = 2·min(v'(x_0), v'(x_1))`; if `v'(x_0) = v'(x_1)` (finite) then `v(x) = 2v'(x_0) + 1` — **exactly**.

**Proof.** `v = 2v'` on the subring (`1−ζ² = (1−ζ)(1+ζ)` and `v(1+ζ) = 1` by L1: `−ζ = ζ^{h+1}`,
`h+1` odd). Unequal case: ultrametric with distinct values. Equal case: `x = q'^v(u + ζw)` with
`u, w ≡ 1` units (residue field `𝔽₂`), and `u + ζw = (1+ζ) + (u−1) + ζ(w−1)` has depths
`1, ≥2, ≥2` — so exactly `1`. ∎

Iterated to the bottom (every step of the tower satisfies the same hypotheses, down to
`ℤ[i]/ℤ`), with `x = Σ_r δ_r ζ^r`:

> ### `v_𝔮(x)` = **TieMin-tree** over the integer coordinates: leaves `v₂(δ_r)`, pairing by successive index bits, hash `TieMin(a,b) = 2·min(a,b) + [a = b]`. **The valuation is computed by a Merkle tree; the hash is TieMin.**

Verified against R585 §2's mixed-radix formula on 20,000 random elements at five conductors, zero
mismatches — and the two are the same formula: reading the tree along its minimizing path gives
`v = 2^d·v₂(δ_leaf) + Σ_{i<d} 2^i t_i`, i.e. **the sub-`h` coordinate `s` of R585's
`min_s(h·v₂(b_s)+s)` is the binary tie word of the Merkle path.** Corollaries: `v` odd ⟺ tie at
the top split; one odd coordinate anywhere caps `v ≤ h−1`; and — the round's structural point —

> ### a **basis tie costs exactly one step, independent of the units, and cancellation can never cascade through the tree.** All depth is created **at the leaves**: in the 2-divisibility of the integer coordinates, i.e. in term cancellation inside counts. The tower's own contribution to the depth is exactly computable; the entire remaining opacity is the leaves.

The depth recursion was verified on the merge brackets (`v(c_j) = 2min(v'X_j, v'Y_j) + [tie]`)
across the full censuses at `n = 8, 16` and 319,790 sampled `(U, j)` pairs at `n = 32`: **zero
violations** (`r586_depth_recursion.py`).

## 3. The AIR pair is `F_A ×` the FRI fold of `F_B` `[P; verified 4,799 coefficients]`

Splitting `F_B(s) = A_B(s²) + s·B_B(s²)` (the FRI fold of the odd child's locator):

> ### `X(t) = F_A(t)·A_B(ζ't²)` and `Y(t) = t·F_A(t)·B_B(ζ't²)`.

So the merge couples the even child **as is** with the odd child **through its FRI fold**; and by
B175's pair divisor, `Res(A_B, B_B) = ±∏(z_i + z_k) ≠ 0` ⟺ `B` pair-free — **pair-freeness is
exactly the nondegeneracy (coprimality) of the AIR pair.** The merge lemma in this language: the
two products never have vanishing coefficients at the same index `j ∈ [1, m]`.

## 4. Census `[M; exhaustive n = 8, 16; 30k configs n = 32]`

- **Joint vanishing: never.** 216 + 34,992 + 319,790 `(U, j)` checks, zero events (this re-verifies
  known rigidity in merge coordinates; it is not new evidence beyond `n = 32`).
- **Genuine single-bracket vanishing is rare and patterned.** Excluding empty sums (at `j = m` one
  component is structurally an empty sum): `n = 16` full census has only `(m_A, m_B, j) =
  (2,2,2): 64`, `(2,4,3): 32`, `(4,2,3): 32`; at `n = 32`, 26 events in 320k, at
  `(2,4,3), (4,2,3), (2,6,4), (6,2,4), (4,4,2), (4,4,4), (4,4,6), (2,8,5), (4,6,5), (6,4,5),
  (6,6,6)` — **in every observed event both children have even mass.** (Measured pattern only;
  B153's mass sieve concerned the joint pair.)
- **Anatomy of a deep configuration** (`n = 32`, `m = 10`, `j = 5`, the deepest found): child depth
  vectors `A: (3,2,3,0)`, `B: (4,0,8,0,4,0)` — the depth-0 entries are exactly the Lucas-alive
  binomials; `X_5` has two terms **tied at depth 3 cancelling to 15**, `Y_5` two tied at 4
  cancelling to 16; top split `min(15,16)`, no tie: `v = 30`. The recursion is exact; the digging
  is entirely inside one coordinate block, by tied **terms**, not tied basis components.

## 5. The margins — "one halving suffices" should be presumed FALSE `[M]`

Maximal `v_𝔮(e_j)` over pair-free configurations (exhaustive at `n ≤ 16`, hill-climb above):

| `n` | max `v` found | at `(m, j)` | bound `2h` | ratio |
|---|---|---|---|---|
| 8 | 3 (exact) | (4,1) | 8 | 0.375 |
| 16 | 8 (exact) | (6,3) | 16 | 0.500 |
| 32 | **30** | **(10,5)** | 32 | **0.94** |
| 64 | 42 (search unconverged) | (28,13) | 64 | 0.66 |

The `n = 32` witness supersedes R585 §4's `26` and sits two steps under the bound; the exhaustive
ratios grow with the conductor. R585 §6 already flagged the conjecture's grade; the position now:

> ### **treat `v_𝔮(e_j) < 2h` as false until proved.** The route through the merge frame must not lean on any uniform depth bound of this shape — and by §2 it does not need to: it needs only `J_j = min(v'X_j, v'Y_j) < ∞`, which is the merge lemma itself, not a bound.

Note the deepest cells are the odd middles at residue masses (`(10,5)` has `m ≡ 2 (4)`) — the
campaign's hard cells, found again by an instrument that knows nothing about them.

## 6. The complex-base record — no positional digit system exists; the tree is what exists `[M]`

Run before this round (question: is the uniformiser `q = 1−ζ`, with `|N(q)| = 2` and digits
`{0,1}`, a canonical number system for `ℤ[ζ_{2^k}]`? — that would have made `e_j ≠ 0` a statement
about a digit string). Over all `2h` associates `±ζ^a(1−ζ)`: at `n = 4`, four associates are CNS
with 80/80 termination — exactly the classical Knuth/Penney twindragon bases of `ℤ[i]`; at
`n = 8` and `n = 16`, **0/80 for every associate**. Two digits cannot cover `h` expanding conjugate
directions; only degree 2 balances the budget. Read with §2:

> ### above `ℤ[i]` the tower's elements do not have digit **strings**; they have digit **trees**. The TieMin Merkle tree is the object that replaces the impossible positional system, and the two-scale mixed radix (`h·v₂ + s`) of B187 is forced, not a coordinate artifact.

## 7. Fences

§1–§3 are proved as stated (`[P]`), with the stated verifications confirmatory. §4–§5 are
measurements at `h ≤ 32` (exhaustive only at `h ≤ 8`); hill-climbing does not certify maxima. **The
merge lemma is not proved — it is the theorem**, restated as its own inductive step; B172's pair is
its `j = 3` instance, and nothing here closes it. The even-mass pattern of §4 is unproved. Nothing
here touches the per-prime side or the assembly. The complex-base result rules out the tested
bases only (greedy digits `{0,1}`, associates `±ζ^a(1−ζ)`); unit-group associates and non-greedy
digit sets were not tested.

**The prize is not proved.**

## 8. Next

**(a)** The tie-breaking content: at a **term** tie inside a bracket the next digit *is*
unit-dependent — compute it as an explicit function of the two children (this is where AIR "sets
the sign", and it is B160's κ-ladder in merge coordinates); **(b)** prove the even×even mass
pattern for single-bracket vanishing — it would confine where joint vanishing can even be
attempted; **(c)** expand the AIR pair one more level (grandchildren) and look for the
self-reducing shape; **(d)** the digest question, now precise: the minimal per-node invariant
`D(A), D(B) ⟹ D(U) +` rigid — candidate: depth vector + tie-word data.
