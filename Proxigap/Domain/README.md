# `Proxigap/Domain/` — the smooth-domain formalization

*The domain definition and everything the corpus has established about
`Λ_max`, machine-checked. Standard axioms, zero `sorry`, green under
`lake build`.*

The rest of `Proxigap/` formalizes the **protocol** layer of ePrint 2026/680 —
proximity gaps, correlated agreement, the Johnson bound, the certified attack
instances. This directory formalizes the **arithmetic** layer underneath it:
the object the grand challenge is actually about, and the structure the corpus
has found in it.

## Start here

`Basic.lean` is the domain definition; nothing else in this directory
introduces an object. It fixes

```text
    μ_n = {1, g, …, g^{n−1}} ⊂ F ,          n = 2^v,  g a primitive n-th root
    p_r(M) = Σ_{a ∈ M} a^r ,   E_w(M) = (p_1(M), …, p_w(M))
    Λ_max(m, w) = max_z #{ M ⊆ μ_n : |M| = m, E_w(M) = z }
    block d j = g^j · μ_d ,    B = n/d ,    d₀(w) = least power of 2 > w
    IsPTE w A B : A, B disjoint, equinumerous, p_r(A) = p_r(B) for r ≤ w
```

Two design commitments make the downstream proofs work: the domain is a
`structure` carrying a **named generator** (the block decomposition is a
statement about `g`, not about "some subgroup"), and the characteristic
hypothesis `∀ k ≤ w, (k : F) ≠ 0` is carried **explicitly where used** rather
than assumed globally, so char 0 and char > w are one theorem.

## Module map

| module | theorem | corpus claim |
|---|---|---|
| `Basic` | the domain, `E_w`, `Λ_max`, blocks, PTE pairs | `OBJ.CODE` |
| `Vanishing` | `p_r(g^j μ_d) = 0` for `d ∤ r`; `E_w(block) = 0`; seed invariance | `MILE.SEED.SANDWICH` |
| `Duality` | `Λ_max(m,w) = Λ_max(n−m,w)` **exactly** | `MILE.DUALITY` |
| `PTE` | collision ⟺ PTE pair; floor `a ≥ w+1`; BCH `2a ≥ w+2`; the balanced constraint doubles it | `MILE.PTE`, `MILE.PTE.FOURIER` |
| `Condensate` | `C(B,t) ≤ Λ_max(t·d, w)`; `4^t < t·Λ_max` at `B = 2t` | `MILE.SEED.SANDWICH`, `CAP.FALSE` |
| `Elimination` | `E_w` injective on sets of size `≤ w`; `Λ_max ≤ B·2^{(B−1)d}` | `IT.INJECTIVITY`, `MILE.TBLOCK` |
| `Averaging` | the double count; `t`-block elimination for **every** `t` — and its ceiling | `MILE.TBLOCK`, `G-AVERAGING` |
| `Energy` | `Σ_z h_z = C(n,m)`; `Λ_max^r ≤ Σ h_z^r`; the tail split | `REFRAME.NOMAX`, `T3.MOMENT.BAR`, `SA.TAILSPLIT`, `GAP.SA.TO.C1` |
| `SABarrier` | `Λ_max(m,m−1) ≤ n` **free**, so `Conj:SA`'s ℓ² route is redundant at its own parameters | `SA.FREE.BOUND`, `GAP.SA.TO.C1`, `G-MULTISET` |
| `Locator` | `E_w(M) = E_w(M') ⟺ deg(σ_M − σ_{M'}) < k` — a fibre is a coset of `RS_k`; and `e ⇒ p` unconditionally | `notes/THE_MECHANISM.md` |
| `Weyl` | `χ(E_w M) = ∏ ε_χ(x)`; `Σ_z h_z χ(z) = E_a(χ)`; Newton in the Weyl sums; Plancherel | `PTE.EXCESS.IS.WEYL`, `G-WEYL` |
| `Moment` | `Σ_χ ‖E_a(χ)‖² = \|F\|^w·Σ_z h_z²`, exactly `\|F\|^w·C(n,a)` for `a ≤ w`; large values | `SA.WEIL.LEMMAS` (M4), `CZ.LADDER.UNIFIED`, `G-BOUNDS` |
| `Targets` | the open problems as `Prop`s; monotonicity in `w`; duality-invariance of the target | `JOHNSON.MILESTONE`, `MILE.NO.COUNTING` |
| `Sandwich` | the canonical seed decomposition; `Λ_max ≤ 2^B·Ψ`; `PolySeedMax → PolyLambdaMax` | `MILE.SEED.SANDWICH` (upper half), `G-SANDWICH` |
| `Interleave` | the **`m` is free**: `⟨γ,·⟩` collapses `C^{≡m}` to `C`, so the two list challenges coincide — exactly for `\|F\| < 2^256` | `LIST.INTERLEAVE.FREE`, `G-INTERLEAVE` |
| `BlockPacking` | packing on **any** sub-arena; blocks and deletions both make it worse, termwise | `GEOMETRY.NOT.PROVER.SIDE`, `G-CAPREACH` |
| `Terwilliger` | the **base-pointed frame**: the sphere profile `a_i` of the list, the graded packing facet, the unique-decoding facet, and why neither improves the bound alone | `TERWILLIGER.BASEPOINT.FRAME`, `G-TERWILLIGER` |
| `Coupling` | the facet that **couples spheres**: the second moment of the covering multiplicity, sharpened by integrality — and a no-go showing no additive gain can move the Johnson radius | `COUPLING.FACET.NOGO`, `G-TERWILLIGER` |
| `Cocycle` | transitivity of agreement — **real structure for the `Z`'s, vacuous for the bound**, because a common base point makes it hold for arbitrary sets; and the coefficient `κ` as an explicit parameter | `COCYCLE.VACUOUS`, `G-TERWILLIGER` |
| `Extremal` | the **spherical reading**: the list is a code in a cone, Johnson is Rankin, and the equality case forces the covering multiplicity into `{q, q+1}` — a saturating list covers `μ_n` as evenly as the integers allow | `EXTREMAL.BALANCED`, `G-TERWILLIGER` |
| `Embedding` | classical scaling made explicit: `√d_H` **is** Euclidean over `ℚ`, the Gram matrix is PSD — one constraint per test vector — and `Coupling.lean` uses exactly one of them | `EMBEDDING.PSD.FAMILY`, `G-TERWILLIGER` |
| `Occupancy` | **the first bound in this directory past the Johnson radius**: a list on a line is `1`-separated off its direction's zero set, giving `L·(n−e−z) ≤ n−z` — finite to `δ_min ≈ 0.5` against Johnson's `0.2929`. The hypothesis is *linear*, not metric | `OCCUPANCY.PAST.JOHNSON`, `G-TERWILLIGER` |
| `Concentration` | **`h` is not boundable**: the family `λ + (β−λ)Q` collapses to one value wherever `Q(x) = 1`, and `Q = X^j` does that on the whole block `μ_j` — the witness is the simplest **ghost** `1 − X^j` | `CONCENTRATION.GHOST.WITNESS`, `G-TERWILLIGER` |
| `Thin` | **beating the ghost**: an agreement class has its differences in a smaller space, so occupancy recurses on dimension — `\|Λ\|·(n−e−z)^d ≤ (n−z)^d`, past Johnson, one factor per dimension | `THIN.DIMENSION.RECURSION`, `G-TERWILLIGER` |
| `Depth` | **the dimension bound `d + z ≤ k`**, sharp, proved combinatorially by peeling — and feeding it back reproduces `WorstCase`'s packing bound *exactly* | `DEPTH.DIMENSION.SHARP`, `G-TERWILLIGER` |
| `Triple` | **the third moment** — the first constraint the sphere profile cannot see; the degenerate manifold splits at `t = K^{3/2}·n`, and generic triples reach `δ < 0.370` against Johnson's `0.293` | `TRIPLE.MOMENT.SPLIT`, `G-TERWILLIGER` |
| `Variance` | every bound here is a contraction of **one** incidence tensor `M[x,c]`; contracting over *positions* gives Johnson, over *codewords* gives packing — and the metric relating the two indices is the DFT | `VARIANCE.TWO.CONTRACTIONS`, `G-TERWILLIGER` |
| `FirstMoment` | the **`w = 0` Fourier term**: `Σ_f \|Λ\| = \|C\|·V`, a refutation with no construction | `FOURIER.FIRST.MOMENT`, `G-FOURIER` |
| `Lower` | **Johnson as the real lower end** — per code, interleaved — and why the budget cannot move it | `LOWER.JOHNSON.SATURATED` |
| `Ladder` | the **ST20 rungs** as the shape of the open window; rung `L = 2` is **false** wherever the field is small relative to `C(n,r)` — by counting, no search | `ST20.LADDER.L2.UNTESTABLE`, `ST20.LADDER.L2.FALSE.SMALLQ` |
| `Threshold` | **the prize target repaired**: the threshold exists in `ℝ`, is unique, and Johnson ≤ it ≤ capacity unconditionally | `PRIZE.TARGET.THRESHOLD` |
| `MCAGrid` | the **grid repair on the MCA side**: the literal MCA requirement is unsatisfiable, `IsMCADeltaStarGrid` replaces it | `MCA.GRID.REPAIR`, `G-TRANSCRIPTION` |
| `Rescale` | every theorem transfers from the subgroup `μ_n` to **any coset** `a·μ_n` — Def 2.12's actual object | `SMOOTH.COSET.TRANSFER`, `G-SMOOTH` |
| `DeltaStar` | **the composition**: every proven constraint on `δ*_C` as one bracket, plus what would close it | `DELTASTAR.BRACKET` |
| `Delsarte` | the **LP test function without characters** — and its floor is the first moment | `DELSARTE.FLOOR`, `G-FOURIER` |
| `Coset` | the **`∀ f` is free too**: `\|Λ(C,δ,f)\|` depends only on `f + C`, and an information set is a transversal — `\|F\|^{n−k}` words, not `\|F\|^{nm}` | `LIST.COSET.QUANTIFIER`, `G-QUANT` |
| `PerCode` | the paper's own per-code predicate; the resolution requirement is unsatisfiable as written; the grid repair; **`δ = (n−k)/n` admissible ⟺ `C(n,k) ≤ ε*·\|F\|`** | `G-TRANSCRIPTION` |
| `DualSweep` | every bound run at `min(m, n−m)`; which are self-dual and why; `Λ_max ≤ 1` at **both** ends | `MILE.DUALITY`, `IT.INJECTIVITY` |
| `WorstCase` | `\|Λ(RS_k,δ,f)\|·C(m,k) ≤ C(n,k)` for **every** `f`; and the same bound run at `n−m` via duality, better by 828 bits at the Johnson edge | `G-WORSTCASE`, `MILE.DUALITY` |
| `Dictionary` | the fibre **is** an RS list for locator words — and strictly smaller than the worst case | `G-DICT` |
| `Bridge` | `Smooth → IsSmoothDomain` (680 Def. 2.12); the Newton hypothesis discharged | `G-SMOOTH`, `G-CHAR` |
| `Capacity` | `¬ ListBoundHolds` at and above `1 − ρ` — the **negative half** of the prize; the bracket; attainment; the tower **is** the condensate | `G-NEGATIVE`, `CAP.FALSE` |
| `MCA` | the **other** grand challenge: `ε_mca ≤ #{S}/\|F\|` for every linear code; the spike attack refuting `δ ≥ 1 − (k+1)/n`; and **`ε_mca(C,0) = 1/\|F\|` exactly**, so below `2^128` no radius is admissible | `MCA.COUNTING.CAP`, `MCA.SPIKE.CEILING`, `MCA.ZERO.EXACT`, `G-MCA` |
| `Tower` | [ABF26] Lemma C.5 / Cor. C.6–C.7 in general, no `native_decide`; `q=0` gains **nothing** at the prize rates, and the odd antipodal family gives `δ*_C < (1−ρ) − 1/512`, and the **coset family** doubles it to **`(1−ρ) − 1/256`** — the first ceilings strictly inside the window | `KKH.C6.GENERAL`, `KKH.C6.VACUOUS.AT.PRIZE.RATES`, `KKH.C7.ODD.GAP`, `G-WORSTCASE` |
| `Instances` | `μ₁₆ ⊂ F₁₇`, `μ₃₂ ⊂ F₉₇`, the condensate realised, and a closed numeric bracket | — |

## The four results worth naming

**Complement duality is exact, and it is worth using everywhere**
(`Smooth.lambdaMax_compl`, `DualSweep.lean`). Because
`p_r(μ_n) = 0` for `1 ≤ r < n`, complementation is a syndrome-negating
bijection of fibres. So the list problem at rate `ρ` *is* the list problem at
`1 − ρ − 2γ`. The corpus had this as a measured coincidence over 32 sweep
points; it is now a theorem with no hypothesis beyond `w < n`. Swept across the
directory it improves the packing bound by 828 bits at the Johnson edge, opens a
second window for `IT.INJECTIVITY` at high agreement, and shows syndrome fibres
are singletons whenever `min(m, n−m) ≤ w` — not merely `m ≤ w`. The bounds it
cannot improve are exactly the self-dual ones, all three by `Nat.choose_symm`.

**The collision problem is a PTE problem, and its floor is Newton's**
(`Ew_eq_iff_isPTE`, `IsPTE.card_ge`). Two `m`-subsets collide iff their
symmetric difference is a Prouhet–Tarry–Escott pair of degree `w` on `μ_n`, and
any such pair has size `≥ w + 1`. `pte_floor_beats_bch` states the corpus's
`[FINDING]` as a theorem: the coding bound (`eq_zero_of_moments_vanish`, the
RS/BCH minimum distance, proved directly by a locator-polynomial argument)
gives only `2a ≥ w + 2`, so the balanced `{−1,0,1}` constraint is worth exactly
a factor two — and it is the only place the group structure of `μ_n` enters.

**The condensate is free, and exponential** (`choose_le_lambdaMax`,
`lambdaMax_exp_lower`). Unions of full blocks give `C(B,t)` members of the
fibre over `0` in *every* instance, with no arithmetic input. At the middle
`t = B/2` that is `> 2^B/B`. This is the unconditional shadow of `CAP.FALSE`:
the grand challenge is not open up to capacity — it is open in a *window*,
whose upper end this closes.

**Both terms of `THE_FORMULA` are theorems, and they are independent**
(`Energy.choose_le_lambdaMax_mul`, `Condensate.choose_le_lambdaMax`).
`C(n,m) ≤ Λ_max·|F|^w` is pure pigeonhole and uses nothing about the domain;
`C(B,t) ≤ Λ_max(t·d,w)` is pure block structure and uses nothing about the
field. That is why `notes/THE_FORMULA.md` takes a `max` and not a sum: they are
two separate lower bounds with no proved interaction.

**The ℓ²/ℓ^∞ gap is exactly two inequalities** (`lambdaMax_pow_le_moment`,
`moment_le_lambdaMax_mul`). `Λ_max^r ≤ Σ_z h_z^r ≤ Λ_max^{r−1}·C(n,m)`, and
nothing else. `GAP.SA.TO.C1` — the record that an ℓ² programme cannot deliver
an ℓ^∞ target — is that pair of statements and the `r`-th root between them.

**A fibre is a coset of the Reed–Solomon code** (`Ew_eq_iff_degree_sub_lt`).
Two `m`-subsets share a syndrome iff their locators differ by a polynomial of
degree `< k = m − w`. So the fibre is a `k`-dimensional affine family of monic
degree-`m` polynomials intersected with the completely-split-over-`μ_n` locus —
`notes/THE_MECHANISM.md` as a theorem. The proof needed the *unconditional*
half of Newton–Girard (`psum_eq_of_esymm_eq`), which the corpus asserts and had
never proved.

**`Λ_max` is a strict lower bound on the Reed–Solomon list size**
(`Dictionary.lean`). The fibre over `E_w(M₀)` is exactly the list for the
received word `−σ_{M₀}|_{μ_n}`, so lower bounds transfer to the grand
challenge — but an explicit word at `n = 16` has list size `7` against
`Λ_max = 4`, so **upper** bounds do not. `objects.md`'s "[exact]" is false;
`JOHNSON.MILESTONE` as stated is not the prize. See `G-DICT`.

**And it is bracketed** (`WorstCase.lean`). For every received word,
`|Λ(RS_k,δ,f)|·C(m,k) ≤ C(n,k)` — unconditional, at any radius, by packing.
With the dictionary that gives
`Λ_max ≤ max_f |Λ| ≤ C(n,k)/C(m,k)`. Measured at `n = 16, k = 2, m = 4`:
`4 ≤ 7 ≤ 20`. The upper bound is exponential because packing is metric-only;
improving it needs arithmetic input, which is what `Weyl.lean` is a socket for.

**And duality halves its exponent for free** (`lambdaMax_mul_choose_le_compl`).
Packing is sharper on small agreement sets and complementation makes them small,
so running the same argument at `n − m` gives a strictly better bound above half
agreement — at `n = 4096, ρ = 1/2, δ = 0.30` (just above Johnson) `2^793` against
the direct `2^1621`. A metric count and an algebraic symmetry, proved for
unrelated reasons, composing.

**The grand challenge is bracketed on both sides** (`Capacity.lean`). The prize
predicate `GrandListChallengeAnswer` is a conjunction, and only its positive
half had ever been proved. `not_listBoundHolds_of_gt_capacity` supplies the
first `¬ ListBoundHolds` in the repository: above Shannon capacity the list
around the **zero word** already contains the `|F|` codewords `λ·∏_{x∈S}(X−x)`,
against a budget of `2^{-128}|F|`. With the Johnson half that gives
`1 − √ρ ≤ δ*(ρ) ≤ 1 − ρ` — `0.293 ≤ δ* ≤ 0.5` at rate `1/2` — in the
challenge's own vocabulary, on standard axioms, with no `native_decide`. The
endpoint is excluded too: at the capacity radius the list around `x ↦ x^k` is
exactly `C(n,k)` (`choose_le_listSize_interleave_capacity` and
`listSize_at_capacity_le`), and Fermat prime factors give a family where that
beats the whole field, so `δ*(1/2) < 1/2` **strictly**. Below the endpoint the
ceiling cannot move: `δ*` is field-independent while list-decoding capacity
`H_q^{-1}(1−ρ)` is not, and sharpening past `1 − ρ` is equivalent to solving the
prize. See `G-NEGATIVE`.

**`t`-block elimination is unconditional, and its ceiling is one block**
(`Averaging.lean`). The missing averaging step is a double count over
`powersetCard`, so `MILE.TBLOCK` holds for every `t`. Then two theorems bound
the route: above the injectivity threshold one block always survives, so
`C(B,t)·2^{(B−t)d} ≥ 2^{d₀(w)} > 2^w` for every admissible `t`
(`two_pow_le_tblock`); and at balanced agreement `2m ≥ n` the hypothesis forces
`t ≤ 1`, so the family collapses to `IT.INJECTIVITY` exactly where the milestone
lives (`tblock_le_one_of_balanced`). The corpus's measured gains at `B = 4` are
real and are reproduced — `2^{1026}` against `C(n,m) = 2^{3317}` at
`n = 4096, t = 3` — and they sit on the `2^{d₀}` floor, which is as good as the
route gets.

**The seed sandwich closes, and the reduction has two hypotheses**
(`Sandwich.lean`). The seed decomposition is canonical, so "uniqueness" was
vacuous and `Λ_max ≤ 2^B·Ψ` follows. But the sum runs over all `2^B` block
subsets, so `Ψ` must range over the whole residue class `s ≡ m (mod d₀)` — the
corpus's `|S| = m mod d₀` read literally, as a single size, does not reduce —
and `2^B` is a constant only at fixed `B`, which is exactly why the bound does
not contradict `lambdaMax_exp_lower`. Measured at
`n = 16, w = 2, B = 4`: the sharp form is within ×3 of the truth, the crude
`2^B·Ψ_max` form within ×10, and passing to block-free sets divides `Λ_max` by
only ≈ 1.6 — not by the condensate `C(4,2) = 6`.

**The second moment is exact, and it is not enough** (`Moment.lean`). For
`a ≤ w`, `Σ_χ ‖E_a(χ)‖² = |F|^w·C(n,a)` — an identity, no estimation — against
the trivial `‖E_a(χ)‖ ≤ C(n,a)`. So the syndrome transform has exactly
square-root cancellation on average with no arithmetic input. Fed through
`lambdaMax_sq_mul_le` that yields `Λ_max ≤ √C(n,a)`: exponential. The moment is
*sharp* in the range where it can be computed and still cannot see a polynomial
bound, which turns `T3.MOMENT.BAR` from a heuristic into a witnessed
obstruction. What `G-BOUNDS` still wants is a *pointwise* bound off the trivial
character — Weil, Deligne — and that is the geometric half mathlib cannot host.

## What is deliberately *not* here

* The step from `Locator.lean` to the actual list-decoding quantity
  `|Λ(RS, δ, f)|`. See `G-DICT` in `GAPS.md` — this is the programme's
  load-bearing seam and it has no proof anywhere.
* Anything `MEASURED`. `CondensateExact` and `OnlyBlocksBelow` are
  **definitions** in `Targets.lean`, not theorems — the census that supports
  them is `experiments/pte_on_mu_n.py`, and it is evidence, not a proof.

## Relation to ArkLib

[Verified-zkEVM/ArkLib](https://github.com/Verified-zkEVM/ArkLib) formalizes
the *protocol* side — IOPs, oracle reductions, the FRI/STIR machinery and its
soundness arguments — over the same Lean 4 / mathlib base. The two are
complementary and meet at the list-size bound: ArkLib's soundness statements
consume a bound on `|Λ(C, δ, f)|`, which is exactly what `Λ_max` here is. The
`Proxigap.Challenges` / `Proxigap.ProximityGap` layer already states the 680
challenge predicate in that consumable form; this directory is the arithmetic
that would supply it above Johnson.

## Registers

`HANDOFF.md` — **start here**: the problem, the object, the target, what is
proved dead, what survives with its exact obstruction, and directions ranked.
`INSIGHTS.md` — what formalizing taught us that the prose did not say.
`GAPS.md` — what this directory does *not* establish, by severity.

## Building

```bash
source "$HOME/.elan/env"
lake exe cache get      # mathlib oleans; required before the first build
lake build              # builds everything, including this directory
```
