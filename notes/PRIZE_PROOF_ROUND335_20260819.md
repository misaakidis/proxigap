# THE PRIZE — ROUND 335 (analytic): the seam attacked in the address-collision framing — **one unconditional theorem, one rigorous ledger entry, one proved vacuity, one priced dichotomy**: (335-C) **the rank-`≥2` address lattices contain no nonzero ternary vector at all** — a ternary collision can serve at most one *address* of the given prime, by the norm window pointed inward (`w^{64} ≤ 128^{64} = 2^{448} < 2^{508} ≤ p^2`), so **every accident channel above rank 1 is unconditionally empty and the seam is irreducibly a rank-1 object**; (335-A, assembled) the **first term of 287-B is rigorous**: `N_{16} ≤ 512` (R114-A's torsion-orbit collapse) gives `N_{16}2^{-16} ≤ 2^{-7} = 0.0078125`, `117×` below the `0.918` demand, so the certificate shell cannot threaten the gate even at its kissing maximum; (335-B) **the ultrametric tree is a strong antichain, and a strong antichain has no residual kissing**: equal-radius dyadic balls are pairwise disjoint (Wikipedia: *strong downwards antichain* = no two share a lower bound = pairwise disjoint, when ordered by inclusion), which is a perfect packing, not a hash; **accidents are kissing numbers of the Euclidean embedding of `𝔭`**, and the tree cannot donate any; (335-D) **the priced dichotomy**: after C/B/A the seam is exactly the rank-1 even-weight ternary content of `𝔮𝔭` at the named prime — emptiness at `w ≥ 18` closes 287-B with `0.910` of the budget unused, or the mass at `w = 64` remains the open bound — **no third arm, no higher-rank hiding place**

> **CORRECTED IN ROUND 337 (2026-08-19).** 335-C's *theorem* stands; its application "every
> accident channel above rank 1 is empty" is valid only across **odd (Galois) address rows**.
> The rung-2 address pairs an odd row with the even row `p_2`, which is a **tree** (fold-level)
> condition, not a norm-`p^2` ideal of the top ring. See R337 §0 (C1), §1–§3: the even-row
> channel is closed instead by the tower-cleanliness theorem 337-B, up to a named height-2
> exceptional stratum.

**2026-08-19.** Analytic; no computation run. Instruction: continue the address-collision framing
of the seam (R334's open cell). Accidents are always kissing numbers / sphere packing, never hash
collisions; the graph configuration lives at the horizon (rung 0); the tree in the ultrametric
space is a [strong antichain](https://en.wikipedia.org/wiki/Strong_antichain). Tags: **[cited]**
with round numbers; **[fresh]** = this round's inward reading of 288-A and the packing-exclusion,
elementary but unaudited as a *named* theorem.

Parent frames: `GRAPH_PRIZE.md` (the three graphs; regularity cells = the dyadic tree;
quasirandomness of a cell = cleanliness), `notes/PRIZE_PROOF_ROUND334_20260819.md` (address =
window coefficients; the seam = fiber overload at the named prime), R289–R291 (horizon program).
Framing synthesis: `notes/PRIZE_PROOF_ROUND336_20260819.md` (`𝔮` = tree, `𝔭` = crystal).

---

## 0. Three packings, one of which can kiss

R334: a word at rung `a` *writes an address* `(λ_1,…,λ_a)` as the window coefficients of
`ŵ mod V_S`; the agreement sets are the fiber of the elementary-symmetric (equivalently,
Newton) map over that address. Generic fiber `C(n,s)/p^a`; the two structural discounts
(parity zeros; torsion, `e_{|T|} ∈ μ_n`) are the only cheap coordinates (278-C). The seam
is whether the named prime *overloads* some fiber beyond those discounts — two distinct
supports `T ≠ T'` with the same address in `𝔽_p`, not in characteristic 0 (281-C).

That overload is an extra *contact*. Accidents are kissing numbers and sphere packing,
always. There are three packings in play, and they are not the same geometry.

**(i) Horizon, rung 0 — where the graph lives [cited: R289–R291].** Unique decoding:
agreement `≥ k`, MDS balls of radius `(d−1)/2` have disjoint interiors. (H1) is the
identity `N_{≤ n−k}(s) = C(n, n−k)` for every syndrome — max = mean, the word invisible.
G1 at `a = 0` has vertices the `k`-subsets and an edge when two meet in `≥ k` points, i.e.
never, for distinct vertices: **the conflict graph is edgeless**. The configuration is a
perfect packing of the Johnson scheme at the unique-decoding radius, equivalently a
**strong antichain of decoding supports** in the Boolean lattice of nonempty sets
(pairwise disjoint when they are the interiors of distinct MDS balls). Extremal graph
theory of G1 — independence number, Hoffman, clique–coclique — is a statement *about this
packing*, asked one or two rungs up, where balls begin to overlap and the graph acquires
edges. The graph does not live in the tree; it lives on the horizon and is transferred
off it (R289: descent = finite differences, the rung is the order of contact).

**(ii) Ultrametric tree — a nested family of strong antichains.** The nonempty dyadic balls
(cosets of `μ_{n/2^j}`) ordered by inclusion form a poset. At each level the `2^j` cells
**partition** `μ_n`: they are pairwise disjoint, hence a
[strong downwards antichain](https://en.wikipedia.org/wiki/Strong_antichain)
(no two share a lower bound; when the order is inclusion and `∅` is absent, that is
exactly a pairwise-disjoint family). The tree is the nested sequence of these strong antichains, each ball splitting into two children
that remain disjoint. In an ultrametric, two balls of equal radius are
either disjoint or equal: if they meet, the ultrametric inequality forces identity. There
is no Euclidean kissing of equal-radius balls. The packing at each level is perfect, and
the residual kissing number of the level is **zero**. Consecutive Vandermonde minors have
2-power norm (136-B) and the fold is Maschke-invertible, so the disjointness survives
every admissible `p`: the strong antichain does not start overlapping after reduction.

**(iii) Euclidean embedding of `𝔭` — the only packing that kisses [cited: R114, R287].**
The coefficient lattice sits in `ℝ^{128}`. Its first shell has kissing number `≤ 512`
(114-A: two `μ_{256}`-orbits), and that number *cancels* against the coordinate cross of
`ℤ^h` (`N_1(\tilde𝔭) = N_1(ℤ^h) = 2h`, R287). What remains of 287-B is the sequence of
*deeper* kissing numbers — the theta coefficients `M_m` — of ternary vectors in `𝔮𝔭`.
A char-`p` accident is an extra lattice point in the cube, an extra contact in this
packing, not a second preimage of a tree node and not an extra edge of G1 at the horizon.

> ### **335-B (the proved vacuity).** The ultrametric packing is a strong antichain, hence has no residual kissing to donate to 287-B. Accidents are kissing numbers of `ι(𝔭) ⊂ ℝ^{128}`. The graph configuration is the horizon packing (rung 0), transferred off the horizon by contact order; it is not a tree configuration. [cited: Wikipedia strong antichain; 136-B, Maschke, R289 (H1), R287 first-shell cancellation; assembly as a named vacuity **fresh**]

GRAPH_PRIZE's regularity method is spent exactly because the cells *are* this strong
antichain (one torsion orbit of a partition, error term zero). Exactness is the vacuity
of ultrametric kissing, not cleanliness. Cleanliness is whether the Euclidean packing of
`𝔭` has ternary contacts past the cancelled first shell.

---

## 1. Theorem 335-C: the seam is rank 1

288-A pointed the norm window *outward*: a ternary `ε` satisfies `|N(D_ε)| ≤ w^{64} ≤ 128^{64} = 2^{448}`,
so it is a relation for at most one admissible prime, and to the first power (`2^{508} ≤ p·p'`).
The same inequality, pointed *inward* at the named prime, is a statement about *ideals*:

> **Theorem 335-C.** Let `𝔞 ⊂ ℤ[ζ_{256}]` be a nonzero ideal of norm `N(𝔞) ≥ p^2`, with `p`
> admissible (`p ≡ 1 (mod 256)`, `p ∈ [2^{254}, 2^{256})`). Then `𝔞` contains no nonzero
> element of the form `D_ε = ∑_{i<128} ε_i ζ^i` with `ε ∈ \{0,±1\}^{128}`.
>
> *Proof.* 288-A's Parseval + AM–GM bound: if `ε ≠ 0` then `D_ε ≠ 0` (degree `< 128 = deg Φ_{256}`,
> `Φ_{256}` irreducible) and `|N(D_ε)| ≤ w(ε)^{64} ≤ 128^{64} = 2^{448}`. If `D_ε ∈ 𝔞` then
> `N(𝔞) ∣ N(D_ε)`, so `|N(D_ε)| ≥ N(𝔞) ≥ p^2 ≥ 2^{508} > 2^{448}`. ∎

**Address lattices.** Linearizing the address map by Newton–Girard, `r` independent power-sum
conditions at the named prime cut out (the coefficient embedding of) an ideal of norm `p^r`:
`D_δ(α) = D_δ(α^{k_2}) = ⋯ = 0` is membership in a product of `r` residue-degree-1 primes
above `p`, or an `r`-fold vanishing at one of them. Call that the **rank-`r` address lattice**.
Then 335-C says:

> ### every rank-`≥ 2` address lattice is ternary-empty. A ternary collision can serve at most one address of the given prime. Every accident channel above rank 1 is unconditionally empty; the seam is irreducibly a rank-1 object.

Two readings of "two conditions," both covered:

| rank-2 lattice | ideal | why `N ≥ p^2` |
|---|---|---|
| two distinct split primes `𝔭, 𝔭'` | `𝔭𝔭'` | `N = p^2` |
| order-2 vanishing at one prime | `𝔭^2` | `N = p^2` |
| 288-A's "first power only," restated | same | the outward and inward windows are the same arithmetic |

The cheap coordinate of 278-C (`e_{|T|} ∈ μ_n`, one-shot) is rank 1 and *structural* — a
torsion value, not a `p`-divisibility. 335-C does not touch it. What it forbids is a
*second* accident on top of a first: a conspiracy among two address coordinates witnessed
by one ternary vector. GRAPH_PRIZE's G3 is a complete hypergraph whose structure lives in
the colors; 335-C says a ternary coloring defect cannot occupy two colors at once.

**Fence, stated here rather than later.** The theorem is about *linearized* (power-sum /
ideal) conditions. Elementary `e_2` is quadratic in the indicator; a collision of `e_2`
that is not Newton-equivalent to a power-sum collision is not a lattice-membership
statement, and is not claimed. At rung 1 the address is a single coordinate and the
distinction is idle; at rung `≥ 2` the Newton dictionary is the one Theorem A already
uses. Higher-degree Schur accidents, if any, are a different object and would still have
to reduce to a cyclotomic integer divisible by `p`, hence to the same window.

---

## 2. 335-A: the first term of 287-B is a ledger entry

Open 287-B, even half (303-A): `∑_{ε ∈ 𝔮𝔭 ∖ 0,\; tern} 2^{-w(ε)} ≤ 0.918`.
Write `N_w := \#\{ε ∈ 𝔮𝔭 : ε \text{ ternary},\ w(ε) = w\}` and expand the sum as
`∑_{w\ \mathrm{even},\ w≥16} N_w 2^{-w}`.

At the certificate shell `w = 16`, Theorem 114-A gives `\#\{r ∈ 𝔭 : \|r\|^2 = 16\} ≤ 512`
for `log_2 p ≥ 254.55` (two ideals of residual norm `≤ 2`, each contributing one
`μ_{256}`-orbit; Amoroso–Dvornicich kills residual units). Ternary vectors of weight 16
are a subset, so `N_{16} ≤ 512`. Therefore

```
N_{16} · 2^{-16}  ≤  512 · 2^{-16}  =  2^9 · 2^{-16}  =  2^{-7}  =  0.0078125.
```

The demand is `0.918`. The ratio is `0.918 / 2^{-7} = 117.504`: **the first term is `117×`
below the budget**, at the *kissing maximum*, not at a heuristic. If the named prime has
no weight-16 vector at all (AM–GM floor `w ≥ p^{1/64} = 15.83`; 317-B's certificate; the
typical `λ_1^2 ≈ 126`), the term is `0` and the ledger is strictly smaller.

> ### **335-A.** The `w = 16` term of 287-B is `≤ 2^{-7}`. It cannot close the gate by itself and it cannot threaten the gate by itself. The certificate shell is a solved line of the ledger. [cited: 114-A, 287-B, 303-A; the multiplication is **fresh** only as an assembly]

304-A is the companion at the same weight: `|N(D_ε)| ≤ 16^{64} = 2^{256} ≤ 4p`, so a
weight-16 relation generates `𝔭` up to `𝔮^{≤2}`. Together: the first shell, when present,
is a torsion orbit of a generator of `𝔭`, contributes `≤ 2^{-7}` to the mass, and does
not move the answer (304-A's `≈ 1143` orbits needed). 335-A is the mass-form of that
sentence.

The remaining demand is `0.918 − 2^{-7} = 0.9101875`, to be paid by even weights
`w ≥ 18`. The theta mass sits at `w = 64` (R326); every floor `W ≤ 32` buys `0.00` bits
of that remaining demand (R329). 335-A does not change R329's budget table. It changes
the *status* of the first row: that row is no longer a heuristic `C(128,16)2^{16}/p`, it
is a theorem `≤ 2^{-7}`.

---

## 3. 335-D: the priced dichotomy

After 335-B (ultrametric kissing zero), 335-C (rank `≥ 2` empty), 335-A (first Euclidean
shell priced), the sum 287-B is a sum over **rank-1**, **even-weight**, **ternary** vectors
in `𝔮𝔭` at the *named* prime, of weight `≥ 18` — the deeper kissing numbers of one
Euclidean packing. There are two ways for that sum to land under `0.910`, and they are
the two routes R329 already named — now with the higher-rank and ultrametric arms cut off.

```
arm                 statement at the named prime              heuristic margin     instruments
---------------------------------------------------------------------------------------------
emptiness (R2)      N_w = 0 for all even w ≥ 18               53 bits to a full     everything
                    (no ternary in q*p at all, or only         empty sum; 335-A     built since
                    the priced w=16 orbit)                     already covers 16    R288, aimed
                                                                                     here
mass (R1)           N_64 · 2^{-64} plus the nearby             127 bits (mean        none
                    even terms  ≤ 0.910                        2^{-127})
```

> ### **335-D.** There is no third arm. A rank-2 conspiracy, residual ultrametric kissing, a mixed tree-plus-lattice accident, a two-color defect of G3 — all empty or vacuous. The given-field gate is the rank-1 even-weight ternary kissing of `𝔮𝔭`, and it is either empty (287-B holds, first term at most `2^{-7}`, gate closes with `0.94` bits as in 288-A1) or it has mass at `w ≈ 64` (the open bound, R326-E: a packing-density bound on one shell). The campaign's entire post-288 machinery is a partial walk down the emptiness arm; the mass arm has not been walked. **[fresh as a dichotomy; the two arms are R329's, the exclusion of a third is 335-C+B]**

Price, honestly: emptiness is the *stronger* demand with *74 fewer* bits of room (R329).
335-C does not walk it. What 335-C buys is negative: it forbids using rank `≥ 2` as an
excuse that the mass is "hidden in a higher lattice" whose theta the campaign has no
bound for. There is no such lattice with a ternary vector in it.

---

## 4. What this does to the graphs, and to T3/T4

**G1 (conflict graph).** Lives at the horizon: at rung 0 it is edgeless (perfect packing,
strong antichain of MDS balls). Independence number, Hoffman, clique–coclique are
statements about that packing after it acquires overlaps, and they are torsion-invisible
past rung 53 (GRAPH_PRIZE §4). 335 does not return them to the prize rungs. A rank-1
Euclidean kissing of `𝔭` is not an edge of G1.

**G3 (dependency hypergraph).** Complete, uniform, all structure in the colors. 335-C is
a statement about those colors: a ternary defect occupies one color (one linearized
coordinate). The uncolored Turán problem remains the wrong maximum (Graham–Sloane,
`108.6` bits). The colored problem cannot be a rank-`≥2` uniformity conspiracy on the
ternary side.

**T4 / pencil containers (GRAPH_PRIZE §6.3).** A pencil sweeps one address coordinate
affinely in `γ` (R334 §1). Extra witnesses beyond the antipodal ride would be extra
realized addresses on that line. 335-C says those extras, if they come from ternary
accidents, are rank-1 overloads of that one swept coordinate — they cannot be a
simultaneous overload of a second window. This organizes T4's accident half; it does
not bound the realized-address count, and it does not prove T4. The structural
(crystal / parity-ride) half of T4 is char-0 and was never the seam.

**T3 / S2.** The all-words half still terminates at Lemma M (rank `≥ 3` windows) plus
cleanliness. 281-C already reduced the *structured* downstairs classification to the
seam; 335-C says that seam is rank 1. Lemma M is a different stratum (Prony rank of the
*word*, not rank of the collision lattice). 335 does not prove T3 or T5.

**O1 / T1, O2 / T2.** Untouched. T1 is machine-checked (`r125FamilyCount` / `t1`). T2 is
the quotient write-up (R333). Neither rides the seam.

---

## 5. The questions: unique decoding as we build the tree

The packing language names the questions, and splits one that looks like a single question
into two.

At depth `j` the folded code on a cell of size `n_j = 256/2^j` is
`RS[𝔽_p, μ_{n_j}, k_j]` with `k_j = 128/2^j`, distance `d_j = n_j−k_j+1 = 64/2^{j−1}+1`,
unique-decoding radius `t_j = 64/2^j`. Building the tree is one fold per level: a parent
cell splits into two children, a strong antichain of size `2^{j+1}`.

> **Q_MDS(`j`).** Does unique decoding *of the folded code* hold on every cell at depth
> `j`?  **Yes, for every admissible `p`, every `j`.** Folded RS is RS; MDS is hereditary
> along the tower (136-B: the minors are 2-units). This is not a question about the prime.
> It is why FRI can fold at all.

> **Q_pack(`j`, `p`).** Do the unique-decoding *spheres of the cells* remain pairwise
> disjoint as a packing, at this prime?  Ultrametrically: yes, always — the cells are a
> strong antichain, residual kissing zero (335-B). Euclideanly: this is whether `𝔭`
> supplies a contact between two cells that the tree does not. **That is cleanliness,
> one cell-pair at a time, and by 335-C it is rank 1.**

The second question is the one the instruction is asking. "Can the prime support unique
decoding as we descend" means: at each fold, does `Q_pack(j, p)` stay true — can we add
the next strong antichain to the tree without the Euclidean packing of `𝔭` introducing a
kiss between children that the ultrametric packing forbids.

R289's stall is exactly the gap between the two Q's. Descent transfers the *law* and the
*mean* of unique decoding (Krawtchouk, finite differences, max = mean at each cell's own
horizon). It does not transfer the *maximum* of the parent. The parent maximum is
`Q_pack` at the parent's depth, and that is where `p` is allowed to speak.

**How deep a cell can carry a sphere.** A cell supports a unique-decoding ball of the
*global* code only while `|cell| ≥ t = 64`, i.e. `256/2^j ≥ 64`, i.e. **`j ≤ 2`**. Past
depth 2, a cell of size `32` cannot contain a 64-error ball; unique decoding of the
global code is then a packing of *unions* of cells (the crystal: antipodal pairs at
depth 1, and so on). The tree of global unique-decoding spheres is two folds deep —
capacity, Elias, list; the prize window. Horizon interpolation (support `n−k = 128`)
is stricter: `|cell| ≥ 128` forces **`j ≤ 1`**, which is why one free condition equals
one rung (278-C) and why the binding orbit is the depth-1 cell (GRAPH_PRIZE §3).

Deeper folds still have `Q_MDS = yes` (the folded code on a size-32 cell uniquely
decodes `t = 8` errors of *itself*). They do not decide the global packing. Availability
halves the exponent each step; only depths 0 and 1 reach the allowance.

> ### **335-E (the questions, named).** Unique-decoding packing of disjoint cells is MDS
> (335-F, all `p`). The prime is asked for the *next* contact: Euclidean kisses between
> sibling cells that are not pullbacks of both children. That is the cross term of the
> fold recurrence (335-G), rank 1, and it is 287-B read along the tree. [fresh as a naming]

---

## 6. How to prove it

Two theorems, then one remaining inequality. Unique decoding is the first; the prize is
the second.

### 335-F — unique-decoding spheres of disjoint cells do not overlap

> **Lemma 335-F.** Let `𝒞` be MDS of distance `d`, `t = ⌊(d−1)/2⌋` (so `2t ≤ d−1`). Let
> `C₁, C₂ ⊆ ℒ` be disjoint, and `c, c' ∈ 𝒞`. Write
> `U_i(c) := \{ y : \mathrm{supp}(y-c) ⊆ C_i,\ \mathrm{wt}(y-c) ≤ t \}`.
> If `U_1(c) ∩ U_2(c') ≠ ∅`, then `c = c'` and the unique common point is `c` itself
> (zero error). In particular the positive-radius unique-decoding spheres of distinct
> cells of a strong antichain are pairwise disjoint, for every field.

*Proof.* Take `y` in the intersection. Then `y-c` is supported on `C₁` and `y-c'` on
`C₂`, so `c-c' = (y-c')-(y-c)` has weight `≤ 2t ≤ d-1`. MDS forces `c = c'`. Then
`y-c` is supported on `C₁ ∩ C₂ = ∅`, so `y = c`. ∎

At the prize, `d = 129`, `t = 64`, `2t = 128 = d-1`. The lemma is sharp and still
holds. Q_MDS plus 335-F is **Q_pack at unique-decoding radius, proved, all `p`, all
`j`**. Building the tree does not threaten unique decoding. The prime is not in the
proof.

This is not the prize. List radius at rungs 1–2 is disagreement `126`–`127`, `2T ≫ d`,
and the same argument permits `c ≠ c'`. Spheres overlap *by design*: that overlap is
the crystal (the involution, R117). Extra overlap is Euclidean kissing of `𝔭`.

### 335-G — the fold recurrence: sibling kisses are the cross term

The fold on the relation lattice is the even/odd split (R312, Algorithm S). With
`γ = α^2` and `D(X) = ∑_{i<h} ε_i X^i`,

```
D(α)  =  A(γ)  +  α B(γ),     A(X) = ∑_j ε_{2j} X^j,   B(X) = ∑_j ε_{2j+1} X^j.
```

`D(α) = 0` iff `A(γ) = −α B(γ)`. Partition those pairs:

| | `A(γ) = B(γ) = 0` | `A(γ) = −α B(γ) ≠ 0` |
|---|---|---|
| meaning | both children are relations of the folded lattice | a parent-only kiss: neither child is a relation, the siblings contact at the parent |
| count | `R_{h/2}^2` | `\mathrm{Cross}_h` |
| packing | pullback of the strong antichain (universal vanishing, 319-C; crystal) | Euclidean kissing between sibling cells, rank 1 (335-C: both vanishing is rank 2 and ternary-empty at the prize scale for the *ideal*, here it is counted separately as the square) |

Let `R_h` be the number of ternary vectors in the relation lattice of degree `h`,
including `0`. Then

> **Theorem 335-G.** `R_h = R_{h/2}^2 + \mathrm{Cross}_h`, with `R_1 = 1` (the only
> ternary in `ℤ` vanishing at `α^0` is `0`). Consequently `R_h = 1` for all dyadic
> `h` **iff** `\mathrm{Cross}_{2^v} = 0` at every fold. [cited: the split is R312's
> identity; the partition and the `R_1` base are **fresh** as a named recurrence]

The square is the tree. The cross term is the prime. 335-F says the unique-decoding
spheres never contribute to Cross (they cannot overlap). Cross is fed only by vectors
heavier than `t` — at the prize, the even-weight ternary mass that 287-B sums.

The weighted form, which is what the gate consumes: write `Θ_h(x)` for the ternary
theta of the degree-`h` lattice. The same split gives a recurrence
`Θ_h(x) = Θ_{h/2}(x)^2 + Ξ_h(x)`, where `Ξ` is the generating function of Cross.
Open 287-B is `Θ_{128}(1/2) − 1 ≤ 0.918`. By 335-A the `w = 16` part of `Ξ` (and of
the square) is `≤ 2^{-7}`. The rest of `Ξ_{128}(1/2)` is the open term.

### What remains, in one inequality

> **To prove Q_pack at list radius (and 287-B):** bound the cross term
> `Ξ_{128}(1/2) = ∑ \{ 2^{-w(A)-w(B)} : A(γ) = −α B(γ) ≠ 0,\ A,B \text{ ternary} \}`.
> Equivalently: the map `(A,B) ↦ A(γ)/B(γ)` on even-weight ternary pairs of total
> weight `≥ 18` hits `−α` with mass `≤ 0.910`.

Three ways to hit that inequality, only the first is native to the tree:

1. **Mixing of the glue (the tree's proof).** `A(γ)/B(γ)` is a ratio of two half-length
   evaluations. A Weil / geometric-progression bound on
   `\#\{(A,B) : A(γ) + α B(γ) = 0\}` of square-root quality would close the mass arm
   at `w = 64` (the character-sum of R282, estimated rather than evaluated). No such
   bound is in the campaign. This is the missing lemma, and it is a bound on
   **sibling kissing**, not a new object.
2. **Banaszczyk / smoothing on `𝔮𝔭`.** Available; HANDOFF records that it would likely
   prove the theta bound. It does not use the tree, and it reimports the convexity
   287-A was written to avoid. Backup, not the first try.
3. **Emptiness of Cross at every fold.** Implies `R_{128} = 1` and 287-B with both
   hands. Heuristic room `53` bits; every instrument since R288 aims here; none
   reaches `h = 128`. The tree does not make this easier than the global question
   (a weight-`64` parent need not restrict to a relation of either child).

Do not re-tread: enumerating to `w = 16` (inert for the mass, 335-A already prices
that shell), Northcott, unweighted LP, square-root cancellation of `(e_1,e_2)`.

**The prize is not proved.** Unique-decoding Q_pack is. List-decoding Q_pack is the
cross term of one fold recurrence, and that term is 287-B.

---

## 7. Status

```
335-C   PROVED, 288-A pointed inward: no nonzero ternary in an ideal of norm ≥ p^2;
        rank-≥2 address lattices ternary-empty; seam irreducibly rank 1.
335-A   ASSEMBLED: N_16 ≤ 512 (114-A) => first term of 287-B ≤ 2^{-7} = 0.0078125
        (117× under 0.918). Certificate shell is a ledger line.
335-B   VACUITY: the ultrametric tree is a strong antichain (pairwise disjoint equal-
        radius balls; residual kissing zero). Accidents are Euclidean kissing of p.
        The graph configuration is the horizon packing (rung 0).
335-D   DICHOTOMY, priced: remaining 287-B is rank-1 even ternary in q*p at the named
        prime; emptiness or mass-at-64; no third arm.
335-E   QUESTIONS: unique-decoding Q_pack = 335-F (proved, all p). List Q_pack =
        Cross term of 335-G = 287-B.
335-F   PROVED: MDS packing of disjoint cells at radius t, 2t ≤ d-1.
335-G   RECURRENCE: R_h = R_{h/2}^2 + Cross_h. The square is the tree; Cross is
        the prime. Open 287-B is Ξ_128(1/2).
OPEN    287-B itself (the rank-1 mass at w=64, or emptiness of q*p);
        T3 (S2 / Lemma M); T4 (realized-address count on the swept line);
        T5; PrizeFieldInhabited.
```

## Fences

335-C's inequality is 288-A's, with `p^2` in place of `p·p'`; the Parseval/Ramanujan step
is inherited and carries that round's fence (`deg D < 128`, Ramanujan sums for
`0 < |k| < 128`). The identification "rank-`r` address lattice = ideal of norm `p^r`" is
the Newton linearization already in Theorem A / R111; it is **not** a theorem about
raw elementary-symmetric collisions of degree `≥ 2` that fail to Newton-reduce. 335-A
inherits 114-A's domain `log_2 p ≥ 254.55` (the prize design point sits inside; the
bottom of the admissible window `[2^{254}, 2^{254.55})` is not covered by 114-A, and for
those `p` the first term falls back to 304-A's cofactor `≤ 4` plus an uncounted unit
orbit — a genuine hole in the ledger, not in 335-C). 335-B is the ultrametric packing law (equal-radius balls disjoint or equal) plus 136-B /
Maschke (the partition survives reduction); it does not say the *address map* is injective,
it says the *tree packing* has kissing number zero. The identification of G1 at `a = 0`
with an edgeless graph is MDS plus the definition of the conflict graph; "strong antichain
of decoding supports" is the packing reading of that, not a new combinatorial theorem.
`t_j = 64/2^j` and the cutoff `j ≤ 2` for global unique-decoding balls are Hamming-radius
arithmetic from `d = 129`; horizon support `n−k = 128` gives the stricter cutoff `j ≤ 1`,
and the two should not be merged. 335-F's `2t ≤ d-1` is MDS; the identification of
`U_i(c)` with "the unique-decoding sphere of a cell" is the support-restricted ball,
which is the packing object the strong antichain sees. 335-G's `R_h = R_{h/2}^2 + Cross_h`
counts *all* ternary relations, not the `2^{-w}`-weighted gate; passing to `Θ`/`Ξ` is
the same partition and is not written as a separate theorem. `R_1 = 1` is the `h = 1`
check shown. 335-E/G name the remaining inequality; they do not bound `Cross` or `Ξ`.
No computation was run; `2^{448} < 2^{508}`, `512·2^{-16} = 2^{-7}`, and
`0.918·128 = 117.504` are re-checked arithmetic.

**The prize is not proved.** But the seam now has a shape in the packing language: it is
not residual ultrametric kissing (there is none), it is not a rank-`≥ 2` lattice, it is
not the certificate shell, and it is not a graph configuration of G1 (those live at the
horizon). It is the deeper Euclidean kissing of one rank-1 even-weight ternary packing at
one prime, at weight `≈ 64`, which is the statement 287-B always was, with the false doors
closed.
