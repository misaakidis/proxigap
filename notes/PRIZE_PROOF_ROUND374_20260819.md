# THE PRIZE — ROUND 374 (analytic; R335 mined as instructed): **the strong-antichain grading — because every tree level is a partition, the off-tree mass carries a well-defined *boundary tower*, the challenge families fibre exactly over it, every nonzero stratum is a genuine hyperplane section, defects at the named prime cannot compound across levels (an inward-window theorem with an explicit ℓ²-window), and the packing inequality provably cannot close at family level — it must be run at image level** — **(374-A, proved)** each tree level is a strong antichain (a partition of `μ_n` into cells), so every `T` has a well-defined **boundary tower** `(F_1, F_2, …)`: `F_1` = the partially-occupied bottom cells (the pair-free core), and recursively `F_{h+1}` = the core of the descended set `X_h ⊂ μ_{n/2^h}`; `T` is reconstructible from its tower, the challenge family **fibres exactly** over towers (iterated peeling), and the zero tower is precisely cell-closure — the ladder; **(374-B, proved)** every nonzero stratum is cut by a **genuinely nonzero** linear form on the level-below `e`-vector: the coefficient of `e_{\lfloor j/2\rfloor}(X)` is `e_{j \bmod 2}(F)`, which is `1` for even `j` and `e_1(F) ≠ 0` (pair-free, ternary-generic) for odd `j` — the grading never degenerates, so 373-D's hyperplane-section lemma is exactly the per-stratum question, at every level at once; **(374-C, proved — 335-C pointed at the tower)** at an admissible prime, a mod-`p` defect vector with folded coefficient vector `D ∈ \{-2,…,2\}^{128}` satisfying `\;‖D‖_2^2 ≤ 245\;` lies in **at most one** rank-1 address lattice — `|N(D)| ≤ (‖D‖_2^2)^{64} ≤ 245^{64} < 2^{508} ≤ p^2` — in particular **every purely ternary folded defect (`‖D‖^2 ≤ 128`) serves exactly one level and one coordinate of the tower: char-`p` defects do not compound down the tree**; **(374-D, proved impossibility)** the packing inequality **cannot be closed at family level**: the graded family sum has its maximum at boundary `f = 74` with mass `2^{239.5}` against the `2^{127}` allowance — `112` bits over — so any proof must credit the **image-level collapse** (the per-stratum orbit quantization and fibre degeneracy of R364/365), which is where all the measured absorption lives; **(374-E)** the safety program, restated in one sentence: *prove per-stratum image bounds whose graded sum contracts* — the antichain guarantees the grading is exact and non-overlapping, 374-B guarantees no stratum is degenerate, 374-C guarantees the named prime cannot leak mass between strata, and what remains is the one self-similar image bound

**2026-08-19.** Analytic; the only computation is constant-checking (the `ℓ^2` window and the
graded-sum maximum). Sources mined per instruction: R335 (§0(ii) the strong antichain, 335-B,
335-C and its inward norm window, §5's Q_MDS/Q_pack split), R336, R369/paper §15, R373.

---

## 1. 374-A — the boundary tower [proved]

Level `h` of the tree partitions `μ_n` into cells (cosets of `μ_{2^h}`): a **strong antichain**
(pairwise disjoint, inclusion order — R335 §0(ii)). Because it is a partition, the occupancy of
`T` in each cell is well-defined, and at the bottom level (`h = 1`, the antipodal pairs) the
cells split as: empty, full, or **partial** — the partial ones are exactly the pair-free core
`F_1`. Descending (squares of the full pairs) and iterating:

> ### `\;T \;\longleftrightarrow\; (F_1, F_2, …, F_k)`, `F_{h}` = the partially-occupied height-`h` cells after `h-1` descents — the **boundary tower**. The map is a bijection onto admissible towers, the challenge family fibres exactly over towers by iterated peeling, and the **zero tower `(∅,…,∅, \bar T)` is cell-closure**: the stratum the ladder enumerates.

*Proof.* Uniqueness of the pair-free decomposition at each level (paper §13, Lemma "cores");
well-definedness of "partial" needs only that the cells partition — the strong-antichain
property; the fibration is the peeling identity applied once per level (paper §15). ∎

This is R335's "nested strong antichains" made quantitative: the antichain is *why* off-tree
mass has an unambiguous ledger. Overlapping covers would double-count boundary; partitions
cannot.

## 2. 374-B — no stratum degenerates [proved]

Fix a tower stratum with first nonzero core `F` at level `h`, condition index `j` there. The
level-`(h+1)` condition is `\sum_i (-1)^i e_{j-2i}(F)\, e_i(X) = 0`, a linear form in the
`e`-vector of `X` whose coefficient at `i = \lfloor j/2 \rfloor` is `e_{j \bmod 2}(F)`:

* `j` even: `e_0(F) = 1` — nonzero always;
* `j` odd: `e_1(F)`, nonzero for a pair-free core over a ternary-generic pair
  (a vanishing `e_1` would force antipodal symmetry inside a pair-free set).

> ### Every nonzero-boundary stratum is a **genuine hyperplane section** one level down. The grading has no degenerate strata, at any level; 373-D's lemma is the per-stratum question and nothing else is hiding.

## 3. 374-C — defects cannot compound down the tower [proved, with an explicit window]

R335-C's inward norm window, pointed at the tower. Let `p` be admissible and let a char-`p`
defect be witnessed by `D = \sum_{i<128} d_i ζ^i ∈ ℤ[ζ_{256}]`, the folded coefficient vector of
a `\{-1,0,1\}`-relation on `μ_{256}` (so `d_i = c_{ζ^i} - c_{-ζ^i} ∈ \{-2,…,2\}`). Serving two
tower conditions means `D` lies in an ideal of norm `≥ p^2`. Parseval over the `128` odd
characters gives `\sum_σ |σ(D)|^2 = 128\,‖D‖_2^2`, and AM–GM:

> `\;|N(D)| \;\le\; \bigl(‖D‖_2^2\bigr)^{64}.` So `|N(D)| < p^2` whenever
> `\;‖D‖_2^2 \le 245\;` (`245^{64} < 2^{508} \le p^2`), and then **`D` serves at most one
> rank-1 address lattice** — one level, one coordinate.

Purely ternary folded vectors have `‖D‖_2^2 ≤ 128`: **always inside the window**, recovering
335-C; entries of size `2` (a relation meeting both members of some pairs) are covered up to
`ℓ^2`-mass `245` — e.g. any defect touching at most `61` doubled pairs. *Consequence*: the
per-stratum counts at the named prime are additive across the tower up to the heavy tail
`‖D‖_2^2 > 245`; a single arithmetic accident cannot inflate two strata, so the graded ledger of
374-A has **no cross-terms from the prime** inside the window. (Fence: outside the window —
high-`ℓ^2` defects — nothing is claimed; this is the same boundary R335 §1's fence drew.)

## 4. 374-D — the family-level route is dead; the image-level route is forced [proved]

Suppose the hyperplane-section lemma held in its strongest family form (`C_0 = 1`): stratum
`F_1 = f` at the prize would still contribute up to
`\binom{128}{f} 2^{f} \cdot \text{crystal}_{n/2}\bigl(\tfrac{126-f}{2}\bigr)`, and the graded sum
peaks at `f = 74` with

> `\;\binom{128}{74}\,2^{74}\cdot\binom{64}{13} \;≈\; 2^{239.5}\;\gg\;2^{127}.`

> ### **The packing inequality cannot close at family level, even granting the strongest per-stratum family bound.** The `112`-bit gap is exactly the budget that the **image-level collapse** must pay — the per-stratum orbit quantization (weight arithmetic, R364-B/C) and fibre degeneracy (R365-B) — which is precisely where the measured absorption sits (`max_j` image within `[-0.5, +0.6]` bits of the crystal at six orders while families overshoot by up to `9×`).

This kills, once and for all, any hope that a purely combinatorial count of sporadic *sets*
suffices: T4's object is the image, and the safety program's remaining lemma must be stated
about images. (It is the same lesson as INSIGHT 3, one level deeper: first the word had to be
carried; now the challenge map must be.)

## 5. 374-E — the program, one sentence per pillar

```
antichain   (374-A)  the off-tree ledger is exact and non-overlapping: the boundary tower.
nondegeneracy (374-B) every stratum is a true hyperplane section; nothing hides.
arithmetic  (374-C)  the named prime cannot leak mass between strata (l2-window 245).
forcing     (374-D)  the remaining lemma is an IMAGE bound per stratum, not a family bound.
OPEN        the self-similar per-stratum image bound: for each core F, the gamma-image of
            {X : L_F(e(X)) = 0} is at most (margin) x crystal / (orbit size x degeneracy).
            Proving it at one level with room to telescope closes T4; its fibre form
            closes T3; its m-column form closes T5.
```

## Fences

374-A/B are proved at the stated generality (two-power `n`; ternary-generic where `e_1(F) ≠ 0`
is used). 374-C is proved for defects inside the `ℓ^2 ≤ 245` window; the heavy tail is open and
is a *named* exclusion, not an oversight — it is R335's own fence inherited. 374-D's
impossibility is an exact computation at the prize parameters granting the *strongest* family
hypothesis; it makes the image-level formulation necessary, not merely convenient. Nothing here
bounds any image; the open lemma is unchanged in difficulty and improved in precision. No
experiments were run.

**The prize is not proved.** But the antichain now does real work: it is the reason the
off-tree ledger is exact, the reason no stratum can hide, the reason the prime cannot smear
mass across the tower — and the reason we now know the last lemma must speak about images.
