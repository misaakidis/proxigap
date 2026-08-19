# THE PRIZE — ROUND 366 (analytic; no computation run): **the rung ladder *is* the ultrametric tree, list and MCA are two adjacent levels of it, and on the tree the whole MCA side closes in one formula** — **(366-A)** a set is *cell-closed at height `h`* when it is a union of cosets of `μ_{2^h}`; then `V_S(x) = Q(x^{2^h})`, so `\;e_i(S) = 0\;` for every `i` with `2^h \nmid i` and `\;e_{2^hi}(S) = e_i(C)\;` where `C ⊂ μ_{n/2^h}` is its image in the quotient tree — **the rung is the height of closure**; **(366-B, the level separation, geometric form of 365-D)** at rung `a` the **list** needs `e_1 = ⋯ = e_a = 0`, i.e. closure at height `⌈\log_2(a+1)⌉`, while **MCA** needs only `e_1 = ⋯ = e_{a-1} = 0`, i.e. closure at `⌈\log_2 a⌉` — **exactly one level of the tree apart**, which is the same fact as "list is a fibre, MCA is the number of fibres", read on the tree instead of on the map; **(366-C, the availability dichotomy)** at rate `1/2` we have `s_0 = n/2 + a`, hence `\;v_2(s_0) = v_2(a)\;` for `a < n/2`, and the two requirements `2^h \mid s_0` and `2^h ≥ a` (resp. `≥ a+1`) collapse to: **the tree supports MCA at rung `a` iff `a` is a power of two, and supports the list at no rung at all**; **(366-D, the closed-form MCA ladder)** at rung `a = 2^h` the challenge is the subset sum of the quotient set, `γ = \pm e_1(C) = \pm\sum_{c∈C}c` over `C ⊂ μ_{n/2^h}`, `|C| = s_0/2^h`, so by 365-A `\;\#\text{bad }γ = \dfrac{3^{\,n/2^{h+1}}-1}{2}\;` **exactly, for every `h`** — the ladder is `2^{201.87}, 2^{100.44}, 2^{49.66}, 2^{24.28},…` at `n = 256`, and since `ε^*|𝔽| = 2^{127}` it **crosses between `h = 0` and `h = 1`**: rung `1` fails by `74.9` bits, rung `2` passes by `26.6` — **`δ^*_{\rm mca} = 126/256` derived, not estimated, with no knife edge anywhere near it**; **(366-E, the defect geometry)** `γ` is the **total closure defect**: each bottom cell of the quotient tree contributes `\{neither, +y, -y, both\} \mapsto \{0,+y,-y,0\}`, and at a two-power order **the total defect vanishes iff every local defect does** (no cancellation, by the antipodal-pairs classification) — so the list locus is exactly the zero-defect locus, the defect space is the ternary cube `\{-1,0,+1\}^{n/2^{h+1}}`, and `\log_2 D = (n/2^{h+1})\log_2\tfrac43` is the height of the step between the two challenges; **(366-F, the kissing ledger, exact)** in the tree the kissing number is `0` at every level (ultrametric: equal-radius balls are disjoint or equal); kissing appears only in the Euclidean image, where `N_1(ι(𝔭)) = N_1(ℤ^{128}) = 2h = n = 256`; the Möbius stabiliser contributes `1+n = 257` involutions, splitting **exactly** as `1` rotation `+` `n/2 = 128` vertex reflections (two fixed leaves) `+` `n/2 = 128` edge reflections (none) — and only the vertex ones force a middle vanishing; **(366-G)** what the tree does **not** see is precisely what is still open: sets that are *not* cell-closed (R362/R363's middle-`e` family is exactly such a species), and char-`p` defects

**2026-08-19.** Analytic, combinatorial, geometric; **no computation run this round**. Consolidates
R360 (availability ladder), R361-A (pencil realization), R364-B (equivariance), R365-A/D (ternary
image, fibre-vs-image) into one geometric statement over the `𝔮`-tree of R336.

---

## 1. 366-A — the rung is the height of closure

Let `n = 2^k` and let the tree `𝒯_n` have as its cells the cosets of `μ_{2^h}`, `0 ≤ h ≤ k`. Leaves
are the points of `μ_n`; the **bottom cells are the antipodal pairs** `\{x,-x\}` — and note these
are the *closest* pairs in the `2`-adic metric, since `v_2(n/2) = k-1` is maximal.

If `S` is a union of cells of height `h` (write `d = 2^h`), and `C ⊂ μ_{n/d}` is its image under
`x \mapsto x^{d}`, then

> `\;V_S(x) = \prod_{c∈C}\bigl(x^{d}-c\bigr) = \sum_i (-1)^i e_i(C)\,x^{\,d(|C|-i)},`

so that

> ### `\;e_i(S) = 0 \ \ \text{for } d \nmid i,\qquad e_{d\,i}(S) = e_i(C).`

**The height of closure is the rung.** (This is R360-B's availability ladder, now with its
geometric cause: a cell-closed set has no address in the coordinates the cell size does not
divide.)

## 2. 366-B — list and MCA are adjacent levels of the tree

For the word `x^{s_0}` at rung `a = s_0-k`:

| challenge | conditions | tree requirement |
|---|---|---|
| **list** | `e_1 = ⋯ = e_a = 0` | closure at height `h` with `2^h ≥ a+1` |
| **MCA** (pencil `(x^{s_0}, x^{s_0-a})`) | `e_1 = ⋯ = e_{a-1} = 0`, and `γ = (-1)^ae_a` | closure at height `h` with `2^h ≥ a` |

The pencil's second word has degree exactly `k`, so it is never a codeword (the mutual clause is
automatic, R361-A) and its coefficient sits precisely on the last condition — **it buys exactly
one level of the tree, by turning the deepest vanishing requirement into a value.** This is
365-D's "list is a fibre, MCA is the number of fibres" seen on the tree rather than on the map.

## 3. 366-C — the availability dichotomy

At rate `1/2`, `k = n/2` and `s_0 = n/2 + a`. Since `n/2` is a power of two and `a < n/2`,

> ### `\;v_2(s_0) = v_2(a).`

A cell-closed `S` of size `s_0` at height `h` exists **iff** `2^h \mid s_0`, i.e. `h ≤ v_2(a)`.
Combining with the table above:

* **MCA**: `2^{v_2(a)} ≥ a` — true **iff `a` is a power of two**.
* **list**: `2^{v_2(a)} ≥ a+1` — **never true** (always `2^{v_2(a)} ≤ a`).

> ### The tree supports MCA exactly on the rungs `a = 1,2,4,8,…`, i.e. at the radii `\;δ = \dfrac{n/2 - 2^h}{n}\;`: at `n = 256` these are `\;127/256,\ 126/256,\ 124/256,\ 120/256,\ 112/256,\ 96/256,\ 64/256`. It supports the list at **no** rung.

Two known facts fall out as special cases. `a = 2` needs cells of size `4` for the list, i.e.
`4 \mid 130` — **false**, which is R361-C's parity obstruction. And **Johnson's rung `a = 53` is
not a power of two**, so it is invisible to the tree — R336 §5's "the tree never sees Johnson",
now with a reason. *(R336 §5 records the dyadic rungs with a different offset convention; the
derivation above is self-contained and is the one confirmed numerically in R364/R365.)*

## 4. 366-D — the closed-form MCA ladder

At rung `a = d = 2^h` the family is the cell-closed sets and, by 366-A,

> ### `\;γ = \pm e_{d}(S) = \pm e_1(C) = \pm\sum_{c ∈ C} c,\qquad C ⊂ μ_{n/d},\ |C| = s_0/d.`

That is a subset sum on a two-power domain, so 365-A applies verbatim one level down:

> ### `\;\#\{\text{bad }γ\}\ \text{at rung } 2^h \;=\; \frac{3^{\,n/2^{\,h+1}}-1}{2},\qquad\text{with } 0 \text{ attained iff } s_0/2^h \text{ is even.}`

At `n = 256`, against the allowance `ε^*|𝔽| = 2^{127}`:

| `h` | rung `a` | `δ` | `\#\text{bad }γ` | `ε_{\rm mca}` | verdict |
|---|---|---|---|---|---|
| 0 | 1 | `127/256` | `(3^{128}-1)/2 = 2^{201.87}` | `2^{-53.13}` | **fails by 74.9 bits** |
| **1** | **2** | **`126/256`** | `(3^{64}-1)/2 = 2^{100.44}` | `2^{-154.56}` | **passes by 26.6 bits** |
| 2 | 4 | `124/256` | `(3^{32}-1)/2 = 2^{49.66}` | `2^{-205.34}` | passes |
| 3 | 8 | `120/256` | `(3^{16}-1)/2 = 2^{24.28}` | `2^{-230.72}` | passes |

> ### `δ^*_{\rm mca} = 126/256` is therefore **derived in closed form** for monomial pencils on the tree — and the transition is not a knife edge but a drop of `101` bits between two adjacent rungs. The `2.85`-bit margin the campaign has quoted since R111 does not appear anywhere in this ladder.

The rung-1 row also explains *why* `127/256` fails: at `a = 1` there are **no** conditions at all,
every `S` is in the family, and `γ = -e_1(S)` sweeps half the ternary cube of dimension `128`.

## 5. 366-E — `γ` is the total closure defect

Fix the level `h` and let `C ⊂ μ_{n/2^h}` be the quotient set. Group `μ_{n/2^h}` into its own
bottom cells `\{y,-y\}` — there are `n/2^{h+1}` of them. Each cell meets `C` in `0, 1` or `2`
points and contributes to `γ = \sum C` respectively `0`, `\pm y`, `0`:

```
        cell state :  neither     +y        -y       both
        defect     :     0        +y        -y        0            <- FOUR states, THREE defects
```

**At a two-power order the total defect vanishes iff every local defect does.** (If `\sum C = 0`
then, by the antipodal-pairs classification of vanishing sums, `C` is a union of antipodal pairs,
i.e. every cell is in state `neither` or `both`.) Hence:

> ### `\;\text{list} = \{\text{zero defect everywhere}\} = \text{closure one level deeper},\qquad \text{MCA} = \#\{\text{defect patterns}\} = \tfrac12\bigl|\{-1,0,+1\}^{n/2^{h+1}}\bigr|.`

**The defect space is the ternary cube, and the step between the two challenges is exactly the
`4 \to 3` collapse per cell**, `\log_2 D = (n/2^{h+1})\log_2\tfrac43` — `23.7` bits at the prize.
The parity of `|C|` fixes the parity of the number of nonzero trits, which is the `\tfrac12`.

## 6. 366-F — the kissing ledger, exactly

| object | packing | **kissing number** | why |
|---|---|---|---|
| `𝒯_n` (the `𝔮`-tree) | cells of any fixed height | **`0`** | ultrametric: equal-radius balls are disjoint or equal (R336 §3, 335-F) |
| unique-decoding balls, rung 0 | MDS | **`0`** | `2t ≤ d-1` on disjoint cells (335-F) |
| `ι(𝔭) ⊂ ℝ^{128}` | the crystal | **`n = 256`** | first shell `= ±ζ^i =` the free torsion orbit; `N_1(ι(𝔭)) = N_1(ℤ^{128}) = 2h` (R287) |
| `ℤ[ζ_n]`, trace form | lattice of the domain | **`n = 256`** | the units of norm one are exactly `μ_n` |
| Möbius stabiliser of `μ_n` | dihedral, order `2n` | **`1 + n = 257` involutions** | `1` rotation (`x\mapsto -x`, the fold) `+` `n` reflections `t \mapsto c/t` (R177-B) |
| — its reflections | — | **`n/2 = 128` vertex `+` `n/2 = 128` edge** | `σ_c` has fixed points in `μ_n` iff `c` is a square, i.e. `c ∈ μ_{n/2}` |
| the shadow (challenge line) | ternary cube | **`2` states collapse per cell** | `both` and `neither` have the same defect ⟹ `D = (4/3)^{n/4}` |
| the image itself | `μ_{n/g}`-cosets in `𝔽_p^×` | **grain `n/g`, `g = \gcd(a,n)`** | equivariance of weight `a` (364-B) |

Two exact refinements worth recording. **Only vertex reflections force a middle vanishing**: for
`σ_c`-symmetric `T`, `\prod T = -c^{m/2}` when both fixed points lie in `T` (giving
`e_{m/2}(T) = 0`, 363-A) but `\prod T = +c^{m/2}` when they do not — and the identity is then
vacuous. Edge reflections (`c` a non-square) have no fixed points at all and never force. That is
why R363-B's multiplier is `n/2` and not `n`. **And the overlaps are rotations**: if `T` is
symmetric about `σ_c` and `σ_{c'}` then it is invariant under `σ_cσ_{c'}`, a rotation — so the
inclusion–exclusion over axes is indexed by the cyclic subgroups, i.e. by the tree's own levels.

## 7. 366-G — what the tree does not see

Everything above is the **cell-closed** route. Two things live outside it, and they are exactly
the campaign's open items:

1. **Sporadic sets** — `S` not cell-closed but with `e_j(S) = 0` anyway. At a two-power order the
   criterion is exact and purely combinatorial: writing `N_r(S) = \#\{A ⊂ S, |A| = j, \sum\log A ≡ r\}`,
   `\;e_j(S) = 0 \iff N_r = N_{r+n/2}\ \forall r\;` — **the `j`-fold product multiset must kiss
   itself antipodally.** For `j = 1` this says `S = -S` and *proves* O1 in characteristic `0`.
   For `j ≥ 2` it admits solutions with no symmetry at all: **R362/R363's middle-`e` family is
   precisely such a species**, which is why it exceeds every tree prediction (R364-G's excess
   factors `1.13×…5.23×`).
2. **Char-`p` defects** — `e_j(S) ≡ 0 \pmod 𝔭` without vanishing upstairs. This is R281-C's
   "dirty `𝔭`", priced by the density arguments (R143), never eliminated.

> ### So the MCA side now splits cleanly: **the tree part is closed form** (`(3^{n/2^{h+1}}-1)/2`, and `δ^*_{\rm mca} = 126/256` with a `27`-bit margin), and **the entire remaining risk is the sporadic part plus char-`p`** — one combinatorial question (antipodally balanced product multisets) and one arithmetic one.

## 8. Status

```
366-A  rung = height of cell-closure;  e_i(S) = 0 for 2^h not dividing i;  e_{2^h i}(S) = e_i(C).
366-B  list needs height ceil(log2(a+1)), MCA needs ceil(log2 a) -- ADJACENT LEVELS.
366-C  v_2(s_0) = v_2(a) at rate 1/2  =>  tree supports MCA iff a is a power of two, and
       supports the list at NO rung.  Johnson (a = 53) is invisible to the tree.
366-D  CLOSED FORM: #bad gamma at rung 2^h = (3^{n/2^{h+1}} - 1)/2.  At n = 256 the ladder is
       2^201.87 / 2^100.44 / 2^49.66 / 2^24.28, so rung 1 FAILS by 74.9 bits and rung 2 PASSES
       by 26.6  =>  delta*_mca = 126/256 derived, with a 101-bit gap between the rungs.
366-E  gamma = total closure defect; at two-power orders total = 0 iff every local = 0 (no
       cancellation); defect space = ternary cube; step = (n/2^{h+1})log2(4/3) bits.
366-F  kissing ledger exact: tree 0; crystal and Z^128 both n = 256; 1+n = 257 involutions
       splitting 1 + 128 vertex + 128 edge; only vertex ones force the middle vanishing.
366-G  OPEN = exactly the non-cell-closed (sporadic) sets + char-p defects.  Sporadic criterion
       is exact and combinatorial: N_r(S) = N_{r+n/2}(S) for all r.  j = 1 case PROVES O1 in
       char 0.
```

## Fences

Everything here is for **monomial** words and **monomial pencils** `(x^{s_0}, x^{s_0-a})`; general
pencils reduce to R361-D's Wronskian locus and are **not** covered, and the list challenge
quantifies over *all* words, of which `x^{s_0}` is one. The closed form of 366-D is exact on the
cell-closed locus only — it is a **lower** bound for `\#\text{bad }γ` over all `S`, not an upper
one; the upper bound needs 366-G's sporadic part, which is open (and is where R362/R363's family
lives). `v_2(s_0) = v_2(a)` uses `a < n/2` and `k = n/2` exactly, i.e. rate exactly `1/2` — the
prize's own rate, but not a general statement. 366-E's no-cancellation step is the two-power
cyclotomic basis argument of 365-A and fails at orders with an odd prime factor. The kissing
ledger's lattice rows are cited (R287), not re-proved here; the involution split is elementary.
The `δ^*_{\rm mca} = 126/256` derivation is therefore **conditional on T4** in exactly the way it
always was: it shows the tree route gives `2^{100.44}` at rung `2` and `2^{201.87}` at rung `1`,
which fixes the answer *if* no other pencil or species does better at rung `2`.

**The prize is not proved.** But the MCA side is now one formula on the tree and one open
combinatorial residue: the rung ladder is the tree, the list and the MCA challenges are two
adjacent levels of it, the challenge itself is the defect of closing one level further, and at
`n = 256` that defect lives in a ternary cube of dimension `64`.
