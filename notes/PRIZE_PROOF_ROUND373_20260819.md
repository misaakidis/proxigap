# THE PRIZE — ROUND 373 (analytic; the packing direction, restated exactly): **"ball packing over cells has enough room" is the right safety program — its ultrametric half is proved with room to spare, the overlap risk lives entirely off-tree, the peeling recursion is the packing inequality itself, and the missing piece is one hyperplane-section lemma one level down (= 287-B's cross term in the other language)** — **(373-A, proved room)** in the tree metric the packing is perfect at every radius: cells are disjoint or nested (ultrametric; zero kissing), unique decoding over disjoint cells never collides (335-F), and the **cell-closed stratum of every challenge family is exactly enumerated** (the ladder): at the prize its mass sits **26.6 bits under the allowance** on the MCA side (`2^{100.44}` vs `2^{127}`) and `2.85` bits under on the list side (`2^{124.15}`) — on the tree, there is enough room and nothing overlaps, and this is *proved*; **(373-B)** the caveat that makes the prize hard: at `δ^* = 126/256` we are past Johnson, so **Hamming balls do overlap** — the no-overlap geometry is the *ultrametric* one, and the entire risk is the mass that escapes the tree: the sporadic (non-cell-closed) sets, the "defects"; **(373-C, the packing inequality)** the peeling identity is the exact bookkeeping of escape — `T = F ⊔ \text{pairs}` splits every configuration into a **tree move** (the pairs, which descend one level) and an **off-tree displacement** (the core `F`), and the family count obeys the exact recursion `\;\mathrm{Count}_n(\text{condition}) = \sum_{F}\ \mathrm{Count}_{n/2}(\text{condition modified by }F)\;` — so "enough room so they don't overlap" becomes one quantitative statement: **the sum over the ternary cube of cores of the level-below counts stays within the margin over the crystal**; **(373-D)** per core the modified condition is a *nonzero linear form in the `e`-vector of the level-below set*, so the packing route closes T4 **iff** one proves the **hyperplane-section lemma**: over ternary-generic fields, every such section of the level-`n/2` configuration space has count `≤ C·\binom{n/4}{\cdot}` — S2's max-fibre object (R361-D), the campaign's named wall (INSIGHT 14); **(373-E)** the same statement in the lattice language **is** open 287-B: the fold recurrence `R_h = R_{h/2}^2 + \mathrm{Cross}_h` has its cross term = relations of the parent invisible to the children = exactly the `|F| ≥ 2` strata of the peeling — **the two open items the ledger lists (T4-b and 287-B) are one lemma in two languages**; **(373-F)** why this survives INSIGHT 3's death sentence on packing: the pure combinatorial relaxation is `108` bits over the allowance and can never close, but the tree route is not that relaxation — the recursion *carries the word down with it* (the core modifies the condition), so it prices realizable configurations only

**2026-08-19.** Analytic; no computation run. Answers the user's course question: the packing
direction is the safety program, here is its exact status and its one missing lemma. Parents:
R335-F/G, R336, R366, R369, R361-D, INSIGHTS 3/14/15/16, the paper §§10–16.

---

## 1. 373-A — what "enough room, no overlap" already *is*, provably

Three packing statements are theorems:

| statement | status | room at the prize |
|---|---|---|
| tree balls (cells) are pairwise disjoint or nested — kissing `0` at every level | proved (ultrametric) | — |
| unique decoding over disjoint cells never collides (`2t ≤ d-1` per cell) | proved (335-F; MDS) | — |
| the cell-closed stratum of each challenge family is **exactly** the ladder | proved (paper §14) | MCA rung 2: `2^{100.44}` vs `2^{127}` — **26.6 bits**; list: `2^{124.15}` vs `2^{127}` — **2.85 bits** |

So the direction's first half is done: over the tree, the packing has room and does not overlap.
The prize's universal half is *not* this statement — it is the statement that **nothing else**
outweighs that room.

## 2. 373-B — the geometric caveat

`126/256` is past the Johnson radius (`≈ 75/256`): in the Hamming metric, balls of the answer
radius overlap enormously, and no Euclidean-style packing argument can say otherwise (this is
INSIGHT 3's `108`-bit verdict on the combinatorial relaxation). The geometry in which
"don't overlap" is true is the **ultrametric** one; the program is therefore: *prove that the
mass which escapes the ultrametric structure — the sporadic sets, `𝔭`'s defects in R336's
language — fits inside the margins of 373-A's table.*

## 3. 373-C — the packing inequality, exactly

The peeling identity (`e_j(T) = \sum_i (-1)^i e_i(X)\,e_{j-2i}(F)`, paper §15) is the exact
ledger of escape: the antipodal pairs of `T` are a **descent one level down the tree**
(`X ⊂ μ_{n/2}`), and the pair-free core `F` is the **off-tree displacement**. Summing over cores:

> `\;\mathrm{Count}_n(j) \;=\; \sum_{F\ \text{pair-free}} \#\Bigl\{X ⊂ μ_{n/2} :\ \textstyle\sum_i (-1)^i e_{j-2i}(F)\, e_i(X) = 0\Bigr\}\;` — **exact, proved.**

The `F = ∅` term is the tree stratum (the crystal; for odd `j`, all of it). "Enough room so they
don't overlap" is then precisely:

> ### **(the packing inequality, open)** `\;\sum_{F ≠ \text{small}} \mathrm{Count}_{n/2}(\text{condition}_F)\ \le\ (2^{2.2\text{–}2.85} - 1)\cdot \text{crystal}_n\;` — after the `γ`-image quantization (orbit size, fibre degeneracy) is credited on the left.

Measured at `n ≤ 32`: the left side exceeds naive expectations (family excess `1.7`–`9×`) and the
image collapse absorbs it (max over lines stays within `[-0.5, +0.6]` bits of the crystal at six
orders) — *measured, not proved*, which is the whole point of naming the inequality.

## 4. 373-D — the missing lemma, named and minimal

For a fixed core `F`, the inner condition is the **nonzero linear form**
`\sum_i (-1)^i e_{j-2i}(F)\, e_i(X)` on the `e`-vector of `X` (nonzero: its `i = \lfloor j/2\rfloor`
coefficient is `e_{j - 2\lfloor j/2\rfloor}(F) ∈ \{1, e_1(F)\}`, and `e_1(F) ≠ 0` for pair-free
`F` over ternary-generic fields). So the packing route closes T4 **iff**:

> ### **Hyperplane-section lemma (open).** Over a ternary-generic pair, for every nonzero linear form `L` on `(e_0, …, e_r)`: `\;\#\{X ⊂ μ_M : |X| = r,\ L(e(X)) = 0\}\ \le\ C_0 \cdot \max_j \#\{e_j = 0\}\;` with `C_0` absolute — i.e. **no hyperplane section of the configuration space beats the coordinate sections by more than a constant.**

This is S2's maximum-fibre object and R361-D's Wronskian reduction — the campaign's wall
(INSIGHT 14: every conservation law ends in "at most so many", never "which one"). The
self-similarity is the leverage the direction still holds: the lemma is *the same statement at
every level*, so it needs to be proved once, at any level, with enough room to telescope
(availability halves the exponent per fold — R336 §4 — so the telescope must start within the
first two levels).

## 5. 373-E — one lemma, two languages

R335-G's fold recurrence `R_h = R_{h/2}^2 + \mathrm{Cross}_h` decomposes the level-`h` relation
mass into the square of the children (the tree part) and a **cross term**: relations of the
parent invisible to both children. Under the peeling dictionary these are exactly the strata
with `|F| ≥ 2` — configurations whose vanishing is not inherited from the level below. So:

> ### open **287-B** (`Ξ_{128}(1/2) ≤ 0.910`, the theta/lattice form of the cross term) and open **T4-b** (the sporadic count, the combinatorial form) are **the same missing lemma**, written in the `𝔭`-language and the `𝔮`-language respectively.

The ledger has been carrying one debt under two names. *(Fence: the identification is exact at
the level of which configurations are counted; the two bounds weight them differently — theta
weights by Gaussian mass, the census by cardinality — so closing either form suffices for its
own half, and neither trivially implies the other.)*

## 6. 373-F — why this is not the dead packing route

INSIGHT 3 priced the pure relaxation — "count sets, forget the word" — at `2^{235.6}` against
`2^{127}`: dead forever. The tree route is not that relaxation: in the recursion the word
travels down with the configuration (the core modifies the condition), so every level prices
only *realizable* mass. That is exactly the feature the S2 program was built around, and it is
why the direction remains the campaign's best-justified path to the universal half — with its
entire difficulty now concentrated in one lemma.

## 7. Status

```
373-A  PROVED: ultrametric packing perfect (kissing 0); UD over cells collides never;
       cell-closed strata exactly enumerated with 26.6 / 2.85 bits of room at the prize.
373-B  the no-overlap geometry is ultrametric; past Johnson the Hamming balls overlap and
       must; the program = bound the escaped (off-tree) mass.
373-C  the peeling recursion IS the packing inequality; F = 0 term = the crystal; the open
       quantitative statement written down explicitly.
373-D  minimal missing lemma: hyperplane sections of the e-image beat coordinate sections
       by at most a constant (ternary-generic, per level; self-similar, needs one level).
373-E  T4-b == 287-B: one lemma, two languages (census vs theta weighting; fence noted).
373-F  not INSIGHT 3's dead route: the recursion carries the word (realizability priced).
OPEN   the hyperplane-section lemma; then T4 by the ladder + quantization bookkeeping,
       T3 by its fibre form, T5 by the m-column form; plus the named prime (K5) and the
       kernel certificate.
```

## Fences

373-A's table cites proved statements of the corpus and the paper. 373-C's inequality is
*stated*, not proved, and the "quantization credit" on its left side is the measured
`D`/orbit-size bookkeeping — turning it into a theorem is part of the lemma. 373-D's form of
the lemma (constant `C_0`, coordinate sections as the yardstick) is one clean sufficient shape;
weaker per-level forms with room to telescope would also close. 373-E's identification is
structural (same configurations, different weights); no claim that either known bound implies
the other. Nothing here advances T3/T4/T5 — this round *locates* them in the packing program,
per the user's framing, and confirms that framing as the standing safety-side direction.

**The prize is not proved.** The packing direction is the right one, half of it is a theorem
with room to spare, and the whole of its remaining difficulty is one self-similar lemma: no
hyperplane section beats the coordinate sections by more than a constant.
