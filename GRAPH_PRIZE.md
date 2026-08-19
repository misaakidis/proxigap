# GRAPH_PRIZE
### The prize as extremal combinatorics: the graphs, the four imports, the free orbit of every cell, and the exact edge of the graph-theoretic regime
**2026-08-19, round 333 (brainstorm).** Companion to `GEOMETRIC_PRIZE.md` (the geometric frame) and
`SHAPES_OF_THE_PRIZE.md`. Framing synthesis with the tree/crystal identification:
`notes/PRIZE_PROOF_ROUND336_20260819.md` (`𝔮` = tree, `𝔭` = crystal). Instruction: recast the prize in the language of the hypergraph
regularity method, extremal (hyper)graph theory and antichains; identify the free torsion orbit of
each cell of the descent; say what happens at rung 53 (Johnson); give the geometric framing.
Conventions as always: `𝒞 = RS[𝔽_p, μ_{256}, 128]`, rung `a = (n-δn)-k`, allowance `ε^*|𝔽| ≈ 2^{127}`.
Status tags: **[cited]** = proved/measured in the rounds referenced; **[fresh]** = this round's
reading, elementary but unaudited; **[dead]** = priced and closed by a cited round.

---

## 1. The three graphs the prize already is

**G1 — the conflict graph (lists as independent sets) [cited: R274 §15.2].** Vertices: the
`(k+a)`-subsets of the domain. Edges: pairs meeting in `≥ k` points (two codewords cannot share
`k` agreements — MDS). A rung-`a` list is an **independent set**; the packing number is the
independence number, and Hoffman's ratio bound, clique–coclique, and the shadow count coincide on
it to `0.02` bits. Everything below rung 53 lives here. **The configuration itself lives at the
horizon:** at rung 0 the graph is edgeless (MDS balls of unique-decoding radius are a strong
antichain — pairwise disjoint — and max = mean is an identity, R289). Higher rungs are that
packing after balls acquire overlaps; the graph is not a tree configuration.

**G2 — the arrangement (words as hyperplane selections) [fresh].** A codeword is a point of
`𝔽_p^{128}`; the condition `c(x) = w(x)` is an affine hyperplane `H_x`. A word is thus a choice of
**one hyperplane from each of `n` parallel classes** — the classes indexed by the arc points — and

> `|Λ(w, a)| = \#\{\text{points of } 𝔽_p^{128} \text{ of depth } ≥ k+a \text{ in the arrangement } \{H_x\}\}`:
> **the list is the deep locus of an arrangement in general position** (MDS = any `k` of the
> hyperplanes meet in one point). The prize asks for the extremal deep locus over the choice of
> representatives — a depth problem in incidence geometry, with the arc supplying the general
> position and the torsion supplying the only known way to align creases.

**G3 — the dependency hypergraph is complete and uniform [fresh].** The
`(n-k+1)`-uniform hypergraph of minimal linear dependencies among the syndrome columns has
**every** `(n-k+1)`-set as an edge, each carrying exactly one dependency (MDS again). So the
hypergraph carries no structure in its edge *set* at all: **all structure lives in the edge
*colors*** — the coefficient vectors `(e_l(T))_l ∈ 𝔽_p^{|T|}` — a complete hypergraph colored by
`≈ 2^{255}` colors on `256` vertices. This single observation forecasts the fate of every
uncolored method below.

---

## 2. The four imports, one verdict each

**2.1 Extremal graph theory (Turán, supersaturation, stability).** The forbidden configuration is
the heavy pair (agreement `≥ k` — a long secant of the arc). The Turán-type maximum is G1's
independence number — and the campaign's theorem is that this is the **wrong maximum**: the
packing relaxation genuinely contains `2^{235.6}` sets (Graham–Sloane floor), `108.6` bits above
the allowance **[cited: R274 §15.3]**. What survives import is not the bounds but the *paradigm*:

- **supersaturation** ↔ the cliff: one rung below the free structure the count collapses by
  `116.7` bits — a supersaturation cliff run in reverse **[cited: §15.4]**;
- **stability** (Erdős–Simonovits: near-extremal ⟹ near the extremal structure) ↔ exactly
  **S2 / Open 174-A′** ("pure and large ⟹ pullback") and 302-B's planes-in-the-zoo: the safety
  half *is* a stability theorem in the Johnson scheme with algebraic side conditions **[cited]**.

**2.2 The hypergraph regularity method.** Structure-versus-pseudorandomness with a partition into
quasirandom cells and a counting lemma. Verdict, in two halves. *(i)* As a technique it is
**[dead]** here twice over: its constants are tower-type and its regime is `n → ∞`, while the
prize is one fixed `n = 256` and a `2.85`-bit sharp constant. *(ii)* As an architecture it is
**already realized, exactly and with zero error term**, by the algebra:

> the regularity partition is the **dyadic coset tree** (cells = cosets of `μ_{n/2^j}`); the
> counting lemma is the **fold recursion, lossless by Maschke** [cited: R136/R139]; the structured
> side of the dichotomy is **torsion cosets** — Laurent's theorem is the arithmetic-regularity
> statement for this domain [cited: R145]; and the pseudorandom side is **cleanliness of the
> prime** — quantified by the theta/seam, `2^{-127}` heuristic mass [cited: R282/R288].
> **The partition is itself a single torsion orbit of cells, which is *why* it has no error term**
> [fresh]: equivariance is exactness. What regularity would call "the pseudorandomness parameter
> of one cell" is, for us, one arithmetic fact about one prime — the seam. The method's content at
> `n = 256` is already spent, exactly.

**2.3 Antichains (Sperner, LYM, shadows).** The known extremal *is* the canonical antichain: the
crystal is the **middle layer** of the Boolean lattice on the `128` antipodal pairs, and `ρ = 1/2`
is what centres it **[cited: §19–20]**. Three tighter matches:

- the campaign's Kraft inequality `Σ 2^{-H} ≤ 1` (155-A) **is** an LYM statement **[cited]**;
- the measured **delta-profile theorem** — extremal lists concentrate on a single
  exact-agreement layer (`{9 : 715}`, and the lift preserves delta-ness) — says the extremal
  lists *are antichains* in the agreement order **[cited: R139]**; the clean form of the per-rung
  288-B bookkeeping is a one-layer lemma;
- Kruskal–Katona would govern the shadows of the descent, but its extremal families (colex
  initial segments) are **not** ours (torsion middle layers): the mismatch between the
  set-theoretic and the torsion extremal is one more face of "the `~100` domain bits are
  algebraic" **[cited: R135/R144]**.

**2.4 Extremal combinatorics at large (containers).** The container heuristic — independent sets
cluster into few containers — has an exact avatar here: **the containers are the maximal torsion
cosets, finitely many, and the container theorem is Laurent** **[cited: R145]**. The
graph-theoretic container method would lose polylog-in-exponent factors, i.e. more than the
answer's entire margin: qualitative shape right, quantitative tool **[dead]**.

---

## 3. Q1 — the free torsion orbit of each cell of the descent

Descend the fold tower; the cell at depth `j` is a coset of `μ_{n/2^j}`, and the global torsion
permutes the `2^j` cells of a level transitively (one orbit of cells — §2.2). *Within* its cell,
the free structure is always the same object one scale down **[cited: THE_REDUCTION §2, R177,
R280; assembly fresh]**:

| depth `j` | cell = coset of | free orbit *of* the cell (creases) | free orbit *in* the cell (the crystal layer) | `\log_2` size | first-shell kissing orbit |
|---|---|---|---|---|---|
| 0 | `μ_{256}` | `1+256` dihedral involutions | middle antichain on `128` pairs | **251.66** (rung 2 object `C(256,129)`) / **124.15** (antipodal) | `2h = 256` |
| 1 | `μ_{128}` | `1+128` | middle antichain on `64` pairs | **124.15 → 60.62** | `128` |
| 2 | `μ_{64}` | `1+64` | on `32` pairs | **29.08** | `64` |
| 3 | `μ_{32}` | `1+32` | on `16` pairs | **13.48** | `32` |
| 4 | `μ_{16}` | `1+16` | on `8` pairs | **5.81** | `16` |
| 5 | `μ_8` | `1+8` | on `4` pairs | **2.00** | `8` |

> **The answer in one sentence:** the free torsion orbit of every cell is its own Sperner middle
> layer — an antichain of size `≈ 2^{|\text{cell}|/2}/\sqrt{π|\text{cell}|/8}` — together with its
> `1 + |\text{cell}|` dihedral creases; each descent step **halves the exponent** (the availability
> law), which is why only depths `0` and `1` can ever reach the allowance `2^{127}`, and why the
> binding object of the whole prize is the depth-`1` orbit at `2^{124.15}`, one loop short.
> The kissing column is the same orbit seen at the first shell of the cell's relation lattice
> [cited: §20 lattice row]: **torsion orbit = kissing configuration, at every level**.

## 4. Q2 — rung 53: the edge of the graph-theoretic regime

Johnson's radius `1-\sqrt{ρ}` is agreement `s = \sqrt{nk} = \sqrt{32768} = 181.02` — **the
geometric mean of `n` and `k`** — i.e. rung `a = 181 - 128 = 53`. Three descriptions of the same
edge, all classical, all equivalent here:

1. **moment**: the pair-collision (second-moment) quadratic in the list size has its zero exactly
   at `s^2 = nk`; below it, counting pairs bounds lists by `O(1)`; at it, the quadratic
   degenerates. R144-B adds: the *entire* collision-moment hierarchy, all orders `r`, is void
   above this edge, and `r = 2` was always its best case **[cited]**;
2. **spectral**: Hoffman's eigenvalue bound on G1's independence number loses its sign at the
   same threshold — the Johnson-scheme eigenvalue crossing;
3. **LP**: the Delsarte feasibility edge; its weighted completion loses `(4/3)^n` above it
   **[cited: R135]**.

What is *happening* there, in the campaign's coordinates:

- **rung 53 is the last rung where the list problem is a pure graph problem** — below it, set
  packing transfers to lists with no mention of the word; above it, every bound must consume the
  word (the `108.6`-bit realizability theorem), i.e. must read G3's *colors*. The community's
  entire proved region is `a ≥ 53`; the prize sits at `a = 2, 3` — fifty rungs into the colored
  regime **[cited: §15.1, LANDING Table 1]**;
- **[fresh] rung 53 is torsion-invisible.** The dyadic ladder's rungs sit at `a = d+1` for
  `d ∣ n`: `2, 3, 5, 9, 17, 33, 65`. Johnson (`53`) is *not on the ladder*: the free structures
  jump from rung 33 to rung 65 straight across the graph-theoretic frontier, and the frontier is
  the geometric mean — not a dyadic point. The spectral threshold and the torsion ladder are
  **incommensurable**: neither sees the other's landmark. That is the cleanest one-line statement
  of why graph methods and the adversary's algebra never meet: their critical sets are disjoint;
- geometrically, rung 53 is the lower edge of the **packing-to-covering critical window**
  `(Johnson, capacity)`, fifty `1/n`-spaced levels wide, with the prize at the top edge
  **[cited: §15.4]**.

## 5. Q3 — the geometric framing, as one dictionary

| graph-theoretic object | campaign avatar | geometric frame |
|---|---|---|
| regularity cell | dyadic coset of `μ_{n/2^j}` | node of the 2-adic tree; the tower of double covers |
| regularity partition | the subgroup flag | **one torsion orbit of cells** — hence exact (Maschke) |
| quasirandomness of a cell | cleanliness of `𝔭` at that level | theta of the relation lattice; Hecke equidistribution |
| structured part of the dichotomy | the `1+n` crystals / torsion cosets | branch divisors of degree-2 covers (R280); Laurent's cosets |
| container | maximal torsion coset | the zoo's strata; finitely many, algebraically described |
| forbidden configuration (Turán) | heavy pair, agreement `≥ k` | long secant of the rational normal curve |
| independent set in G1 | the list | ball packing in the Johnson scheme; overlap-free secant families |
| antichain / Sperner layer | the crystal; delta-profile lists | horizontal slice of the dyadic tree; level set of the radial coordinate |
| **strong** antichain (pairwise disjoint) | horizon packing at rung 0; the dyadic cells at each level | ultrametric equal-radius balls: disjoint or equal, residual kissing zero (R335) |
| LYM | Kraft 155-A | entropy/one-bit-per-pair budget |
| shadow (Kruskal–Katona) | per-rung 288-B conversion; memory recursion | projection one level down the tower |
| stability theorem | S2 / 174-A′ / planes-in-the-zoo | rigidity of torsion cosets (effective Manin–Mumford) |
| edge coloring of G3 | the symmetric-function values `e_l(T)` | Schur values on arc subsets — where the char-`p` accidents live (R136) |

## 6. What the toolbox can still contribute — three candidate levers, honestly priced

1. **Torsion-equivariant compression [fresh, speculative].** Shifting/compression arguments prove
   Sperner-type extremality by pushing any family toward the extremal one. A compression that
   respects the dihedral action and provably does not decrease list-relevance, with the antipodal
   family as its unique fixed point, would be a combinatorial proof-pattern for Lemma D / Lemma M
   — the S2 error terms that LP numerics cannot see. **Trap already on record**: compressions
   preserve *set* counts; the sets-vs-codewords conversion (322-C) must ride along or the argument
   proves the wrong maximum.
2. **The one-layer (antichain) lemma [fresh, modest].** The measured delta-profile phenomenon
   stated and proved as a lemma — "an extremal list is exact-agreement-homogeneous" — would make
   288-B's layering canonical at every rung, and it is the kind of statement exchange/compression
   proves. Low risk, low glory, genuinely useful for T3/T5's bookkeeping.
3. **Pencil containers for T4 [fresh, speculative].** T4's object — the rank-exactly-1 witness
   sets of a pencil, base deleted — is an independent-set-like family in G1 with one extra linear
   condition per member. A container-shaped classification ("every large witness family lives in
   one of the listed torsion containers") is exactly what the retracted parity-stratum attempt was
   groping for; the container *language* may organize it even though the container *method*'s
   constants cannot certify it.

Priced dead, for the record, with their causes: unweighted LP/SDP and all collision moments above
Johnson (R135, R144-B); the packing relaxation (`108.6` bits, R274); regularity and containers as
quantitative tools (tower/polylog constants versus a `2.85`-bit target); any uncolored method
whatsoever (G3 is complete and uniform — §1).

## 7. Status

```
frame       lists = independent sets (G1); words = hyperplane selections, lists = deep loci (G2);
            dependency hypergraph complete+uniform => all structure is in the colors (G3)
regularity  partition = dyadic cosets (one torsion orbit of cells, exact); structured = torsion
            cosets (Laurent); pseudorandom = cleanliness; method spent exactly, constants dead
Q1          free orbit of every cell = its own Sperner middle layer + 1+|cell| creases; exponent
            halves per descent; binding orbit = depth 1 at 2^{124.15}; = kissing orbit per level
Q2          rung 53 = geometric mean s = sqrt(nk) = 181.02; moment/spectral/LP edges coincide;
            last pure-graph rung; TORSION-INVISIBLE (ladder jumps 33 -> 65 across it)
Q3          dictionary table (Section 5)
levers      equivariant compression (D/M); one-layer lemma (288-B); pencil containers (T4) --
            all pattern-imports, none certificate-grade
```

## Fences

This is a brainstorm round: §1's G2/G3 readings, §2.2's "partition = one orbit of cells", §3's
assembled table, §4's torsion-invisibility of rung 53, and all of §6 are **[fresh]** — elementary
to check but checked by no one; everything tagged [cited] carries its round number and was proved
or measured there. The ladder sizes in §3 are THE_REDUCTION §2's numbers; `\sqrt{32768} = 181.019`
is hand arithmetic; "rungs at `a = d+1`" uses the ladder's own parametrization. No computation was
run. None of §6's levers has been attempted; the compression trap (sets ≠ codewords) is real and
has already cost the campaign one round (322). Nothing here touches the seam: every lever above is
char-0/combinatorial and therefore, by the prime-sensitivity argument (R142's measurement), cannot
by itself decide the given-field statement.

**The prize is not proved.** But the graph frame now has its own map: three graphs, four imports
with verdicts, the free orbit of every cell named at every depth, and the Johnson rung revealed as
the exact — and torsion-invisible — edge where extremal combinatorics hands the problem to
arithmetic.
