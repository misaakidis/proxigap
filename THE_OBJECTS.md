# THE_OBJECTS
### The cell, the fiber, and the crystal — the program's other three nouns, each pinned the way `THE_TORSION.md` pinned the first
**2026-08-19, round 343.** Companion to `THE_TORSION.md` (read it first: all three objects below
are made of torsion), `GEOMETRIC_PRIZE.md`, `GRAPH_PRIZE.md`. Synthesis only; every row cites its
round; no new claims. The four nouns form a square: **cells** are torsion cosets, the one cheap
**fiber** is the torsion-valued coordinate, the **crystal** is the 2-torsion symmetry — and the
open problem is whether that square is the whole picture.

---

## I. THE CELL

**Definition.** A node of the dyadic tree: a coset of `μ_{n/2^j}` inside `μ_{256}`, at depth
`j`. Depth 0 is the domain, leaves are points, and the level-`j` cells **partition** the domain
— a strong antichain (pairwise disjoint; no residual kissing) **[cited: R335-B]**. The tree is
the torsion filtration `μ_2 ⊂ μ_4 ⊂ \cdots ⊂ μ_{256}` read downward.

**The five views of one cell.**

| view | what a cell is there | round |
|---|---|---|
| regularity | a cell of the exact partition — one torsion orbit of cells, hence **zero error term** | GRAPH_PRIZE §2.2 |
| code | a miniature of the same code: the folded `RS[μ_{n_j}, k_j]`, rate `1/2` at every depth, MDS hereditary, unique decoding `n_j/4` — same *relative* radii, halved *absolute* bits | R336 §4, R335-F |
| arithmetic | a level-`h` relation lattice — **unconditionally clean below the root** (no ternary vector at any `h ≤ 64`, every admissible `p`) | R337-B |
| ultrametric | an equal-radius ball: disjoint or equal, never kissing | R335-B |
| Merkle | a commitment node; frontiers are antichains; and the collapse says **all glue is at the root** — `θ_{128} = 1 + ξ_{128}` | R337-C |

**The cell's free orbit** is its own Sperner middle layer plus its `1+|\text{cell}|` dihedral
creases; each descent **halves the exponent** (the availability law), so only depths 0 and 1
ever reach the allowance, and the binding object of the prize is the depth-1 cell's orbit at
`2^{124.15}` **[cited: GRAPH_PRIZE §3]**. Two cutoffs, not to be merged: a cell carries a
*global* unique-decoding sphere only to depth 2 (`|\text{cell}| ≥ 64`), and a horizon
interpolation support only to depth 1 (`≥ 128`) — which is why one free condition equals one
rung **[cited: R335 §5]**.

**What a cell is not.** A place where accidents live: the tower below the root is provably
honest, and the prime speaks only in the glue *between* the root's two children. A cell is the
part of the prize that is already understood.

## II. THE FIBER

**Definition.** The preimage of an **address**. A word at rung `a` writes the address
`(λ_1,\dots,λ_a)` in its own top window (one division by the vanishing polynomial makes this
literal); its agreement sets are exactly the fiber of the symmetric-function map
`S ↦ (e_1(S),\dots,e_a(S))` over that address **[cited: R334 §1]**. Generic size:
`\binom{n}{s}/p^a`.

**The four views of one fiber.**

| view | what the fiber is there | round |
|---|---|---|
| lattice | a **coset** of the relation lattice `𝔭` — Theorem A's linearization; "class" and "fiber" are the same word up and down | R111 |
| counting | a binomial, with exactly two discounts: parity's free zeros and the one torsion-valued coordinate (`e_{|T|} ∈ μ_n`, cost `n` not `p`) — 278-C says there are no others | R334 §2, 278-C |
| Elias | the population statistic: **the generic fiber dies at rung 1** (the Elias edge), and from there up only the torsion fiber is inhabited — R125's family, the sole survivor, `247` bits above the sub-unit mean | R341 |
| the seam | the overload question: a fiber holding more than its Pascal share *is* an address collision *is* `𝔭 \mid (\text{sparse integer})` — the divisibility event 281-C isolates | R334 §4 |

**The two conversions that guard it.** Fibers count **sets**; the challenges count codewords
(list) and challenge values (MCA). Sets ≠ codewords (the trap that cost round 322) and sets ≠
`γ`'s (one `γ` per set — R331-A1): the conversions are 288-B's layering and 331-A's lemmas, and
every honest use of a fiber passes through one of them. In the MCA frame a pencil sweeps a
*line* of addresses, one coordinate affine in `γ`; its bad challenges are the realized
addresses on that line **[cited: R334, R331]**.

**What a fiber is not.** A hash bucket. The address map is algebraic; its collisions are
divisibility, not chance — accidents are kissing numbers of a Euclidean packing, never
collisions of a random function **[cited: R335 §0]**.

## III. THE CRYSTAL

**Definition.** The antipodal family: at even agreement `s`, the `\binom{n/2}{s/2}` sets that
are unions of `s/2` antipodal pairs `\{x, -x\}` — the fiber whose odd address coordinates are
*structurally zero* (parity) — Sperner's **middle layer** of the Boolean lattice on the `128`
pairs. At the prize's scales: `\binom{128}{65} = 2^{124.149}`, one loop (`\sqrt{πn/4} = 2^{3.83}`)
below the allowance.

**Why "crystal", and why it is canonical.** 281-A classifies: for `n = 2^v`, the *only*
nonnegative vanishing sums of `n`-th roots of unity are the antipodally symmetric ones — the
crystal is not one structure among many, **it is the entire char-0 structure**, unconditionally
**[cited: R281]**. Its other names, all proved to coincide: the Bose condensate on one
mid-dimensional flat; the model set at the Plancherel fugacity `x = 1/2`; the pullback along
the degree-2 cover; the branch-divisor-degenerate configuration **[cited: GEOMETRIC_PRIZE
§§2, 16–17; INSIGHTS #8, #10]**. There are exactly `1+n` crystals — one per dihedral involution
(the fold and the `n` Joukowski maps), all the same size, all pure **[cited: R177-B, R280]**.

**The crystal at the two challenge points.**

| point | the crystal's showing | consequence |
|---|---|---|
| MCA at `126/256` | the **antipodal pencil**: parity kills the odd window for free, `γ` sweeps the even one; `≤ \binom{128}{65}` bad values — `1.85`–`3.85` bits under every admissible allowance | T4's extremal candidate; the knife edge lives here | 
| list at `126/256` | the crystal **word dies by parity at rung 2** (its two conditions collapse the construction into the code) | why T3's margin is wide (~66 bits), not knife-edge |
| upstairs | `𝔭` *is* the crystal of the `𝔮`-pairs: occupation `\binom{n/2}{s/2}` when clean, first shell one torsion orbit; a dirty prime = extra points | R336 §2, R287 |

**What the crystal is not.** Not unique (there are `1+n`); not the packing extremal
(Graham–Sloane's ghost family is `108.6` bits larger — the crystal is the largest *realizable*
family, and realizability is the entire content **[cited: R274 §15.3]**); and **not yet proved
maximal** — that assertion *is* T3/T4. The design placed `ε^*` exactly one Gaussian loop above
it, at the last `n` where that placement works: the prize is, in one sentence, the question of
whether the crystal is the end of the story.

---

## The square, closed

Cells are the torsion filtration; the cheap fiber is the torsion-valued coordinate; the crystal
is the 2-torsion symmetry; and the torsion is the one object under all three
(`THE_TORSION.md`). The proved half of the campaign says: *the cells are clean, the fibers are
priced, the crystal is classified.* The open half — T3, T4, and the seam — says: *and there is
nothing else.* The prize is the second sentence.

## Fences

Synthesis only: every claim cites the round where it is proved, measured, or classified, and
inherits that round's fences (281-A char-0 only; 337-B's height-2 residual stratum; the `1+n`
classification's purity notion per R176/R177; Graham–Sloane per R274's flagged citation). The
"five views" and "four views" tables assert coincidences established in the cited rounds, not
new equivalences. No computation was run.

**The prize is not proved.**
