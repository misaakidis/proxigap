# THE PRIZE — ROUND 203 (analytic): **Theorem 203-A** (the merging constraint: fiber-mates force an odd-part vanishing at all node-squares), **Theorem 203-B — LOCAL RIGIDITY** (fiber-mates within distance 32 differ by pure antipodal exchanges: the downstairs twin of 169-A, unconditional), and the residue becomes a **distance-66 packing bound**

**2026-08-17.** Attacking the Möbius subset-product fiber bound (202-B) with its own structure.
Its local half is now a theorem.

## 1. Theorem 203-A (proved) — the merging constraint

Let `T, T′` be same-size subsets in one `Φ`-fiber (`g_T(ρ_j) = g_{T′}(ρ_j)` at all `s/2` node
pairs), with difference sets `S_A = T∖T′`, `S_B = T′∖T`, `|S_A| = |S_B| = δ`, and
`A = ∏_{S_A}(x−y)`, `B = ∏_{S_B}(x−y)`. The fiber condition at each node pair reads
`A(ρ_j)B(−ρ_j) = A(−ρ_j)B(ρ_j)`, i.e. with

`N(x) := A(x)B(−x) − A(−x)B(x)` — **odd**, so `N(x) = x·E(x²)`, `deg E ≤ δ−1` —

> ### `E(ρ_j²) = 0` at **all `s/2` node-squares.** ∎
> (Well-defined in the main stratum: nodes generic, off `±μ_n`, squares distinct.)

## 2. Theorem 203-B (proved) — local rigidity: the downstairs 169-A

> ### If `δ ≤ s/2` (at the prize: `δ ≤ 32`), then `deg E ≤ δ−1 < s/2` forces `E ≡ 0`, hence `A(x)B(−x) = A(−x)B(x)`; disjointness of the root sets then forces **`S_A` and `S_B` to be `±`-closed separately** — so
> ### **`T′` is obtained from `T` by pure antipodal pair exchanges.**

*Proof of the root-set step.* Multiset equality `S_A ∪ (−S_B) = (−S_A) ∪ S_B`; a root `y ∈ S_A`
lies in `(−S_A) ∪ S_B`, and `S_B` is excluded by disjointness, so `−y ∈ S_A`; symmetrically for
`S_B`. No fixed point (`0 ∉ μ_n`), so both are unions of antipodal pairs; the marked point can
never move (a singleton is not `±`-closed). ∎

**Consequences.**
- **Within move-radius 32, every fiber is contained in one antipodal-exchange orbit**, whose size
  is at most the crystal count. *The fiber bound holds unconditionally on short-move components.*
- This is the exact multiplicative twin of **Theorem 169-A** (additive: a collision forces
  `d ∈ 𝔭` with `μ(d) = ‖d‖₁/2`; the certificate then rigidifies small weights). Same proof
  pattern — collision ⟹ constrained difference ⟹ degree/parity rigidity — and it covers **half
  the range** (`δ ≤ 32` of `≤ 63`), against the additive side's `m ≤ 3` unconditional. The
  multiplicative chirality is *stiffer* than the additive one, exactly as the campaign's
  downstairs measurements always suggested.

## 3. The residue, transformed — a packing statement

A fiber exceeding the crystal must therefore contain at least two **clusters** (maximal
short-move components), pairwise separated by symmetric difference `≥ 66`, every connecting long
move carrying a nonzero `E` in the explicit vanishing space

`V = {E : deg E ≤ 62, E(ρ_j²) = 0 ∀j}` — **dimension ≤ 31**,

*and* realized by a **split pair** (`A, B` with distinct roots in `μ_n`). So the remaining
downstairs statement is:

> **The cluster-packing bound.** The number of pairwise-`66`-separated clusters in one fiber,
> each inter-cluster move realizing a split solution of `N = x·E(x²)`, `E ∈ V∖0`, is bounded so
> that the total stays `≤` crystal. Equivalently: a **distance-`66` code in the Johnson scheme
> whose "parity checks" are split solutions of a codimension-`32` algebraic system** has few
> words.

Three structural remarks, each proved or immediate: *(i)* the constraint `E(x²)` is a
**fold pullback** — the long-move equation descends the tower, so the packing statement recurses
with the squared nodes (the move space folds, as the configurations do); *(ii)* the crystal fiber
is a **single cluster** (its internal moves are exactly the pair exchanges), so the extremal has
packing number 1 — the conjectured answer is "one cluster, always"; *(iii)* the mean-one
obstruction does not apply: cluster-counting is a packing/dimension statement, not an
equidistribution.

## 4. Status after the round

```
UPSTAIRS:    nine proved links → Reg(ℚ(ζ_256)) ≥ 2^{230} (grade)          [one number]
DOWNSTAIRS:  172 → 192-A → 198 → 199 → 200 → 201 → 202 → 203-A/B (local
             rigidity PROVED) → [cluster packing: "one cluster, always"]
             → 183 → 174-A′                                               [one packing bound]
```

The downstairs open item has moved species again, each time smaller: classification (174-A′) →
excess-dimension (198-C) → per-pair extremization (199) → conserved dichotomy (200) → assembly
sum (201) → fiber bound (202) → **cluster packing with local rigidity proved beneath it** (203).
Each transformation was a proved theorem; what remains is the long-range half of a statement
whose short-range half is unconditional.

## Fences

203-A/B are complete proofs in the main stratum (generic distinct nodes off `±μ_n`; distinct
squares; equal-size fiber-mates — cardinality is fixed within a fiber by the setting). The
marked-point immobility is part of the proof. §3's `dim V ≤ 31` is the count
`(deg ≤ 62) − (32 conditions)` with genericity of the squares; the packing statement is **open**;
its recursion remark (i) is a structural observation, not yet an induction; the "one cluster,
always" is the conjecture, not a result. **No bound moved. The prize is not proved — upstairs one
number; downstairs one packing bound, now with its local half proved.**
