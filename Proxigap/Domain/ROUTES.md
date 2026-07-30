# ROUTES — end-to-end paths to actually solving the prize

Written 2026-07-28, same session and method as `GENERICITY.md` (specialized
scanning and reasoning subagents; orchestrator-verified arithmetic). Standing
mode from here on: **think in Lean** — every route below names its next
statement as a Lean target, and a claim is not "open" until its statement
typechecks against the repo's definitions.

"Solving" means, per [ABF26]: for each rate ρ ∈ {1/2, ¼, ⅛, 1/16}, a value
δ*_C with BOTH a proof that the budget holds at δ*_C AND a proof that it fails
for every δ > δ*_C — for both grand challenges. Everything below assumes the
session's established board: list challenge ≡ equivariant genericity with the
target pinned at grid 520192; MCA reachable only through LineKernel-shaped
bridges; metric arguments capped at Johnson; the descent functor available.

## R1 — The 2-adic induction (the structural bet; fuses both challenges)

The descent embeds level v into level v+1; run it BACKWARDS as an induction.
Every codeword at level v+1 splits as P(x) = P_even(x²) + x·P_odd(x²) with
both halves degree < k/2 on μ_{2^v} — the FRI fold itself. A list element at
level v+1 therefore projects to a PAIR of level-v words, and a recursion

    Λ_max(v+1, δ) ≤ F(Λ_max(v, δ′), coupling(v))

would prove genericity by induction on the 2-adic tower, with the base case
checkable at small v. The coupling term is precisely a correlated-agreement
statement — the inductive step for the list challenge IS an MCA-type lemma at
the previous level. This is the prize's own protocol structure (FRI folds,
soundness = MCA + list) reused as proof structure, and it is the only route on
the board that needs both challenges and pays both back.
PRECEDENT, AND ITS WARNING (`fold_descent.md`, notes track, 2026-07-19): the
fold-descent has been walked for the *syndrome-fiber* object Λ_max(E_2) —
decomposition exact and verified, product bound Λ_max ≤ Λ_prof·Λ_sign proved,
and MEASURED EXPONENTIALLY LOOSE (factor ≈ 2^s/p² at the measured sizes), with
the closing lemma (a correlation of the two level-below problems) unproved.
Same axis, different object: that track descends the w=2 syndrome fiber, not
the radius-δ list. The measured looseness is the route's central warning: the
naive product recursion does NOT close, and all of the content is in the
correlation/coupling term — which for the radius-δ object is exactly where
correlated agreement (MCA) enters. This is not walked for Λ(C, δ, f).
Milestone 1: state the projection exactly — what does δ-closeness of f to C
at level v+1 give for (f_even, f_odd) at level v? (This is [ABF26]'s folding
lemma; the repo has it only protocol-side.) Milestone 2: a one-level exact
computation at v = 3→4 over a small field, measuring the coupling term for
the LIST object, side by side with fold_descent.md's fiber measurement.
Falsifier: if the list-object coupling term is as large as the trivial bound
at one level, the recursion never closes and the route dies the same death
the fiber-object product bound did.

### R1's keystone, stated — `Proxigap/Domain/FoldCoupling.lean`

Milestone 1 is done (`Fold.lean`). The coupling is now a named `Prop` with three
corrections forced by measurement and by arithmetic.

**(i) The margin is mandatory.** `O1.CENSUS.N32.CRYSTALLINE`: the naive form is
**FALSE at the agreement boundary** — at `n = 16` the failures sit in `2` of `150`
words, both at agreement *exactly* `(1−δ)n`, with bad-`γ` fraction `76–88 %`, not
`O(1/q)`; `0` failures in the other `148`. So `Smooth.FoldCoupling` carries an
explicit `margin : ℕ` and takes the hypothesis list at grid index `j − margin`.
`margin = 0` is the refuted form; `margin = 1` is what the census supports.

**(ii) The folded radius is a separate parameter, and the trivial value is
proved.** The fold preserves the *absolute* error count, not the relative one:
agreement `n−j` upstairs gives `|Both| ≥ n/2 − j` out of `n/2`, i.e. folded index
`jf = j` on half the domain — that *is* the factor 2.
`listSize_le_foldGamma_of_injOn` proves the coupling unconditionally at `jf = j`
for every injective challenge, so the entire open content is `jf < j`
(ideally `jf = ⌈j/2⌉`).

**(iii) THE CONSEQUENCE IS PROVED — this is the piece that pins the conjecture.**
`listSize_le_of_foldCoupling` and `listBoundHoldsFor_of_foldCoupling`:
`FoldCoupling` with `bound < |𝔽|`, plus a budget bound one level down at the
folded radius, gives `ListBoundHoldsFor F D.pts k m ((j−margin)/n) ε` — through
`Interleave.listBoundHoldsFor_interleave_of_base`, exactly as
`Fold.listBoundHoldsFor_fold` does. So the 2-adic induction *closes* the moment
the coupling is supplied, in precisely this form and no other.

**The master chain (the identification that reorganises the board).**
`foldGamma_eq_linePoint`: `foldγ f = foldE f + γ • foldO f` — literally
`LineDecoding`'s line `f₁ + γ·f₂` with `f₁ = foldE f`, `f₂ = foldO f`, on
`μ_{n/2}`. Therefore

```text
   MCA(v) ⟸ list(v) ⟸ coupling(v) = MCA-for-fold-lines(v−1) ⟸ list(v−1) ⟸ …
```

**R1's coupling at level `v` IS correlated agreement for the pair
`(foldE f, foldO f)` at level `v−1`** — the recursion the prize's own FRI
protocol runs, used as proof structure. Consequences: R3 is not a side branch but
the analysis of *this very line*, so `ClusterBound`'s dichotomy and `Shortened`'s
`u`-ladder apply to the coupling verbatim; and `Z(f₂) = Z(foldO f)` is the
**antipodal-symmetry locus of `f`**, which is where the coset weight `u` of
`Shortened` comes from on this route.

**The obstruction, named.** The trivial case shows why `jf < j` is hard rather
than merely unproved. Folded agreement equals `|Both|` up to `O(n/|𝔽|)` sporadic
hits — each position off `Z(foldO f)` is explained by exactly *one* `γ`
(`LineDecoding.eq_and_zero_of_two_challenges`), so a random `γ` collects
essentially none of them — and `|Both| ≥ agr − n/2` is **tight**, attained
whenever the agreement set meets each antipodal pair at most once. **So the
coupling is FALSE for arbitrary agreement sets.** It can hold only because the
agreement sets of a genuine RS list are antipodally structured — i.e. the
coupling is a *crystallinity* hypothesis about `μ_2`-blocks, the same object
`UMIN.NOGO.COSET.CLASS` and the 2-power PTE rigidity of the Seeds section
describe. That is the sharpest available statement of what R1 needs, and it
explains the census: the boundary words are exactly those whose agreement set is
antipodally *thin*.

Revised milestone 2: measure `|Both|` versus `agr − n/2` on actual RS lists (not
arbitrary sets) at `n = 16, 32` — i.e. measure the antipodal structure of real
agreement sets. If the excess over `agr − n/2` is `Θ(n)` on lists but `0` on
adversarial sets, `jf < j` is true and the proof must consume crystallinity; if
it is `O(1)`, R1 dies here and the death is the same one `fold_descent.md`
recorded for the fibre object.

**MEASURED VERDICT (2026-07-28, `experiments/antipodal_excess.py`): the
crystallinity is ABSENT — R1 as a crystallinity route is dead.** The
measurement upgraded the criterion honestly: literal `Θ(n)` is vacuous (any
`agr = Θ(n)` set gives it); the true null is the exact hypergeometric
expectation `E[X]_random = agr(agr−1)/(2(n−1)) − max(0, agr − n/2)` for a
uniformly random subset of the same size. Result: real RS agreement sets
match chance to within **1–3 % at every scale (n = 8, 16 exhaustive; 32
sampled), every category (random, codeword+noise, coset, and — decisively —
antipodally symmetric and antisymmetric received words), and every anchor**.
`X/X_max` sits flat at 0.42–0.48, never approaching the crystalline ceiling.
Real RS lists carry zero measurable antipodal clustering beyond coin-flip.

What survives, exactly: chance-level `X` gives `|Both| ≈ agr²/2n`, i.e.
**relative agreement SQUARES per fold level** — `1−δ_f = (1−δ)²`. That is
the √-loss law again: the same degradation that killed the [GCXK25] bridge
(`GCXK25.BRIDGE.DEAD.TWICE`) reappears as the *typical* behavior of the
fold. Three costumes, one wall: the naive product bound (fibre object), the
√-bridge (GCXK25), and now the chance-level fold — everything sub-capacity
meets the square. The one unexamined thread: the per-level gain over the
trivial bound is `j²/2n` (folded error `j(1 − j/2n)` vs `j`), and whether
compounding that gain down the 2-adic tower buys anything at all is a
five-line exact computation nobody has run — but no measured mechanism
supports better-than-chance coupling, so expectations should be low. The
2-adic induction machinery (Fold.lean, FoldCoupling.lean) remains sound and
PROVED; what died is the hypothesis that would have fed it.

*(The five lines, run at closing: `δf = 2δ − δ²`; at `δ* = 0.496094`,
`δf = 0.746` — folded agreement `0.254 < ρ = 1/2`, i.e. ONE chance-level
fold already exits the finite-list regime, and the budget is violated at
level one. The compounding gain matters only at small `δ`, the deployed
regime, where `SubJohnson.lean` already delivers unconditionally. R1's last
thread is closed. The route's residue: the proved machinery, the line
identification, and the √-wall unification.)*

## R2 — Equivariant genericity by rungs (list challenge, upper half)

The ST20 ladder decomposes the window into ~127 rung statements; each rung is
a higher-order-MDS-type property of μ_n. The known genericity technology (BGM:
generic Schubert transversality; Mukhin–Tarasov–Varchenko prove transversality
via the Gaudin/Bethe ansatz for REAL points) does not cover roots of unity —
but μ_n is not an arbitrary complex configuration either: it is the maximally
ℤ/n-symmetric one, and the Gaudin model at a cyclically symmetric point is a
studied object. The concrete question nobody has posed: does the MTV
simplicity-of-spectrum argument survive at the cyclotomic point, at least for
the L = 2 rung? A rung-2 statement is elementary to state: no 3 codewords of
RS[F, μ_n, k] pairwise agreeing on ≥ (1 − st20Radius(2))·n points around one
received word. The descent transports any rung FAILURE up the tower within
one field, so structural searches at small rungs over the prize field are
decisive in the negative direction; and Ladder.card_le_of_isRung already
proves rungs can only hold at large fields — which the prize field is.
Milestone: rung L = 2 for μ_{2^v}, small v, |F| ~ 2^256, decided structurally
(not brute-force — the field is too big; the search is over agreement
patterns, which the descent + Coset symmetry cut down).

## R3 — LineKernel for μ_n (MCA challenge, the only live route)

ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F| needs N̄, L̄ bounds per line — 20 bits
inside the list budget. Two attacks: (a) reverse-engineer [GG25] Thm 5.15's
proof for random domains and name the one property of the domain it consumes;
then either μ_n has it, or the character/Vanishing arithmetic substitutes, or
the obstruction is precise and new. (b) The persistent class lives on Z(f₂),
a fixed-locus-type object: feed the defect geometry (the session's corrected
picture) into the persistent-class bound.

**CLUSTER HALF: RESOLVED — `Proxigap/Domain/ClusterBound.lean`** (zero `sorry`,
standard axioms). The guess above — "the cluster half may be provable today from
κ = k−1" — was **wrong**, and the correct answer is a complete unconditional
dichotomy. Write `u := |univ \ Z(f₂)|` (the generator's weight). For `t + 1 ≤ k`:

```text
        u ≤ t      ⟹  the cluster class is EMPTY          (clusterClass_eq_empty)
        t + 1 ≤ u  ⟹  |𝔽| ≤ |N|·⌊u/(t+1)⌋, so |N| ≥ |𝔽|/u  (card_clusterClass_ge)
```

The two regimes partition the range of `t` (`clusterClass_zero_or_large`), so
**there is no poly(n) regime**: the cluster class is `0` or `≥ |𝔽|/n = 2^236`,
against a budget of `2^128` — missed by 108 bits for every line and every `t < u`.
The lower branch is forced by Reed–Solomon's own interpolation (`Coset.interpWord`
supplies a cluster witness at *every* challenge, and `card_sporChallenges_le`
caps each codeword at `⌊u/(t+1)⌋` challenges; pigeonhole does the rest), so no
choice of `f₁, f₂, t` evades it.

Why κ = k−1 cannot help, exactly: the Johnson consequence needs `(t+1)² > u·κ`;
`t+1 ≤ u ≤ n−k` and `κ ≥ k−1` leave only the covering-radius corner at ρ = 1/2,
and there the *distinct-challenge* overlap cap is `a₂ = max_v |agree(f₂,v) ∩ U|`,
which is `= u` outright whenever `u ≤ k` (interpolate `f₂|_U`) — so the condition
fails identically. Bounding `|N|` is not an independent lemma: it is the
bad-challenge count, i.e. the MCA statement itself. **Circular, not merely hard.**

**What survives, and it is the productive half.** `mcaBadFrac_le_of_persistent_only`:
taking `t := u` at a *coset-leader* representative of the line (legitimate —
`mcaBadFrac_translate`: `f₂ ↦ f₂ + w`, `w ∈ C`, shifts the line by the codeword
`γ·w`, so `u ≤ n − k`) kills the cluster term outright and leaves

```text
        mcaBadFrac C δ f₁ f₂  ≤  n · L̄ / |𝔽| ,    L̄ = #{c : (1−δ)n − u ≤ persAgr}.
```

So **R3 is entirely the persistent half**, and at `t = u` that is a list-decoding
statement for `f₁` on the sub-domain `Z(f₂)` — a *shortened* RS code of length
`n − u`, dimension `k`, rate `k/(n−u)`. R3 therefore reduces to a family of list
challenges indexed by the coset weight `u`: at `u = 0` it is the grand list
challenge itself, and it degrades monotonically, becoming vacuous as
`u → n − k` (rate → 1).

### R3, the `u`-analysis — `Proxigap/Domain/Shortened.lean`

"How far in `u` can any bound survive" has now been computed, and the answer at
the prize radius is **`u = 0`**. Two exact quantities decide it.

**Effective radius** (`shortenedRadius_eq`, `shortenedRadius_le/_mono`):

```text
        δ'(u) = 1 − ((1−δ)n − u)/(n−u) = δ·n/(n−u) = δ/(1 − u/n) ,
        ρ'(u) = k/(n−u) = ρ/(1 − u/n)               (shortenedRate_eq)
```

The error *count* `δn` is preserved while the domain shrinks: the radius
**loosens** and the rate **rises**, both strictly monotone in `u`. Consequence
for item 3's hoped-for unconditional corner: `δ' < J(ρ')` forces
`δ ≤ δ' < J(ρ') ≤ J(ρ)`, so

```text
        u*(δ)  =  n·(1 − [(√ρ + √(ρ+4δ))/2]²)  for δ < J(ρ),   and  u*(δ) = 0 for δ ≥ J(ρ).
```

At ρ = 1/2: `u*(0.05) = 423830`, `u*(0.20) = 154022`, `u*(0.25) = 70241`,
`u*(0.29) = 4696`, `u*(0.2928) = 151`, `u*(J) = 0`. **So the Johnson corner is
real but strictly sub-Johnson — `u* = 0` at and above `1−√ρ`, hence `u* = 0` at
every prize radius.** It is a genuine unconditional MCA statement for the
*deployed* (sub-Johnson) regime and worth recording; it is not prize-relevant, so
it is left as a typed target rather than formalized (it needs a `T`-restricted
version of `Proxigap.johnson_card_bound` plus the restriction transport).

**Excess redundancy** `r(u) := (n−u−k) − δn = (1−ρ−δ)n − u`. Each deleted
coordinate removes one redundant coordinate — worth `log₂|𝔽| = 256` bits of
first-moment suppression — and returns only `−log₂(1−δ') ≈ 1` bit of ball
entropy, so **the annealed persistent count rises by ≈ 255 bits per unit of `u`**.
Annealed `log₂ E[L̄] = log₂C(n−u, δn) − 256·r(u)`. The budget ladder
(`L̄ ≤ 2^108`, prize parameters):

| δ | `log₂E[L̄]` at u=0 | at u=1 | cost/unit | `u_max` |
|---|---|---|---|---|
| 0.30 | −52 762 950 | −52 762 694 | 255.49 | 206 579 |
| 0.40 | −25 825 543 | −25 825 288 | 255.26 | 101 192 |
| 0.47 | −7 007 151 | −7 006 896 | 255.08 | 27 472 |
| 0.49 | −1 636 153 | −1 635 898 | 255.03 | 6 416 |
| 0.4921875 | −1 048 771 | −1 048 516 | 255.02 | 4 112 |
| **0.49609375 = δ\*_C** | **−56.5** | **+198.5** | 255.01 | **0** |

and the law behind the last column is exact:

```text
        u_max^{annealed}(δ)      = n·(δ_cap − δ)          [the distance to q-ary capacity]
        u_max^{constructive}(δ)  = n·(1 − ρ − δ) = r(0)   [Singleton family, PerCode.not_listBoundHoldsFor_above]
```

because `n(1−ρ−δ) − n(δ_cap−δ) = n(1−ρ−δ_cap) = n·H₂(δ_cap)/log₂|𝔽| ≈ n/256 =
**4096**, *independently of δ*. So the inconclusive sliver is always 4096 wide,
and at `δ*_C` — the largest grid point below capacity — the annealed tolerance is
`n(δ_cap − δ*_C) = 0.18 < 1` (`prize_annealed_tolerance_lt_one`).

**The ladder at the prize radius, therefore:**

```text
   u = 0            mcaBadFrac = 0 outright     (mcaBadFrac_eq_zero_of_generator_mem)
   1 ≤ u ≤ 4095     annealed L̄ ≥ 2^198 — the route cannot certify; no witness yet
   u ≥ 4096         L̄ ≥ C(n−u, k) ≈ 2^{10^6} — constructively dead
```

and `u = 0` means `f₂ ∈ C`, where the bad fraction is **zero for free** — proved
inline (`Shortened.mcaBadFrac_eq_zero_of_generator_mem`: subtract `γ·f₂` from the
witness codeword and pair it with `f₂` itself). **At the prize radius the `t = u`
reduction certifies nothing that was not already free.** MCA is not refuted for
`u ≥ 1` — this *route* to certifying it is inconclusive there.

**Survival map of the machinery under puncturing.** (a) metric / Johnson /
packing / second moment: survives verbatim with `n → n−u`;
`Proxigap.johnson_card_bound` and `johnson_listBound` are stated for an arbitrary
index type, so they apply on `↥Z(f₂)` unchanged. (b) first moment: survives and is
what produces the ladder. (c) crystal / coset ceiling (`Tower`,
`UMIN.NOGO.COSET.CLASS`): survives with `n/E − #{blocks meeting Z(f₂)ᶜ}` usable
blocks, so a generator supported inside one `μ_E`-block costs one block and
nothing else — the defect geometry does *not* bite here, because the deleted set
is chosen with the line and can be put inside a block. (d) group structure:
`Z(f₂)` is not a group, but codewords are still restrictions of degree-`<k`
polynomials on `μ_n`, so locators and syndromes over `μ_n` still speak; the loss
is in block *availability*, not in `Vanishing.psum_block_eq_zero`.

**GG25 cross-check (from memory, to be scanned — do not cite).** [GG25] Thm 5.15
proves MCA near capacity for *random* evaluation domains. The random-domain
list-decoding line (Brakensiek–Gopi–Makam, Guo–Zhang, Alrabiah–Guruswami–Li)
consumes a *genericity* property of the evaluation points (higher-order MDS /
reduced intersection matrices), and **that property is closed under deletion — a
punctured random domain is again random.** If GG25 runs the same persistent/
cluster split, its persistent half is therefore `u`-insensitive, which is exactly
what fails for `μ_n`: the group structure is *not* preserved under puncturing.
That is a sharp, checkable prediction and the thing to look for. **Scan target:**
GG25 §5 — (i) is there a persistent/collinear split at all, (ii) is the domain
property it consumes closed under coordinate deletion, (iii) does the proof fix a
threshold `t` per line the way `LineKernel` does.

**Revised milestone.** The `t = u` composite is exhausted at the prize radius.
Either (i) sharpen the composite itself — bound the *bad-challenge count* directly
rather than routing through `|N|` and `L̄` separately (this is where the 4096-wide
sliver would be attacked), or (ii) pursue attack (a), reverse-engineering [GG25]
Thm 5.15 and naming the domain property it consumes. Attack (a) is now the more
likely of the two to produce something, and the `u`-insensitivity prediction above
gives it a concrete first question.

## R4 — The |Λ|/|F| bridge (collapse MCA into the list challenge)

The unique budget-admissible bridge shape. If ε_mca(C,δ) ≤ |Λ(C,δ)|/|F| holds
for RS on smooth domains, Lemma 6.8's two terms collapse and the prize is ONE
challenge at a factor-2 cost. Attack shape: every bad challenge γ on a line
is bad for a reason — either a codeword δ-close to f₁ + γf₂ with no common
witness (a list element of the line word), or nothing close (excluded by
definition of bad at radius δ). If distinct bad γ yield distinct elements of
Λ(C^{≡2}, δ)-type objects, injectivity gives the bridge. The repo's
card_agreeChallenges_le_one (one bad γ per witness set) is the germ; the
missing step is indexing bad challenges by codewords instead of witness sets.
Falsifier: [BGKS20]'s full-domain counterexample must fail the bridge — check
where the injection breaks there (n = |F| makes lines degenerate); if the
break is exactly the n ≪ |F| condition, the bridge has the right shape.

## R5 — Constructive narrowing: RESOLVED, no-go in the coset class

The u_min = 128 push ran and returned **outcome B, with the mechanism
isolated** (reasoner derivation, orchestrator-verified arithmetic; not yet
Lean). The exact reduction: a family at gain `q` grid steps IS a syndrome
fibre `{M ⊆ μ_n : |M| = 2^19 − q, E_q(M) = z}`, and within the class 𝔊_E
(agreement sets differing by unions of full `μ_E`-cosets off one fixed broken
coset) the maximum fibre is EXACTLY `C(n/E − 1, n/(2E))`, `E` = least 2-power
exceeding `q` — a step function: `2^250.67` (u=256), `2^123.17` (u=128),
`2^59.67` (u=64). The budget `2^128` falls between the first two steps; the
4.83-bit shortfall is the Stirling defect `½log₂(64π) + 1` exactly, and the
ceiling can only move in whole doublings of `E` — the quantization
`JOHNSON.THREE.CONSTRAINTS` predicted, made exact.

Load-bearing sub-results (all with the mechanism named):
* **Defect rigidity** (char F > q, Newton): two members of a fibre differing
  in ≤ q points are EQUAL — the tail carries zero entropy, so tail
  multiplicity is worth exactly zero, and every symmetric difference has
  `|M △ M′| ≥ 2q + 2` (twice the BCH distance — the 0/1 structure doubles it).
* **Multi-level collapse**: mixing divisor levels recurses to a single
  effective `E_tot > q` with the same terminal binomial; the concrete
  two-level swap (one `μ_8192`-coset for two `μ_4096`-cosets) is forced by
  `p_4096`-matching onto the antipodal label pair — which is the original set.
* **Head variation and antipodal composition**: zero and strictly-worse
  respectively (the head is pinned mod `X^n − 1` inside the degree budget).
* **Triple coincidence at q = 4096**: it is simultaneously one grid step below
  q-ary capacity, the point where the average list crosses below one
  (first-moment table: +199.53 bits at q=4095 → −56.49 at q=4096), and the
  point where the coset class loses 4.83 bits. Three independent routes
  (single-level 8192; two-level 4096×2; E=4096 with a subset-sum label
  constraint) all land on exactly `C(127,64)`. Any violating family must beat
  the annealed mean by ≥ 184.5 bits of pure structure — a new phenomenon,
  not a tuning.

**Two named escapes, both falsifiable, neither closed:**
* **(O1)** non-coset PTE-4096 configurations in `μ_{2^20}` over a 256-bit
  field: disjoint `A, B`, `|A| = |B| ≥ 4097`, `p_r(A) = p_r(B)` for
  `r ≤ 4096`, `A` not a union of `μ_8192`-cosets. Char-0 rigidity does NOT
  transfer (the norm argument needs `p > 2^{10485760}`, and an exotic mod-p
  triple exists at n = 88 in-repo). Cheapest decisive probe: exhaustive fibre
  census at `n = 32, q = 7, p = 97` (28M subsets, predicted max fibre 3, with
  the shape check: the 3 members must be the 3 coset choices).
* **(O2)** small characteristic: char F ≤ 4096 with `2^20 | |F| − 1` voids
  Newton/defect rigidity. Not deployed anywhere, not excluded by the prize
  statement — previously unlogged.

Lean targets: the defect-rigidity lemma (Newton pinning — `Vanishing.lean` +
mathlib symmetric-function API), and the class count as a formal ceiling
generalizing `Tower.isDeltaStarGrid_lt_coset_of_eq`. The field-size corollary
stands: for `|F| < 2^251.17` the machine-checked theorem already closes the
window from above; the sliver is `[2^251.17, 2^256)`, width 4.83 bits.
→ corpus `UMIN.NOGO.COSET.CLASS`

## R6 — Character-PSD × Vanishing (the bound-side wildcard)

The only mechanism satisfying JOHNSON.THREE.CONSTRAINTS' escape clause.
One-afternoon falsifier at n = 16: does the character-test-vector PSD region
cut anything above Johnson that u ≡ 1 does not? If yes, this is the germ of a
Johnson-crossing bound and feeds R2's rung proofs; if no, retire it.

## Sequencing (updated with R5's resolution)

R5 is resolved (no-go in class); its residue is the O1 probe (cheap,
decisive, doubles as the h_max exotic-mod-p test) and two Lean targets.
In flight as of this writing: R1 milestone 1 as Lean
(`Proxigap/Domain/Fold.lean` — the fold projection with exact
correlated-agreement bookkeeping, the γ-fold lemma as the MCA hook) and R1
milestone 2 as measurement (`experiments/fold_coupling_list.py` — the
coupling term at n = 16/8 over F₁₇, the bad-γ statistics). Next: R6 + R3(a)
falsifiers (cheap, parallel) → R2 rung-2 structural attempt informed by R1's
coupling data → R4 attempted once R3(a) names the domain property. R1 remains
the bet with compounding returns: its milestone 1 is prerequisite work for
three other routes.

Per-route Lean targets (the think-in-Lean ledger):
* R1: `Fold.lean` — `foldPair`, the ℕ-level `agr_top ≤ n/2 + |Both|`, the
  projection into `interleave (RSCode F G (k/2)) 2` at doubled radius, the
  γ-fold agreement lemma. Coupling lemma target (open):
  `listSize C δ f ≤ listSize C' δ (foldGamma γ f)` for all but
  `O(listSize)/|F|`-many γ.
* R2: rung-2 statement — `¬∃ c₀ c₁ c₂ ∈ RSCode, pairwise agreement ≥
  (1 − st20Radius 2 n k)·n around one f` — via `Ladder.IsRung` at large q.
* R3: cluster-half of `LineKernel` — `Nb ≤ poly(n)` from κ = k−1 +
  `card_sporChallenges_le` (LineDecoding.lean's own machinery).
* R4: the bridge statement `mcaBadFrac C δ f₁ f₂ ≤ listSize-type bound / |F|`
  — first as a typechecking `Prop`, then hunt the injection.
* R5 residue: defect rigidity (`E_q(M) = E_q(M′) ∧ |M ∖ M′| ≤ q → M = M′`,
  char > q) and the 𝔊_E class ceiling.
* R6: none yet — measurement gate first (a Gram matrix instance at n = 16).

## Seeds: diagonals, triangle inequality, crystal graphs, no glass

Four idea-seeds developed against the full board (2026-07-28, same session).
Status tags: **[THM-ℤ]** proved here over ℤ/ℂ · **[NUM]** verified arithmetic ·
**[PLAUS]** argued, not proved · **[SPEC]** framing only · **[KILL]** killed on
contact with the arithmetic. Standing rule applies: every surviving reading
ends in a statement that could typecheck against the repo's definitions.

**The frame.** Three candidate phases for the list landscape at gain `q`
(agreement `k+q`, fibre `{M ⊆ μ_n : |M| = 2^19 − q, E_q(M) = z}`):
**LIQUID** = the annealed/first-moment population (R5's table);
**CRYSTAL** = the coset-aligned families, exactly counted by R5's class theorem;
**GLASS** = a hypothetical family far above the annealed mean with no coset
structure. R5's no-go is "no glass inside `𝔊_E`"; O1 is "does the move graph
have non-crystalline edges at all". Seeds C and D are taken first because they
compose, and because C settles most of O1.

### C1 — The configuration graph, and the disconnection theorem **[THM-ℤ]**

Vertices: fibre members. Edges: PTE-`q` moves — `Basic.IsPTE q A B` with
`A = M ∖ M′`, `B = M′ ∖ M`, half-size `t := |A| = |B|`, so `|M △ M′| = 2t`.
Known before: the floor `t ≥ q+1` (defect rigidity / `IsPTE`'s own
`a ≥ w+1`), and crystalline moves at `t ∈ E·ℤ`, `E := d0 q`. The coordinator
asked whether the window `t ∈ [q+1, E−1]` is empty. **It is, and far more:**

> **Theorem (2-power PTE rigidity).** Let `n = 2^v`, `μ_n ⊂ ℂ`, `A, B ⊆ μ_n`
> disjoint, `|A| = |B| = t ≥ 1`, `p_r(A) = p_r(B)` for `1 ≤ r ≤ q`, and
> `E := d0 q ≤ n`. Then **`A` and `B` are unions of cosets of `μ_E`**; in
> particular **`E ∣ t`**.

*Proof (two lines, and it is 2-power-specific).* Put
`F(X) = Σ_{i∈I_A}X^i − Σ_{i∈I_B}X^i ∈ {−1,0,1}[X]`, `deg F < n`, `F ≠ 0`, and
`F(ζ^r) = 0` for `r = 0,…,q` (`r=0` is `|A|=|B|`). For `r ≥ 1`, `ζ^r` is a
primitive `2^{v−ν₂(r)}`-th root, so `Φ_{2^{v−ν₂(r)}} ∣ F`; as `r` runs over
`1..q`, `ν₂(r)` runs over `0..⌊log₂ q⌋`, and the product telescopes:
`∏_{t=v−L}^{v} Φ_{2^t} = (X^n−1)/(X^{n/E}−1) = Σ_{i<E} X^{i·n/E}` divides `F`.
So `F = (Σ_{i<E}X^{i·n/E})·V` with `deg V < n/E`; the `E` shifted copies of
`supp V` do not overlap, hence `V ∈ {−1,0,1}` and
`supp F = supp V + (n/E)·{0,…,E−1}` — a union of cosets of the order-`E`
subgroup of `ℤ/n`, i.e. of `μ_E`. ∎

Three consequences. (a) It **strictly strengthens the in-repo floor**: `E > q`
and `E ∣ t` give `t ≥ E ≥ q+1`. (b) The requested gap `[q+1, E−1]` is empty,
and so is every `(jE, (j+1)E)` — **the move graph is crystalline outright, not
merely disconnected below `E`.** (c) At `q = 4095` we have `E = q+1 = 4096`:
the record family sits at the **unique `q` in its `E`-block where the PTE floor
is tight and met by the crystal**. The telescoping is why 2-power domains are
rigid; for general `n` the lcm of the `Φ_{n_r}` does not collapse to a single
`(X^n−1)/(X^{n/E}−1)`.

Sanity check at `n = 8, q = 1, E = 2` **[NUM]**: `t = 2` admits only the
antipodal-coset swap (`{1,−1}` vs `{i,−i}`); `A = {1,i}` has no disjoint
partner (modulus of a 2-term 8th-root sum is `2|cos(θ/2)| ∈ {1.848, √2, 0.765,
0}`, and `√2` is realised only by `{1,i}` itself); `t = 3` is empty, as `2 ∤ 3`
predicts.

**Lean target — a clean three-part decomposition.**
1. `Polynomial`-only: `(∑ i in range E, X^(i*(n/E))) ∣ F → deg F < n →
   (∀ j, F.coeff j ∈ ({-1,0,1} : Set ℤ)) → ∃ V, F = (∑ …) * V ∧ ∀ j, V.coeff j ∈ {-1,0,1}`.
2. The cyclotomic step over `ℚ`: `Polynomial.cyclotomic`, `minpoly`,
   `IsPrimitiveRoot.pow`, and `Φ_{2^t} = X^{2^{t-1}}+1`.
3. The conclusion in the repo's vocabulary:
   `IsPTE q A B → A ⊆ D.pts → ∃ J : Finset ℕ, A = J.biUnion (fun j => D.block (d0 q) j)`
   — the exact converse of `Vanishing.Ew_union_blocks`, which supplies the ⟸
   direction already. This pair would make `PTE.IDENTITY.REGIME` a theorem
   rather than a limit statement, on 2-power domains.

### C2 — The mod-`p` half: transfer fails, but the margin is ~10^6 bits **[NUM]**

The char-0 argument does **not** transfer at `|F| = 2^256`: `F(ζ_ℂ)` is an
algebraic integer of modulus `≤ 2t` in a field of degree `n/2 = 2^19`, so
killing it needs `p > (2t)^{2^19} ≈ 2^{7 340 032}`. This is the honest reason O1
stays open, and it is why the repo's own exotic mod-`p` triple at `n = 88` is
the right warning. What replaces the proof is a margin:

| half-size `t` | `log₂ #{(A,B)} − 256·q` at `q = 4096`, `\|F\|=2^256` |
|---|---|
| 4097 (floor) | **−971 266** |
| 8191 (top of the gap) | **−910 466** |
| 8192 (first crystal) | −910 452 |
| 100 000 | −111 440 |
| **≈ 119 066** | **0 — the annealed crossover** |
| 262 144 (`≈ n/4`) | +524 268 |

So **the entire non-crystalline region below `t ≈ 119 066` is annealed-dead by
910 000 + bits** — against the 184.5-bit structural deficit the *family* would
need. O1's cheapest region is not merely unresolved, it is 5 000× further from
feasibility than the target it would serve. Combined with C1 this is as close
to "no glass" as one gets without the transfer theorem.

### C3 — The overlap composition, and the exact missing inequality **[NUM]**

The suggested composition — `Cocycle`'s `κ = k−1` capping overlaps from above,
defect rigidity quantizing differences from below — was run with exact
exponents at `n = 2^20`, `k = 2^19`, `q = 4096`, `m = k+q = 528 384`.

Second moment (`Cocycle.sum_covMult_sq_eq` + Cauchy–Schwarz on
`Coupling.covMult`) gives `L·(m²/n − κ) ≤ m − κ`. With `κ = k−1`:
`m²/n − (k−1) = 266 256 − 524 287 = −258 031 < 0` — vacuous, which **is**
Johnson above its radius. Replacing `κ` by the quantized cap `m − E` (every
move at least one whole block) gives `L·(m²/n − m + E) ≤ E`, and non-vacuity
needs

```
        E  >  m(n−m)/n  =  262 128 ,        available E = d0 q = 8192 .
```

> **The missing inequality, named exactly: the deficit is the exact rational
> factor `m(n−m)/(n·E) = 262128/8192 = 16383/512 = 32 − 1/512 = 31.998046875`**
> (an earlier draft rounded this to "32.00"; note `262128 = 32·8192 − 16`).
> Second-moment machinery needs the typical move to be
> `≈ n/4`; the crystal quantum is `≈ n/128`. Quantization at the block scale is
> **five binary orders of magnitude too fine to be seen by any second-moment
> argument.** This is a sharp, numeric restatement of
> `JOHNSON.THREE.CONSTRAINTS`, and it hands **R6 a target instead of a hope**:
> a character-PSD or third-moment constraint must amplify
> `Σ_{c≠c'}|A_c ∩ A_{c'}|`'s lower bound by ≥ 32×. `TRIPLE.MOMENT.SPLIT`
> already refutes the third moment (`Triple.spread_triple_ge`), so the PSD
> family is the only door left.

**[KILL] Ray-Chaudhuri–Wilson / Frankl–Wilson.** Overlaps take
`s = m̄/E = 63` values, and `RW` gives `|𝓕| ≤ C(n,63) = 2^{974.6}` — vacuous,
and it *worsens* as `E` shrinks. Modular FW needs `|M| mod p ∉ L`; here
`t ≡ 0 (E)` forces `|M ∩ M′| ≡ |M| (mod 2)`, so the hypothesis fails at every
prime. Both are dead; do not retry.

**DONE, in Lean: `Proxigap/Domain/QuantizedMoment.lean`** (zero `sorry`, standard
axioms). `Smooth.card_le_of_quantizedOverlap` is `L·(m²/n − (m−E)) ≤ E` from
`Smooth.QuantizedOverlap`; deliverable 1 turned out to exist already as
`Proxigap.johnson_card_bound` (Cassuto–Bruck), so the file transports it into the
`agreementSet` vocabulary rather than reproving it. The numeric layer is
machine-checked: `prize_threshold` (`= 262128`), `prize_quantized_vacuous`,
`prize_deficit_from_params` (`= 16383/512`), `prize_deficit_eq` (`= 32 − 1/512`).
And the file proves **more than the single instance**: `threshold_closed_form`
gives the threshold as `n/4 − q²/n`, and `quantized_vacuous_of_small_gain` shows
the route is vacuous for **every** gain `q ≤ 8192` with any quantum `E ≤ 2q`
(which `Smooth.d0_le_two_mul` guarantees) — i.e. at every radius the budget can
reach, not just at `q = 4096`. Non-vacuity would need `q ≈ (√5−2)n/2 ≈ 0.118n`,
fifteen times past the budget's ceiling and far above capacity.

### C4 — "No glass" = "no RSB cascade" = the multi-level collapse **[THM in class]**

The physics reading, with the mechanisms named on both sides. Coarse-grain by
the block map `ψ_E : μ_n → μ_{n/E}` (syndrome-side twin of `Descent.powDescend`;
`Tower.card_fibre_powImage` is the `E`-to-1 statement). Then:

* **below block resolution** the family is *rigid* — the defect is unique by
  Newton, entropy exactly zero;
* **at block resolution** the family is *everything* — the crystal maps
  bijectively onto **all** `C(u−1, u/2)` subsets of the available blocks.

So the crystal is **maximally entropic in its own variable and frozen below
it**. Its overlap distribution in the block variable is the Johnson-scheme
(random) one — verified: with `E = 8192` the family ranges over `63`-subsets of
`127` blocks, mean symmetric difference `63.50` blocks, hence mean move
**half-size `31.75` blocks `= 260 080` points**, against the unconditional
maximum `m̄(n−m̄)/n = 262 128` **[NUM]** — the crystal sits *at* the random
overlap value, within 0.8%. **A glass would have to be a third thing: correlated at block
resolution, or structured below it. R5's class theorem forbids both.**

The hierarchical (replica-symmetry-breaking) construction is exactly a
multi-level divisor tower `E₁ ∣ E₂ ∣ … ∣ E_j`, and R5's **multi-level
collapse** shows every such tower is equivalent to the single level
`E_tot = ∏E_i`. Hence:

> **No-glass, stated structurally: define the 2-adic depth
> `ν(M,M′) := max { a : M △ M′ is a union of μ_{2^a}-cosets }`. C1 forces
> `ν ≥ log₂ d0 q` for every pair, and the multi-level collapse forces `ν` to be
> *constant* on a fibre. A `j`-step hierarchy would need `ν` to take `j` values.
> The 2-adic tower admits hierarchies; the syndrome constraint collapses them
> to one step.** Equivalently: the landscape is 1-RSB with a single overlap
> value — a crystal — and never a cascade.

### C5 — "Proving a transition is not possible": coincident spinodals **[NUM]**

The liquid and the crystal die at the *same* `q`:

* liquid spinodal: `log₂ E_f|Λ| = log₂C(n, 2^19−q) − 256q` crosses `2^128` at
  `q = 4095.28` and crosses **1** at `q = 4095.8` (`+199.53 → −56.49`);
* crystal spinodal: `C(u−1,u/2) > 2^128` needs `u ≥ 133`, i.e. `E ≤ 7884`,
  and 2-power quantization rounds `E` down from 7884 to **4096**, giving
  `q ≤ 4095`;
* and `q = 4096` is one grid step below the q-ary capacity (grid 520192).

**Three spinodals, one point.** There is no third phase available to take over,
which is exactly "the transition is not possible" — and it is why
`δ*_C = 520192/2^20` is the answer rather than something else.

And the coincidence has a cause worth quoting: **2-power quantization is what
saves the prize's parameters.** Unquantized, `u_min = 133` and the usable
`E` would be 7884, giving `q = 7883` and
`δ*_C < 0.49248219` — **3787 grid steps below capacity**. `n = 2^20` has no
divisor in `[7884, 8192)`; 8192 overshoots by 3.76%. So on a smooth-ish domain
with a divisor in that window — not a 2-power domain — the *already
machine-checked* `Tower.isDeltaStarGrid_lt_coset_of_eq` would close the window
from above. The FFT-friendliness of the domain is the thing protecting the
open window. **[NUM]**

### A — Diagonals

**A1 (the one that survives, and it is structural) [THM, trivial-but-unifying].**
`μ_n` is a group, so every `μ_n`-invariant kernel on `μ_n × μ_n` is a class
function of `x/y` — the diagonal quotient — with eigenbasis the characters
`x ↦ x^j`. Under that transform `Smooth.psum M r = Σ_{x∈M}x^r = \widehat{1_M}(r)`:
**power sums *are* the Fourier coefficients, and the syndrome `Rigidity.Ew q M`
is precisely the low-frequency band of `1_M`.** So `Vanishing.lean` and the
Terwilliger/PSD frame are one object seen on the diagonal quotient, and
`Vanishing.psum_block_eq_zero` is "blocks are supported on the frequency
sublattice `E·ℤ`".

The sharp consequence, and it is new: `Embedding.gram_psd` lives over `ℚ`, so a
character twist `⟨v,w⟩_χ = Σ_{i,a} χ(i)v(i,a)w(i,a)` is `ℚ`-valued only for a
**real** character of `μ_{2^v}` — and there is exactly one nontrivial such:
`χ(x) = x^{n/2} ∈ {±1}` (`Tower.g_pow_half`: `g^{n/2} = −1`). That character is
the **fold**. Twisting is not PSD (χ is signed), but it *splits*:
`⟨,⟩ = ⟨,⟩_even + ⟨,⟩_odd` with both halves PSD, and iterating gives one PSD
block per `μ_{2^a}`-coset.

> **So the only arithmetic that can enter the PSD frame over `ℚ` is the 2-adic
> tower, i.e. R1.** The naive use — one PSD constraint per block, termwise — is
> **[KILL]ed** by `GEOMETRY.NOT.PROVER.SIDE` (53 298 cases, 0 failures, strictly
> worse). The *unkilled* variant is the weighted sum `Σ_j λ_j ·
> (block-`j` PSD constraint)`, i.e. an LP over `blockCount d` weights —
> `Delsarte.lean` territory, finite and computable at small `n`. Lean target:
> `0 ≤ ∑ c c' ∈ Λ, u c * u c' * ((D.agreementSet f c ∩ D.agreementSet f c' ∩ D.block d j).card : ℚ)`
> as a `block`-localized `Embedding.gram_psd`, then the LP over `(λ_j)`.
> This is R6's concrete instantiation, and C3 tells it what to beat: 32×.

**A2 [PLAUS, rank 2].** The line `{f₁+γf₂}` as the diagonal of the
two-received-word problem, with the incidence variety `{(γ,c) : c ∈ Λ(f₁+γf₂)}`
as the object: correct, but it is R3/R4 restated —
`LineDecoding.persAgr`/`sporAgr` already decompose it. Keep as vocabulary, not
as a new route.

**A3 [KILL].** Diagonalization across tower levels (an adversary building one
`f` that defeats every level) is **vacuous by the descent**: levels are nested,
not independent — `Descent.listSize_le_powDescend` says a level-`v` violation
*is* a level-20 violation, and the base case is capped by packing (`n′ ≥ 256`).
There is nothing to diagonalize against.

### B — Triangle inequality

**B1 — a correction to the framing [THM].** The triangle inequality is *not*
the binding constraint. `Embedding.sq_dist_emb` embeds Hamming isometrically in
Euclidean space, so the configuration `(f; c₁,…,c_L)` is a Euclidean point set
and the operative constraint is **PSD-ness of the Gram**
(`Embedding.gram_psd`); the triangle inequality is only its 2×2 minors.
`JOHNSON.THREE.CONSTRAINTS` is therefore best read as: *Johnson is exactly the
PSD relaxation evaluated at the single test vector `u ≡ 1`*
(`Embedding.gram_psd_ones`), and nothing "evades" the triangle inequality —
the unexploited freedom is the other `u`'s (Rankin/Delsarte), which is A1/R6.
The genuinely non-metric results — `Occupancy.card_le_of_separated`,
`Thin.card_le_of_thin`, `Depth.ThinI` — go past Johnson because they use the
*linear-algebraic* structure of the code, not a better metric axiom. That is
the real dichotomy on the board: **metric/PSD ⟹ Johnson; linear algebra ⟹ past
Johnson under hypotheses that cannot be removed** (`CONCENTRATION.GHOST.WITNESS`,
`DEPTH.DIMENSION.SHARP`).

**B2 — ultrametricity, inverted [THM in class].** The guess was that crystal
overlaps are ultrametric. **They are not, and the inversion is the point.** In
the block variable the crystal ranges over *all* `j`-subsets, so its overlaps
are the Johnson-scheme ones — take `T₁={1,2}, T₂={1,3}, T₃={3,4}`: overlaps
`1,0,1`, the two smallest unequal. That is the *replica-symmetric* (liquid)
overlap structure. **Ultrametricity is the signature of a glass, not of a
crystal**, and C4 is exactly the statement that the only variable in which the
family is hierarchical — the 2-adic depth `ν` — is *constant*. So the
falsifiable structural dichotomy the seed asked for exists, with the sign
flipped:

> **A glass ⟺ a fibre on which the depth `ν(·,·)` takes ≥ 2 values ⟺ a family
> whose moves live at two different divisor scales.** C1 (char 0) and R5's
> multi-level collapse both forbid it; O1 mod `p` is the only opening, and C2
> prices it at −910 466 bits in the region where it would be cheapest.

**B3 — the per-level distance inequality [PLAUS, feeds R1].** The honest
recast of the fold bookkeeping `agr_top ≤ n/2 + |Both|` is a per-level distance
inequality
`relDist f c ≥ ½·(relDist f_even c_even + relDist f_odd c_odd) − |Both|/n`,
i.e. **folding can only decrease relative distance, and the defect is exactly
the correlated-agreement term** — which is `FOLDING.NOT.INTERLEAVING`'s
mechanism restated on the metric side: folding *coarsens* the metric, and at
`m = 2, γ = −1` the fold is position-wise the even/odd interleave, the
degenerate case where the coarsening is invisible and MCA is what compensates
along the tower. So R1's coupling term is not an artifact of the recursion; it
is the exact amount by which the fold's metric coarsening must be paid back.
Lean target (R1's `Fold.lean`, already in flight): state the inequality as
`ℚ`-valued `relDist` at each level and check whether the level-wise chain is
*sub-additive* (it is, by the above) versus *ultrametric* (it is **not** —
ultrametricity would require `|Both|` to vanish, and
`CONCENTRATION.GHOST.WITNESS`'s spread family has `|Both|` maximal).

## Parked (user-flagged backups — recorded, deliberately not acted on)

Two ideas parked 2026-07-28 at the user's direction ("I prefer we prove, but
as backup, don't act on it now"). Logged with their immediate accounting so
whoever picks them up starts where we stopped.

**P1 — Statistical transfer of rigidity over the primes.** If worst-case
mod-`p` rigidity (the O1/O2 escape) is unprovable, transfer the defect to a
statistical statement: make the FIELD the random object. The ingredient that
makes this well-posed is already machine-checked — `Crystal.lean`'s char-0
theorem guarantees that for any fixed non-crystalline pair `(A,B)` the
vanishing-sum norm `N(A,B)` is a NONZERO integer, so `(A,B)` can defeat only
primes dividing `N(A,B)`: at most `log₂|N| ≤ (n/2)·log₂(2t)` ≈ `2^19·(1 +
log₂ t)` ≈ `2^23` bad primes per configuration, unconditionally. CAVEAT,
computed at parking time: the naive union bound over configurations fails —
at `t = 8192` the configuration count `~C(n,t)² ≈ 2^{138 000}` swamps the
`≈ 2^248` prize-legal primes by ~138k bits. The honest target is therefore
NOT "few bad primes" but "for a random prize-legal prime, the annealed
per-prime pricing (§C2's −910 466 bits) holds with the syndrome count
concentrated" — a second-moment-over-fields statement. Worth attempting only
if O1 resists everything else; a statistical theorem does not win the prize
(which quantifies over ALL `|F| < 2^256`) but would isolate the obstruction
to an explicit measure-zero set of fields.

**P2 — Tensor structure and eigenconfigurations.** The fold tower IS a
tensor decomposition: `F^{μ_n} ≅ (F²)^{⊗v}` via iterated even/odd, and
`Fold.foldPair` machine-checks one contraction of it. Parking three hooks:
(i) folding = tensor contraction, so the 2-adic induction is a statement
about how list-decoding behaves under contracting one factor of `(F²)^{⊗v}`
— the tensor-code proximity literature (robustness of tensor products,
BaseFold-style protocols) speaks exactly this language and has not been
scanned against R1; (ii) the PSD frame's missing nontrivial test vectors
(the factor-32 target) live naturally in tensor powers of the character
basis — the LP over block weights is degree-1 in a hierarchy whose higher
levels are symmetric tensors (a Lasserre-style ladder for the Delsarte LP);
(iii) eigenconfigurations of symmetric tensors (Abo–Seigal–Sturmfels) as a
candidate language for the extremal/crystal configurations: subsets of `μ_n`
with prescribed power sums are moment-tensor data, and the question "which
configurations are extremal for the list bound" may have the same structure
as "which configurations arise as tensor eigenconfigurations." Speculative;
no claim beyond the parking.

### The two strongest new statements

1. **2-power PTE rigidity (C1)** — over `ℤ`/`ℂ`, *every* PTE-`q` move on
   `μ_{2^v}` is a swap of unions of `d0 q`-blocks, so `d0 q ∣ t` and the move
   graph is crystalline outright. This strictly strengthens the in-repo floor
   `t ≥ q+1`, converts `PTE.IDENTITY.REGIME` from a limit statement into a
   theorem on 2-power domains, subsumes the requested disconnection gap, and
   has a three-part Lean decomposition whose only unproved ingredient is the
   mod-`p` transfer — which C2 prices at a 910 466-bit annealed margin.

2. **The factor-32 deficit (C3)** — the `κ = k−1` × quantization composition is
   vacuous by *exactly* `m(n−m)/(n·d0 q) = 16383/512 = 32 − 1/512`. That single
   number is the genericity target in its sharpest form, it is what R6 must buy,
   and the third moment is already known not to supply it. **Now machine-checked**
   (`Proxigap/Domain/QuantizedMoment.lean`), together with the stronger general
   form: the route is vacuous at *every* gain `q ≤ 8192`, so it is not a
   parameter accident but a property of the whole window.

Runners-up worth logging: the **divisor-window** statement (C5 — a divisor in
`[7884, 8192)` would close the window from above by 3787 grid steps, so 2-power
quantization is what protects the prize's parameters), and the **unique real
character** statement (A1 — over `ℚ` the fold is the *only* arithmetic that can
enter the PSD frame, which fuses R6 into R1).

## R7 — the étale/Galois frame

Built 2026-07-28 on request. **Sourcing note, up front:** the two Wikipedia pages
fetched (Étale cohomology, Galois cohomology) contain *none* of the technical
statements this section needs — no ULA, no base change, no Weil II, no Kummer
sequence detail. Everything below is from standard theory as I hold it, and is
marked accordingly; **nothing here is a verified citation** and no claim in this
section should be promoted past `PLAUS` without a real source check. The
arithmetic, by contrast, is computed and exact.

### R7.1 The fold is a Kummer cover — identification true, ULA hope dead

`x ↦ x²` on `𝔾_m` is the Kummer isogeny `[2]`, a finite étale `μ₂`-torsor
wherever `2` is invertible; our `ψ₂ : μ_n → μ_{n/2}` is its restriction to
torsion. The even/odd split `P = P_e(X²) + X·P_o(X²)` **is** the decomposition of
`π_*𝒪` into the two `μ₂`-eigenspaces (trivial and sign characters), and
`Fold.foldPair` is that decomposition on words. `foldPair_injective` /
`foldPair_bijOn` are Galois descent: `π_*` is exact (π finite) and
`QCoh(μ_{n/2})^{μ₂} ≃ QCoh(μ_n)`, the descent datum being exactly the pair.
`FoldCoupling` asks whether one *non-equivariant* projection
`foldE + γ·foldO` retains the pair — i.e. whether the descent datum is free.
**[THM-shape]** — but note it adds no theorem: `Fold.lean` already proves all of
it, in elementary form.

**The `smooth ⟹ ULA` hope is empty here. [WALL-CONFIRMED]** `ψ₂` is finite
étale, hence smooth of relative dimension `0`, hence ULA *trivially*: there are
no vanishing cycles to control because there is no ramification and no positive
-dimensional fibre. ULA/nearby-cycle technology only bites on families with
degeneration, and the fold has none. Where a base-change statement *could* bite
is the family of agreement varieties over the received-word space — that is
R7.4, and it is where the arithmetic kills it.

### R7.2 The √-wall IS purity, and the three costumes are literally one map

`ANTIPODAL.EXCESS.AT.CHANCE` measured the fold at chance: agreement fraction
`a = 1−δ` upstairs gives `a²` downstairs (both fibre points must agree
independently), to 1–3 % at every scale. Computed here, exactly:

```text
        δ_fold(δ) = 1 − (1−δ)²        and        J(δ_fold) = 1 − √(1−δ_fold) = δ ,
```

**identically in δ** (verified to machine precision at δ = 0.1, Johnson, 0.4,
δ*_C). So:

> **The fold's chance law and [GCXK25]'s Johnson transform are inverse maps. The
> Johnson radius `1−√ρ`, GCXK25's radius loss `1−√(1−δ)`, the fold's per-level
> loss, and the fibre-object product bound's measured slack are ONE map in four
> costumes — the square root.** And the fixed structural point is exact:
> `δ = 1−√ρ = 0.2928932 ↦ δ_fold = 0.5 = 1−ρ`. **Folding a word at the Johnson
> radius lands it exactly at the Singleton radius one level down**, which is why
> no fold-based induction can start above Johnson.

Étale reading **[PLAUS, explanatory]**: Deligne (Weil II) gives weights
`≤ w+i` on `H^i_c`, i.e. *exactly* square-root cancellation for a character sum
in `N` variables (`≤ B·q^{N−1/2}`), and no better without extra input. Every
route we have run is a second-moment / trace-of-Frobenius argument, so purity is
the honest ceiling for all of them simultaneously. **Beating it needs exact
weights, not bounds** — the assertion that the relevant Frobenius eigenvalues are
*below* the pure weight, which is a monodromy statement. Our measurements say the
opposite: `ANTIPODAL.EXCESS.AT.CHANCE` (1–3 % of chance) and the notes track's
`P/√s` complex-Gaussian with kurtosis 0 both say the monodromy is **maximal**,
i.e. the weights are maximal. **[WALL-CONFIRMED, third independent
confirmation]** — and note this is not a new frame: the repo's parallel
monodromy programme (`STATE.md` §4–5, "structured code = random code = maximal
monodromy", the Katz program) *is* the étale frame, already instantiated, with
its own open conjecture (V).

### R7.3 What grid 520192 would be, cohomologically — the localization, and its kill

The naive localization fails, and the reason is worth stating. At our radius
`(1−δ)n = 528384 > k = 524288`, each agreement set `S` pins a *unique* codeword,
so `Λ(C,δ,f)` is the `F`-point set of a **zero-dimensional** scheme. Étale
cohomology of a 0-dimensional scheme is its function algebra: `H^0` = the points,
`H^i = 0` for `i > 0`. **There is no cancellation, no purity, no monodromy to
exploit: `Σ_i b_i` IS the list size.** Any "cohomological bound on `|Λ|`" is
therefore circular. **[VOCAB-ONLY / KILLED]**

The corrected localization, which is real: fibre over the received-word space.
`𝒱 → 𝔸^n`, fibre `Λ(C, δ, f)`. Constructibility of higher direct images makes
`f ↦ |Λ_f|` a **constructible function** — finitely many values on a
constructible stratification — and generic base change makes the value on the
dense open stratum the annealed one (`−56.5` bits at `q = 4096`, R5's table).

> **The genericity target is then exactly: no stratum of that stratification
> carries a fibre above `2^128`.** Grid 520192 is the largest `j` for which that
> holds. The invariant is the **number and complexity of the strata** — a Betti
> sum, not a weight. **[THM-shape, and this is the honest translation of R2's
> equivariant genericity into the étale frame.]** R7.4 prices it.

### R7.4 O1 via constructibility — same wall, and now a third exponent

Katz, *Sums of Betti numbers in arbitrary characteristic*: for `V ⊆ 𝔸^N` cut by
`r` equations of degree `≤ D`, `Σ_i b_i(V) ≤ 3·2^r·(2 + rD)^{N+1}`. The PTE
scheme at the live parameters (`t = 8192`, `q = 4096`) has `N = 2t = 16384`
variables, `r = q = 4096` equations, degrees `1..q`:

```text
        log₂ Σ b_i  ≤  r + (N+1)·log₂(2 + rD)  =  4096 + 16385·24  =  397 336 bits.
```

Against `log₂|𝔽| = 256`, over by **397 080 bits**; against P1's union-bound
accounting (`2·log₂C(2^20,8192) = 138 217` config bits `+ 22.81` bits of primes
per config `= 138 240`, versus `2^248` prize-legal primes, **deficit 137 992
bits**), the cohomological route is **2.87× worse**. Effective generic base
change goes through resultant heights of the same exponential shape, so it does
not improve P1. **[WALL-CONFIRMED — a third independent measurement of the same
wall, and the first to over-shoot it.]**

**The equivariance escape does not exist here. [KILLED, computed]** The scheme is
`S_t × S_t × μ_n`-symmetric, but `𝔸^t/S_t ≅ 𝔸^t` (elementary symmetric
coordinates) — the symmetric-group quotient saves **zero** dimensions — and the
`μ_n` rotation saves one out of 16384, worth **24 bits** of the 397 336. Nothing
survives. The deeper reason is R7.3's: the honest object is
`F = 1_A − 1_B ∈ {−1,0,1}^n`, a finite set, and finite sets have no cohomology.

### R7.5 Frobenius is trivial on our domain — and this is exactly why O1 is open

`μ_n ⊂ 𝔽^×` requires `n ∣ |𝔽| − 1`, so every point of `μ_n` is `𝔽`-rational and
Frobenius `x ↦ x^{p}` acts on `μ_n` as multiplication by `p mod n = 1` on
exponents: **Frobenius fixes `μ_n` pointwise, and `Gal(𝔽̄/𝔽)` acts trivially.**
This is structural, not accidental — it is forced by the existence of the domain.
Consequences, both sharp:

* **R2's "equivariant genericity" cannot be a Galois-representation statement.**
  There is no nontrivial Galois action on the domain to be equivariant for. The
  symmetry that *is* present is the geometric `ℤ/n` rotation (the group law),
  which is what every theorem in this directory already uses.
  **[WALL-CONFIRMED / VOCAB-ONLY]**
* **It explains the char-0 / char-`p` gap in O1 in one line. [THM-shape, the
  best entry in this section.]** `Crystal.lean`'s rigidity proof *is* Galois
  descent: a `{−1,0,1}` polynomial vanishing at `ζ^r` must be divisible by the
  **minimal polynomial** of `ζ^r`, because the Galois conjugates are also roots —
  and `Gal(ℚ(ζ_n)/ℚ) = (ℤ/n)^×` acts faithfully. Mod `p` that group collapses to
  `1`; there are no conjugates; **there is nothing to descend along.** So the
  failure of transfer is not a quantitative shortfall to be improved (the norm
  bound `p > 2^{7 340 032}`) but the collapse of the mechanism itself. Any proof
  of O1 mod `p` must use something other than Galois orbits.

That last point retires a whole family of hopes and should be recorded as such:
**the char-0 proof will never transfer by sharpening constants.**

### R7.6 Exact functors and the derived vocabulary — ruthlessly, one true instance

`powDescend` (precomposition with a finite flat surjection), `foldPair` (`π_*`
into eigenspaces), `interleave` (direct sum) are all exact functors of
`𝔽`-modules, and they do compose into a category of list problems. **But
exactness is about kernels and cokernels, and list size is an `ℓ^∞` counting
invariant, not a homological one.** No exact sequence computes a maximum. So the
category exists and is inert. **[VOCAB-ONLY]**

The one instance with content: the fold tower **is** a filtration of `𝔽^{μ_n}` by
the `μ_{2^j}`-invariant subspaces, and its associated graded **is** the character
decomposition — which is precisely the Seeds §A1 identification
`Smooth.psum M r = \widehat{1_M}(r)` and `Vanishing.psum_block_eq_zero`
("blocks are supported on the frequency sublattice `E·ℤ`"). True, already
formalized, and adds no new statement. **[THM-shape but already in the repo.]**

### R7.7 "Prove the challenge by using the challenge", in this frame

It means **Galois descent along the code's own Kummer tower**: R1's induction is
descent along `μ_n → μ_{n/2} → … → μ_1`, with the descent datum at each step the
correlated pair `(foldE f, foldO f)` — so "list at level `v` from list at level
`v−1` plus MCA at level `v−1`" is literally "an étale-local statement plus
descent data glues". `FoldCoupling.foldGamma_eq_linePoint` and
`listBoundHoldsFor_of_foldCoupling` are that gluing, machine-checked.

And the frame tells us the price: forgetting the descent datum costs exactly the
`μ₂`-coinvariants, and `ANTIPODAL.EXCESS.AT.CHANCE` measured that cost at
**exactly chance** — the square root that purity predicts. So the answer to
"can the challenge prove itself?" is: **yes structurally, no quantitatively** —
the descent closes the induction (proved), and the descent datum is not free
(measured, at the purity bound).

### Scan targets and status

* **[SCAN]** Katz, *Sums of Betti numbers in arbitrary characteristic* — confirm
  the constant `3·2^r·(2+rD)^{N+1}`; the 397 336-bit figure moves only by a
  constant factor under any variant, so the verdict is robust.
* **[SCAN]** Effective generic base change / bad-prime bounds for a family over
  `Spec ℤ[ζ_n]`: is there any bound not exponential in the number of variables?
  If yes it is the only thing in this section that could move P1's 137 992 bits.
  Expected: no.
* **[SCAN, low priority]** Whether GG25's random-domain argument is secretly a
  monodromy/equidistribution statement — this would connect R3's scan target to
  R7.2's maximal-monodromy verdict.
* **[NO LEAN]** Nothing in R7 is Lean-ready. The one statement that would be —
  R7.5's Galois explanation — is a statement *about* `Crystal.lean`'s proof, not
  a new theorem.

**Net verdict for R7.** The étale/Galois frame is *explanatory, not
productive*: it correctly predicts the √-wall (R7.2), correctly predicts the
measured chance behaviour, correctly locates why O1's char-0 proof cannot
transfer (R7.5, the one genuinely new insight), and its two candidate
productive mechanisms — ULA (R7.1) and Betti/constructibility (R7.4) — are dead,
the first for lack of ramification, the second by 397 080 bits. It should be read
as a *fourth independent confirmation* that the wall sits where three
measurements already put it, plus one sharp new negative about mechanism
transfer.

## P2 activated — the tensor composition

User-activated backup track, conditional on composing with the live board.
Corpus tag `BACKUP.TENSOR.EIGENCONFIG`. It composes with **R6**, now the primary
surviving bound-side route. Three work items, developed at design level only;
status tags as in the seeds section (**[THM]** proved here or in-repo · **[NUM]**
verified arithmetic · **[PLAUS]** argued · **[SPEC]** vocabulary · **[KILL]**
killed on contact).

Headline: **P2's Lasserre reading is dead, in both of its two possible senses,
and the tensor-robustness reading is the √-wall by construction.** The one piece
that survives is a re-reading of the crystal as a spectral object, which is not
new mathematics but does hand R6 its extreme ray by name.

### P2.1 — The Lasserre ladder for the list problem **[KILL]**

"Level 2" is ambiguous here, and the two readings die for different reasons.
Both must be killed, because the repo's level 1 (`Embedding.gram_psd` tested at
`u ≡ 1`, which *is* Johnson) sits in the first reading while the coordinator's
description — "moment matrix indexed by pairs, entries from triple/quadruple
statistics" — is the second.

**Reading (i): the geometric hierarchy — the tensor square of the Gram matrix.**
Level 1 is the `L × L` matrix `G_{cc'} = d(f,c) + d(f,c') − d(c,c') = ⟨v_c, v_{c'}⟩`
with `v_c = emb c − emb f`. Its level 2 is the Gram matrix of the pair tensors
`v_c ⊗ v_{c'}`, with entries `G_{c c''} · G_{c' c'''}` — i.e. exactly `G ⊗ G`.
For any test matrix `U`, writing `G = B²`,

```text
        vec(U)ᵀ (G ⊗ G) vec(U)  =  tr(Uᵀ G U G)  =  ‖B U B‖_F²  ≥ 0 ,
```

so **`G ⊗ G ⪰ 0` is a consequence of `G ⪰ 0`, not a strengthening.** Every higher
tensor power is likewise implied. The geometric ladder is empty at *every* level,
not merely at level 2 — and this was already visible in `Embedding.lean`, whose
Schoenberg content is that the configuration embeds in Euclidean space *always*.
An always-satisfiable constraint has no levels. The only content ever available
in that frame is the choice of test vector, and `Embedding.lean` already records
(on paper) that among **nonnegative** `u` the all-ones vector is optimal by
Cauchy–Schwarz. So reading (i) contributes nothing and is not a Lean target: the
theorem `G ⊗ G ⪰ 0` is provable in five lines and is worthless.

**Reading (ii): the Lasserre hierarchy on the selection variables.** Variables
`y_c ∈ {0,1}` selecting codewords; level-`t` moment matrix indexed by subsets of
size `≤ t`, entries `Ẽ[y_S y_T] = λ_{|S ∪ T|}` (using `y² = y`). Level 1 —
indices `∅` and singletons — is precisely the **second moment method**, which is
`Coupling.sum_covMult_sq_le` and again Johnson. Level 2 indexes pairs, and its
entries are the triple and quadruple statistics `λ₃, λ₄`. This is the object the
assignment names.

*(a) Closed form at the extremal simplex.* The simplex is `S_L`-invariant, so the
moment matrix is determined by `(1, λ₁, λ₂, λ₃, λ₄)` and block-diagonalizes under
`S_M` into the three two-row isotypic components:

| partition | dimension | where it appears | block |
|---|---|---|---|
| `(M)` | `1` | `∅`, singletons, pairs | `3 × 3` |
| `(M−1,1)` | `M − 1` | singletons, pairs | `2 × 2` |
| `(M−2,2)` | `M(M−3)/2` | pairs only | `1 × 1` |

The `3 × 3` and `2 × 2` blocks are the level-1 data re-expressed. The genuinely
new constraint is the last block, whose Johnson-scheme eigenvalue is the second
finite difference of the pair-pair entries `(a₂, a₁, a₀) = (λ₂, λ₃, λ₄)`:

```text
        E_{(M−2,2)}  =  a₂ − 2a₁ + a₀  =  λ₂ − 2λ₃ + λ₄
                     =  Ẽ[ y_i y_j (1 − y_k)(1 − y_l) ]  ≥  0 ,
```

for distinct `i,j,k,l`. *(b) Verdict: it contains no code parameter.* Neither
`n`, nor `k`, nor `κ`, nor `δ` appears. It is a positivity statement about the
selection pseudo-distribution alone. The code geometry enters the relaxation only
through the **linear** moment identities `Σ_x N(x)^j = Σ_{c₁…c_j} |A_{c₁} ∩ ⋯ ∩ A_{c_j}|`,
and those are constraints on `λ_j`, not on the new block. So the new block can
always be satisfied with slack by an exchangeable distribution, and **level 2
imposes nothing that level 1 does not.** The same argument applies verbatim at
every higher level: the new isotypic blocks are always code-free.

There is a second, blunter reason, worth recording because it applies to any
hierarchy: **Lasserre relaxations are exact on realizable configurations.**
`Extremal.lean` proves the adversary sits at the balanced configuration
(covering multiplicity pinned to `{q, q+1}`, `sum_sq_add_eq_iff`). If that
configuration is realizable above Johnson, its integral moment matrix is a
genuine Gram matrix, hence feasible at every level, and no level can refute it.
Asking the hierarchy to kill the extremal simplex is asking it to refute a point
that satisfies every symmetric inequality with equality — the perfectly balanced
configuration makes **every** power-mean inequality `Σ_x N^j ≥ (Σ_x N)^j / n^{j−1}`
an equality simultaneously. This is the same failure mode `Triple.lean` named
"order by disorder", now seen to be structural rather than accidental.

**The distinction from the third moment, stated precisely so
`NOGLASS.DEFICIT.THIRTYTWO` is not over-read.** `Triple.spread_triple_ge`
refutes *one linear functional* of the level-2 data — the all-ones contraction
`Σ_x N³` — by exhibiting configurations where the triple-intersection parameter
`t` reaches `κ`. It does **not**, by itself, refute the level-2 PSD constraint,
which is an `M(M−3)/2`-dimensional family of which the third moment is a single
member. "Third moment refuted" and "level-2 PSD refuted" are different claims and
the ledger should keep them apart. What the analysis above adds is that the
*other* members of that family are code-free, so the level-2 PSD constraint is
refuted for a **different and stronger reason** than the third moment was: not
"the contraction is saturated" but "the remaining constraints do not mention the
code".

**The moment ladder is capped at every order by the same witness [PLAUS → Lean
target].** `spread_triple_ge`'s witness is the line family `c_i = f + β_i·(1 − Q)`,
whose pairwise *and* triple agreement sets all contain the collapse locus
`{x : Q(x) = 1} = μ_j`. That containment is insensitive to how many codewords are
intersected: for **every** `j`, the `j`-wise intersection of the line family
contains `μ_j`, so `τ_j ≥ K`. The `j`-th moment then bites only for
`δ < 1 − τ_j^{1/j} ≤ 1 − K^{1/j}`, and at `ρ = 1/2` **[NUM]**:

```text
        j = 2      δ < 0.29289      Johnson
        j = 3      δ < 0.20630
        j = 4      δ < 0.15910
        j = 5      δ < 0.12945
        j = 6      δ < 0.10910
```

— monotonically **worse**. Every rung of the moment ladder is strictly weaker
than Johnson against the line witness. The one live Lean target from P2.1 is the
generalization of `spread_triple_ge` from `j = 3` to all `j`
(`spread_moment_ge`), which would make "the ladder is capped" a theorem rather
than an extrapolation; it should be a short induction over the same polynomial
witness.

*(c) Amplification accounting.* `NOGLASS.DEFICIT.THIRTYTWO` names the target: the
overlap lower bound must be amplified by

```text
        m(n−m)/(n·E)  =  262128 / 8192  =  31.998046875        [NUM, re-verified]
```

Level 2 delivers a factor of **1** — no improvement at any rung, by the table
above. The deficit is unchanged. **P2's Lasserre reading does not approach the
target and is killed.**

### P2.2 — Tensor robustness vs the √-wall **[KILL]**

The fold makes `F^{μ_n} ≅ (F²)^{⊗v}`, and `Fold.foldPair_bijOn` machine-checks
the one-step form: folded RS *is* the 2-interleaving of the half-code, exactly,
via the position-wise isomorphism. So the transport of tensor-code results is
available. Three reasons it yields nothing here, in increasing order of finality.

**1. Wrong side of the ledger.** Robustness theorems are *distance*-side: a word
whose rows and columns are close to the base codes is close to the tensor code,
with a robustness constant `α`, `dist(w, C⊗C) ≤ α⁻¹·(avg row dist + avg col dist)`.
They bound a distance, never a list size. The grand challenge is a **counting**
statement, `|Λ(C,δ)| ≤ ε*·|𝔽|`. There is no counting content to transport; the
session's measured chance-level fold law `(1 − δ_f) = (1 − δ)²` is the list-side
analogue and was obtained here, not from that literature.

**2. Constant-factor loss is fatal at our sharpness.** Inverting the fold law
means `δ = 1 − √(1 − δ_f)` — the √ is intrinsic, and any robustness constant
enters *inside* the root, where it is amplified. Our margins are a factor of
`31.998` (P2.1) and, on the radius, the few percent between Johnson `0.29289` and
capacity `0.5` at `ρ = 1/2`. A robustness parameter bounded away from `1` — and
in every construction I can recall it is — destroys the statement before it
starts.

**3. The decisive one: at `m = 2` the tensor structure is interleaving, and
interleaving is provably free.** `FOLDING.NOT.INTERLEAVING` plus
`Fold.foldPair_bijOn` say the 2-adic tensor factors of `μ_n` are interleavings up
to position-wise isomorphism, and `Interleave.lean` proves interleaving is
**loss-free** for the list problem in the small-list regime — the `m` may be
deleted from the challenge. So the tensor decomposition that robustness would
exploit is a decomposition into a structure the repo has already proved carries
zero list information. Robustness cannot extract content from an inert object.

And the sharpest way to see that this is the √-wall *by construction* rather than
by coincidence: **FRI's own soundness analysis is tensor robustness transported
to the μ_n fold.** That is what FRI is. Its analysis stalls at `1 − √ρ`
(proximity gaps), which is the √-wall. The literature does not have to be fetched
to know what transporting it gives — the transported result is already the
deployed protocol's soundness bound, and it is exactly where the wall is.

*Scan targets, flagged from memory and NOT verified — do not cite without
fetching:* Ben-Sasson–Sudan (robust LTCs and products of codes, ~2006);
Dinur–Sudan–Wigderson and Valiant (robustness **fails** for general tensor
products); Coppersmith–Rudra; Ben-Sasson–Viderman; Meir (combinatorial LTCs);
Polishchuk–Spielman (bivariate low-degree test — closest classical analogue to RS
tensor robustness); Kalachev–Panteleev and Dinur–Evra–Livne–Lubotzky–Mozes
(robust tensor products in good qLDPC); the agreement-testing line
(Dinur–Kaufman, Dinur–Livni Navon). The one worth a fetch if anyone insists is
Polishchuk–Spielman, because it is the only one whose base code is RS; the
prediction is that it reproduces `1 − √ρ`.

### P2.3 — Eigenconfigurations **[THM for the crystal, SPEC for the rest]**

The speculative third item resolves better than expected on one side and not at
all on the other. **The coset crystal is an eigenconfiguration in a precise,
already-proved sense.** `Vanishing.psum_block_eq_zero` says a full `μ_E`-coset
has vanishing power sums `p_r` for `E ∤ r` — the block indicators lie in the
**kernel** of the truncated syndrome map `E_q`. `Crystal.lean` proves the
converse in characteristic zero: among `{−1,0,1}`-vectors of degree `< n`, the
kernel of `E_q` is *exactly* the span of block indicators, `E = d₀(q)`. In
character language this reads as a spectral support condition — the indicator of
a `μ_E`-coset has Fourier support inside the annihilator `E·ℤ/n`, i.e. avoiding
the low-frequency window `{1,…,q}` — so:

> **The crystal is exactly the set of `{−1,0,1}` configurations spectrally
> supported off the low-frequency window.** Kernel = eigenvalue-zero eigenspace;
> `Crystal.coeff_eq_coeff_of_tilePoly_dvd` is the statement that this eigenspace
> is spanned by block indicators.

That composes directly with **R6**: the Delsarte/character LP's feasible cone is
described by the same Fourier-support data, so this identifies the crystal as the
**extreme ray R6 must beat**, by name and with a proof behind it. That is the
whole payoff of P2.3, and it is a re-reading rather than new mathematics — but it
tells R6 what its dual certificate has to be tight against.

The simplex side is **[SPEC]** and honestly so: "balanced" means `Σ_c v_c = 0`,
i.e. the all-ones vector is in the kernel of the Gram matrix, which is the
*definition* of the Rankin equality case rather than a discovery. No natural
tensor has been identified whose eigenconfigurations are the extremal lists in a
sense stronger than "kernel of the operator whose equality case defines them".
**Vocabulary only** for the tensor-eigenvector reading; the crystal statement
above is the only content, and it was already in the repo under a different name.

### What P2 leaves

```text
        P2.1 Lasserre ladder      KILL — level 2 code-free (ii), tautological (i);
                                         amplification delivered 1 vs 31.998 needed
        P2.2 tensor robustness    KILL — distance-side, constant-lossy, and the
                                         tensor factors are interleavings, proved inert
        P2.3 eigenconfigurations  one THM re-reading that names R6's extreme ray;
                                         the rest vocabulary
```

Net: P2 does **not** supply a second bound-side mechanism. R6 remains the unique
surviving one, and P2.3 sharpens its target rather than replacing it. The single
live Lean target generated here is `spread_moment_ge` — `spread_triple_ge` for
all `j` — which converts "the moment ladder is capped by the line witness at
every order" from **[PLAUS]** to **[THM]** and would close the moment reading of
the genericity question permanently.

## R2, extended — the monodromy/maximality attack (design, 2026-07-28)

Appended rather than spliced (append-only instruction); this is R2's continuation
and supersedes its "Milestone" paragraph. Everything mechanical is dead as of
`e2fe0c4`; three measurements say the domain is maximally random; the task is to
**prove** it. Designed from own knowledge + the current board; the scanner's
legacy-notes report is not folded in yet.

### R2.0 — THE HEADLINE: the challenge *is* one ST20 rung, and the budget is irrelevant

`Ladder.st20Radius L n k = (L/(L+1))·(n−k+1)/n`. At the prize parameters
(`n = 2^20`, `k = 2^19`), computed exactly:

| rung `L` | `δ_L` | largest grid `j` with `δ ≤ δ_L` |
|---|---|---|
| 1 | 0.250000477 | 262 144 |
| 2 | 0.333333969 | 349 526 |
| 126 | 0.496063938 | 520 160 |
| **127** | **0.496094696** | **520 192** |
| 128 | 0.496124977 | 520 224 |

`524289·127/128 = 520192.9921875`, so rung 127 permits **exactly** the grid points
`j ≤ 520192` — *precisely the prize's answer*. Three consequences, all exact:

1. **The grand list challenge at `ρ = 1/2` IS the single statement "ST20 rung 127
   holds for `μ_{2^20}`"**, i.e. `RS[F, μ_{2^20}, 2^19]` is `(520192/2^20, 127)`-
   list-decodable — equivalently, in Brakensiek–Gopi–Makam's language, that the
   `μ_n` evaluation configuration is **higher-order MDS of order 128**,
   `MDS(128)`. All lower rungs are implied.
2. **Rung 128 is already known FALSE**, by a machine-checked in-repo theorem:
   rung 128 would permit `j ≤ 520224`, and `Tower.isDeltaStarGrid_lt_coset_of_eq`
   puts `C(255,128) = 2^{250.67}` codewords in the ball at `j = 520193`. So the
   ladder is **exactly one rung from being settled in both directions**, and 127
   is the last conceivably-true rung.
3. **The budget `2^128` is irrelevant.** Rung 127 delivers `|Λ| ≤ 127`, a slack of
   `2^121` over the budget; and 127 is the *minimum* `L` whose radius reaches
   `520192/2^20`, so no weaker rung suffices. **The prize is a radius question,
   not a counting question** — every bit of the `2^128` budget is unused. This
   also explains R5's four-way coincidence: capacity, the first-moment crossing,
   the coset ceiling and `δ_127` are one point because the ladder's granularity
   near the top is `n/L² ≈ 32` grid steps, finer than the `4096`-step quantum
   everything else moves in.

**[THM-shape]** — statement fully pinned, Lean-stateable today (see R2.4).

### R2.1 — Adjudicating the three candidate maximality objects

**(a) The legacy `w = 2` syndrome sheaf (Katz–Tiep family) — WRONG DIRECTION.
[KILLED for the budget; retained for the ceiling.]** The notes track's object is
`P(ξ) = Σ_{a∈μ_s} ψ(ξ·(a,…,a^w))` and conjecture (V) `R_k ≤ poly(D_k+N_k)`,
controlling `Λ_max(m,w)` = the **syndrome fibre**. The dictionary
`Dictionary.card_fibre_le_listSize` runs fibre → list: the fibre is a **lower**
bound on `max_f |Λ|` (`STATE.md`: measured 4 vs 7 at `n = 16`, a 1.75× gap at tiny
`n`, asymptotically unquantified). So even a complete solution of (V) yields a
*ceiling* statement — of exactly the kind `UMIN.NOGO.COSET.CLASS` already
delivers, and the upper end is closed. **Maximal fibre monodromy cannot bound the
budget; it can only witness that the fibre is at chance.** Katz's rigidity and
classification methods, and Tiep's finite-group results, apply to *this* object
and to nothing else on the board. That is the exact gap, and it should stop the
recurring temptation to treat (V) as the prize's lemma.

**(b) The incidence variety / constructible stratification — SAME STATEMENT AS
(c), less sharply phrased.** `I_L = {(f, c_1,…,c_L) : c_i distinct, |agree(f,c_i)|
≥ a}`, target `I_{128} = ∅` at `a = n − 520192 = 528384`. Because
`a > k`, each agreement set pins its codeword, so the fibre over `f` is discrete
and the emptiness is governed by which *intersection patterns* `(|S_i ∩ S_j|)` are
realizable — a Schubert-type transversality question. That is (c). Merge them.

**(c) THE RUNG = HIGHER-ORDER MDS = SCHUBERT TRANSVERSALITY AT THE CYCLOTOMIC
POINT — the primary target. [PLAUS, and it is a research programme, not a
lemma.]** BGM: a code meets the generalized Singleton bound at list size `L` iff
its column configuration is `MDS(L+1)`, a genericity condition asserting that
certain intersections of spans have their **expected dimension**. Generic points
are `MDS(ℓ)` for all `ℓ`; random points over a field of size `poly(n)` suffice
(Brakensiek–Dhar–Gopi, Guo–Zhang, Alrabiah–Guruswami–Li). **`μ_n` is not
generic** — it is the maximally `ℤ/n`-symmetric configuration, and `KKH26` plus
our own coset family are explicit `MDS(ℓ)` failures at the next radius up.

Available technology, honestly matched:
* **MTV / Shapiro conjecture** (Mukhin–Tarasov–Varchenko): Schubert calculus with
  respect to **osculating flags at real points** is transversal, proved via the
  Bethe ansatz for the Gaudin model (simplicity of the spectrum). This is the
  *right shape* — RS list decoding is exactly Schubert w.r.t. osculating flags —
  but the theorem is for **real** points and `μ_n` is a cyclic configuration on
  the unit circle. The relevant analogue is the **cyclotomic Gaudin model**
  (Vicedo–Young), a studied but far less developed object; simplicity of spectrum
  at cyclotomic points is, to my knowledge, **not known**. **[SCAN target #1.]**
* **Katz rigidity / classification**: applies to local systems on `𝔾_m` — i.e. to
  (a), not to (c). Does not transfer.
* **Tiep**: finite-group image results, again about (a)'s monodromy groups.

**Honest hardness.** (c) is a genuine open problem in enumerative geometry, not a
gap in our bookkeeping. Its saving grace is that it is *one statement* (R2.0) with
a known-false successor, so progress is visible.

### R2.2 — Rung 2 as the concrete opening, reduced to three polynomials

At prize parameters `δ_2 = 0.333333969`, grid `j ≤ 349 526`, agreement
`a = n − 349 526 = 699 050`. Statement: **no `f` and no three distinct codewords
`c_1,c_2,c_3` each agreeing with `f` on `≥ 699 050` points of `μ_{2^20}`.**

Put `Q_{ij} := c_i − c_j` (as polynomials of degree `< k`). Then
`Q_{12} + Q_{23} + Q_{31} = 0`, and `S_i ∩ S_j ⊆ Z(Q_{ij})` with
`|S_i ∩ S_j| ≥ 2a − n = 349 524`. Hence:

> **Rung 2 ⟺ there do not exist three nonzero polynomials over `F` with
> `Q_{12} + Q_{23} + Q_{31} = 0`, each of degree `< 2^19`, each vanishing at
> `≥ 349 524` points of `μ_{2^20}`.**

Clean, elementary to state, Lean-stateable, and **genuinely open**. What is
already known to fail on it:
* **Metric/counting fails, verified here.** Inclusion–exclusion gives only
  `|A_1∩A_2∩A_3| ≤ n − 3a + 3(k−1) = 524 284`, against the free bound
  `k−1 = 524 287` — no contradiction. (Expected: `δ_2 = 0.3333 > 0.2929 =`
  Johnson.)
* **Mason–Stothers is empty**, and the repo already knew why
  (`collar_bound_and_collective_routes.md:141`): the `Q_{ij}` are squarefree on
  `μ_n`, so `rad = deg` and the `abc` inequality is vacuous.
* What is *not* yet tried: the char-0 cyclotomic machinery of `Crystal.lean` on
  the three-term relation. It does not apply verbatim (the `Q_{ij}` have arbitrary
  coefficients, not `{−1,0,1}`), but the three-term vanishing structure over
  `μ_n` is the same genre, and R7.5's verdict says any mod-`p` version must avoid
  Galois orbits.

**Recommended first move:** decide rung 2 at *small* `v` over the prize field by
structure (not brute force), using `Descent.listSize_le_powDescend` — a rung-2
failure at any `μ_{2^{v'}}` lifts to `v = 20` within one field. Packing says no
rung-2 failure can exist below `n' ≈ 2^7`, so the search starts at `n' = 128`.

### R2.3 — The leftover-hash twist: **DEAD**, and instructively so

`gamma_unique_of_foldGamma_eq` does prove `{foldGamma γ}_{γ∈𝔽}` is a **universal
hash family** (collision probability `≤ 1/|𝔽|` per pair). But:

1. **The source has no min-entropy.** `f` is adversarial and *fixed*; LHL needs a
   high-min-entropy source. Min-entropy `0` ⟹ no conclusion. **Fatal on its own.**
2. **The output is a line, not a compression of a source.** `{foldGamma γ f : γ}`
   has support `|𝔽| = q` inside `𝔽^{μ_{n/2}}` of size `q^{n/2}`; statistical
   distance from uniform is `1 − q^{1−n/2}`, i.e. essentially `1`. There is no
   regime in which a folded instance is statistically close to a random instance.
3. **Universality's only usable content here is pairwise injectivity**, which is
   exactly the `O(L²)/|𝔽|` term already in `FoldCoupling` (`card_badGamma_le`'s
   typed target). Nothing new.
4. **The irony worth recording:** the conclusion LHL *would* have wanted —
   "folded instances behave like random instances" — has already been **measured
   TRUE** (`ANTIPODAL.EXCESS.AT.CHANCE`, 1–3 % of the hypergeometric baseline).
   And that is precisely what kills the route: chance behaviour *is* the `√`-law
   `1 − δ_f = (1−δ)²`, so granting the hypothesis yields the dead coupling. The
   coordinator's own warning is exactly right, and the collapse is complete.

**Verdict: DEAD.** Do not retry. It fails on quantifiers (fixed `f`), on the
metric (a line is not near-uniform), and — even granted — on the arithmetic.

### R2.4 — Function-field degree bookkeeping: VOCAB-ONLY, now with the reason

`[F(T) : F(T^2)] = 2`, the tower `F(T) ⊃ F(T^2) ⊃ … ⊃ F(T^{2^v})` has total
degree `n`, and the degree **is** the metric factor 2 — but that identification is
literally `Tower.card_fibre_powImage` ("fibres have `d` points"), already proved
and already generalized to every `d` by `Descent.powDescend`. Riemann–Hurwitz
settles the rest: all fields here are rational (`g = 0`), so
`−2 = 2·(−2) + Σ(e_P − 1)` forces the ramification divisor to have degree `2` —
**supported exactly at `T = 0` and `T = ∞`, both outside `μ_n`**, and tame
(`p ≠ 2`). So the cover is unramified over the domain, the different is trivial
there, and **there is no genus, no ramification and no conductor to accumulate
along the tower.** This is R7.1's "no degeneration" computed rather than asserted.
**[VOCAB-ONLY — prior confirmed.]**

### R2.5 — What to do, in order

1. **[Lean, today]** State R2.0 as a `Prop` in the repo's vocabulary and prove the
   two facts that pin it: `Ladder.st20Radius 127 (2^20) (2^19)` has floor-grid
   `520192`, and rung 128 is refuted by `Tower.isDeltaStarGrid_lt_coset_of_eq`.
   This turns "the grand challenge" into one named rung and records that the
   ladder is one rung from settled. Cheap, high documentary value.
2. **[Lean, today]** State rung 2 in its three-polynomial form (R2.2) — a clean
   `Prop` over `Polynomial F` with no analysis in it.
3. **[SCAN #1]** Cyclotomic Gaudin models (Vicedo–Young and successors): is
   simplicity of the spectrum known at `μ_n`? This is the single literature
   question that could open (c).
4. **[SCAN #2]** BGM / Brakensiek–Dhar–Gopi and Alrabiah–Guruswami–Li: does any
   of the random-evaluation-point machinery survive de-randomization to a *cyclic*
   configuration, or is there a stated obstruction? (R7.4's prediction: their
   input is deletion-closed genericity, which `μ_n` structurally lacks.)
5. **[Measurement]** Rung 2 at `n' = 128, 256` over the prize field, structurally
   (per R2.2's last paragraph). A failure lifts to `n = 2^20` by `Descent`.

**Honest summary.** R2 is now a *single named open problem* — `MDS(128)` for
`μ_{2^20}`, equivalently ST20 rung 127 — with its predecessor rungs implied, its
successor rung already refuted in-repo, and a `2^121` budget slack showing the
prize is purely a radius question. The technology that fits it (MTV/Gaudin,
higher-order MDS) is real but developed only at real points and at random points,
never at cyclotomic ones. That is the frontier, stated exactly.

### R2.6 — Integration of the scanner's legacy-program report (round 2)

The report changes one verdict, sharpens two, and settles the outreach question.
All numbers below computed here at prize parameters.

**Correction to R2.1(a): I over-killed it.** I wrote "wrong direction — the fibre
is a *lower* bound on `max_f|Λ|`, so upper bounds on `Λ_max` say nothing". The
first clause is right; the conclusion was too strong, because the report supplies
a machine-checked **upper** bound on `Λ_max` (`Proxigap/Majorization.lean`,
`Λ_max ≤ A + C(w√p + m − 1, m)`, Newton majorization + tilted Halász, standard
axioms). So (a) is not mis-oriented; it has **three** named open ingredients, and
I had mis-stated one of them as fatal:

* **A2′** — joint monodromy of the twist family `{T_j}` (the "joint Larsen
  alternative"), stalled at a Jacobi-sum restatement. **A0 is DONE by citation**
  (`G°_geom = SL₂` unconditionally for `p > 5`, KT Thm 10.1.5/Rmk 10.2.5).
* **A4** — `w`-uniformity out to `w = Θ(s)`, blocked on a `poly(w)^{O(k)}`
  blow-up that is `[NOT FOUND]`.
* **the reverse dictionary** — `max_f |Λ| ≤ G(Λ_max)` for controlled `G`.
  `Dictionary.card_fibre_le_listSize` only gives `Λ_max ≤ max_f|Λ|`; the gap is
  measured (4 vs 7 at `n = 16`) and asymptotically unquantified. Plausibly a
  stratification over the `n` possible exact-agreement values, i.e. `poly(n)`;
  **unproved, and it is the ingredient nobody has named before.**

**But the bridge does not reach, and by an exactly computable margin. [WALL-
CONFIRMED, fifth costume.]** Evaluate `Majorization` at the prize point
(`j = 520192`, so `w = q = 4096`, `m = k + q = 528384`, `√p = 2^128`):

```text
        log₂ C(w√p + m − 1, m)  ≈  64 690 829 bits ,
        annealed log₂ Λ_max      =  −56.5 bits ,
        budget                    =  128 bits .
```

The bridge overshoots the budget by **64 690 701 bits** and the truth by
**64 690 885 bits**. The reason is structural and is R7.2 again: the bound costs
`½·log₂ p = 128` bits **per agreement point**, and there are `m ≈ n/2` of them —
`m·(½log₂ p) = 67 633 152`, matching the binomial to first order. **The bridge's
loss is exactly one square root of the field per point: the `√`-wall in its fifth
costume.** So the coordinator's question — "can the Majorization bridge be
re-derived at `w = Θ(s)` with *any* loss profile compatible with the budget?" —
has a definite answer: **no; a compatible bridge must lose `O(1)` bits over
annealed, i.e. be tight in the worst case, which is the conjecture itself.** This
is a replacement, not a re-derivation.

**Rung 2 makes (a) HARDER, not easier — the difficulty gradients are opposite.
[computed, and it is a genuinely useful finding]** In fibre language the relevant
`w` is the number of prescribed syndrome coordinates, `w = q(δ) = n − k − j`,
which *decreases* with the radius:

```text
        prize radius  j = 520192  ⟹  w = 4096   = n/256 = n/log₂|𝔽|
        rung 2        j = 349526  ⟹  w = 174762 = 42.7× larger,
```

and the bridge there is worse still (89 088 813 bits). So **rung 2 is a smaller
target for the Schubert/MDS route (c) and a larger one for the monodromy route
(a)**; conversely **the prize's own radius is the *easiest* point of the whole
window for (a)** — `w = 4096` is the minimum of `w` over the open window, and it
is again the ubiquitous `n/log₂|𝔽|`. A2′ should therefore *not* be re-aimed at
rung 2. If A2′ is to be given a smaller first target, the right one is smaller
`n` at the prize radius (`Descent` lifts failures), not a smaller radius.

**Net for (a): [PLAUS, but off the critical path].** Even a complete A2′ + A4 does
not reach the prize while the bridge loses `n·log₂p/4` bits; and the reverse
dictionary is a third unproved ingredient. (a) remains the right home for the
*ceiling* (where `UMIN.NOGO.COSET.CLASS` already sits) and for the Gaussian
measurements (kurtosis `−0.08/+0.06`, `R_k/s^k → k!` within `[0.84, 1.02]` — a
sixth confirmation that the object is at chance). **(c) — `MDS(128)` for
`μ_{2^20}`, R2.0 — stays the primary.**

### R2.7 — Outreach recommendation (user-gated; this is my honest read)

**Recommend: send — but re-scoped, and with a second question added.**

* **Send A2′ as an independent question, not as "help us win the prize."**
  `notes/monodromy_w2_problem.md` is ready and A0 is already resolved by
  citation, so the ask is narrow, self-contained, and plausibly a one-email
  answer for Sawin / Katz / Kowalski–Fresán–Forey: *is there a joint Larsen
  alternative for the twist family `{T_j}`, and does the measured `p^{5/2}`
  first-cohomological-stratum scaling follow?* Framing it honestly (an
  interesting question about a hypergeometric twist family) rather than as a
  prize dependency is both accurate — the bridge gap means A2′ is **not** on the
  prize's critical path — and far likelier to get a reply.
* **Add the question that IS on the critical path**, to the same audience, whose
  expertise covers it equally: *is anything known about simplicity of the
  spectrum of the **cyclotomic** Gaudin model, equivalently transversality of
  Schubert conditions with respect to osculating flags at the `n`-th roots of
  unity — the higher-order-MDS property `MDS(ℓ)` for `μ_n`?* (R2.1(c),
  SCAN #1/#2.) That is R2.0 stated in their language, and a negative or a
  pointer would be worth more than anything else currently obtainable.
* **Do not send** the `w = Θ(s)` / A4 question yet: it is blocked on a
  literature `[NOT FOUND]` that the outreach itself would be trying to resolve,
  and it is downstream of a bridge we now know is off by 6.5×10⁷ bits.

**One-line summary of R2 after integration.** The prize reduces to one rung —
`MDS(128)` for `μ_{2^20}` — whose successor is refuted in-repo and whose
technology exists only at real and at random points; the legacy monodromy
programme is a genuine, partly-resolved research line that measures the same
chance behaviour six ways but whose only proved bridge to list sizes loses a
square root of the field per point, i.e. the wall, again.

### R7.5-bis — the deformation twin: **the domain is étale where we would need smooth**

**CONFIRMED, with one correction to the framing.** Worked through here; the
Jacobian and the trichotomy check out exactly.

**The smoothness half is right, and the hypothesis is literally ours.** On the
free configuration space `𝔾_m^{2t}` with equations `p_r(a) = p_r(b)`, `r ≤ q`,
the Jacobian row `r` is `(r·a_i^{r−1}, −r·b_i^{r−1})`. Factoring `r` out of each
row is legitimate **iff `char > q`** — *exactly* `Defect.lean`'s hypothesis — and
what remains is Vandermonde in distinct coordinates, of full rank `q` for
`q ≤ t`. So the syndrome map is **smooth** there, of relative dimension `2t − q`,
hence formally smooth, hence an `𝔽_p`-point lifts to `ℤ_p` by the nilpotent
lifting property. ✓

**But constrained to `μ_n` the scheme is finite étale, and that is fatal.**
`μ_n` is finite étale over `ℤ[1/n]` (the derivative `nX^{n−1}` of `X^n − 1` is a
unit), so each `𝔽_p`-point has a **unique** lift — the Teichmüller lift — and
**zero deformation freedom**. A mod-`p` PTE-`q` pair therefore lifts uniquely to
genuine `n`-th roots of unity in `ℤ_p`, where the syndrome equations survive only
as **congruences mod `p`** and cannot be corrected: there is nothing to correct
them with. Relaxing to `𝔾_m` restores the freedom but moves the lift off `μ_n`,
where `Crystal.lean`'s hypothesis (`A, B ⊆ μ_n`) is destroyed and the theorem says
nothing. The trichotomy, exactly:

```text
   ambient 𝔾_m^{2t}   SMOOTH   lifts exist, freedom = 2t − q   lift leaves μ_n     ⟹ Crystal.lean inapplicable
   ambient μ_n^{2t}   ÉTALE    lift unique (Teichmüller), freedom = 0              ⟹ equations stay congruences
   what is needed     smooth AND μ_n-constrained — INCOMPATIBLE: constraining to μ_n étale-ifies.
```

**Correction to the proposed framing.** This is *not* a second independent frame
agreeing with R7.5. It is the **same structural fact read twice**: `n ∣ |𝔽| − 1`
forces `μ_n` to be split finite étale over `ℤ_p` with **trivial Frobenius** —
which is simultaneously "no Galois orbits to descend along" (R7.5) and "no
deformations to lift along" (here). One fact, two vocabularies. That is a
*stronger* statement than two coincidences: the obstruction is a single
structural property of the prize's own domain, forced by the domain's existence.

**And it has a real payoff — it makes P1 the unique remaining mechanism.** With
no Galois action and no deformation freedom, the only invariant the geometry
leaves is the **size** of the nonzero integer `N(A,B) = ∏(p_r(Ã) − p_r(B̃))` — its
height. That is precisely `Crystal.lean`'s norm and precisely P1's route. So P1's
second-moment-over-fields is not one backup among several: **it is the only
handle either frame permits**, and its 137 992-bit union-bound gap is the honest
price of that uniqueness. P1 should be re-valued upward accordingly.
**[THM-shape for the trichotomy; PLAUS for the "unique mechanism" reading.]**

**(b) Smooth base change — KILLED as proposed, prior confirmed.** The maps acting
on the received-word space are translation by a codeword, scaling by `a ∈ 𝔽^×`,
and the dihedral `μ_n`-action — all **isomorphisms** of `𝔸^n`, hence smooth, so
smooth base change applies and says the R7.3 stratification is stable under them.
But the repo already proves the *stronger* elementary statement — the list size is
literally **invariant**, as equalities: `Coset.listSize_add_mem`,
`Rescale.listSize_smul`, `Coset.listSize_comp_perm`. Smooth base change would
have content only if the symmetry acted through non-isomorphisms (a genuine
positive-dimensional family of received words); it does not. **[VOCAB-ONLY.]**

### R2.8 — Outreach withdrawn: what WE do about A2′ instead

Outreach is off the table by user decision. Re-scoping R2.7's two questions as
in-house work, and re-prioritising them by the R2.6 arithmetic:

* **A2′ — demote to the ceiling track, do not fund from the prize budget.** The
  bridge gap is decisive: even a complete A2′ + A4 leaves `Majorization` losing
  `½log₂p = 128` bits per agreement point, `64 690 701` bits over budget at the
  prize point. So A2′ cannot be on the prize's critical path *whatever its
  answer*. What it is still worth: it is the natural home of the ceiling and of
  the six chance-measurements (kurtosis `−0.08/+0.06`, `R_k/s^k → k!` in
  `[0.84, 1.02]`). **In-house next step, cheap and already scoped:** execute the
  stalled Jacobi-sum restatement *numerically first* — `STATE.md`'s own NEXT
  ACTION, the `k = 3` twist spectrum, with `notes/verify_monodromy_w2_twist.py`
  as the base. Measurement, not theory; it either exhibits a `p^3` component
  (killing (V) and the accidental-family question with it) or confirms `p^{5/2}`
  and leaves A2′ where it is. Either outcome is worth one run; neither is worth a
  campaign.
* **`MDS(128)` for `μ_{2^20}` (R2.0/R2.1(c)) — this is where the effort goes.**
  Without outreach, the literature sweep is the substitute for a pointer, and it
  should be run with the exact terms: *cyclotomic Gaudin model*, *Bethe ansatz
  cyclic/Z_n-equivariant*, *osculating flags at roots of unity*, *higher-order
  MDS / MDS(ℓ) / GM-MDS for structured evaluation sets*, *Shapiro conjecture
  beyond real points*. Expected outcome (R7.4's prediction): the random-point
  machinery consumes deletion-closed genericity, which `μ_n` structurally lacks,
  and nothing exists at cyclotomic points. A confirmed `[NOT FOUND]` here is
  itself a result — it would say the primary route needs new mathematics rather
  than a citation, and that is worth knowing before more design.
* **Rung 2 at small `n` over the prize field (R2.2/R2.5) — the one in-house item
  that can actually move.** Its three-polynomial form is elementary to state,
  `Descent` lifts any failure to `n = 2^20`, and packing puts the floor at
  `n' = 128`. This is the only concrete computation on the board whose *positive*
  outcome would start the ladder and whose *negative* outcome would refute the
  primary route. Run it.

**Priority after both addenda:** (1) rung 2 at `n' ∈ {128, 256}`; (2) the
`MDS(ℓ)`/cyclotomic-Gaudin sweep; (3) the `k = 3` twist spectrum as a single
measurement; (4) P1 re-valued upward as the unique arithmetic handle, but still
gated behind (1)–(3).

### R2.9 — The rung-2 decision procedure: executable spec

Designed 2026-07-28 on the q-sweep Part B insight (*realizability is a rank
question, and rank transfers*). All arithmetic below computed and verified.
**One correction to R2.2 first**, and it matters.

**Correction: the rung-2 target is `j = ⌈n/3⌉ − 1`, not the ST20-permitted
maximum.** Parameter-counting the configuration variety gives, for `L+1`
codewords with agreement sets of size `a = n − j`,

```text
        unknowns   = L·k                    (the difference polys modulo the syzygy)
        conditions = (L+1)a − |∪Sᵢ| ≥ (L+1)a − n
        EXCESS  E  = L·n(1−ρ) − (L+1)·j .
```

`E > 0` ⟺ `δ < (L/(L+1))(1−ρ)` — **the parameter count reproduces the
ST20/BGM achievability radius exactly, from nothing but counting.** At `L = 2`,
`ρ = 1/2`: `E = n − 3j`. So at the prize the correct rung-2 target is
`j = 349 525` (`E = 1`), **not** `349 526`, where `E = −2` and the system is
*underdetermined* — meaning solutions exist for **every** configuration by pure
linear algebra, generic or not. R2.2's `349 526` was the ST20 converse bound; the
achievability radius is one grid step lower. **[Corrects R2.2.]**

| `n'` | `k'` | target `j` | `δ` | `\|Dᵢ\|` | `deg R <` | unknowns | eqs | **E** |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 5 | 0.312500 | 5 | 2 | 6 | 7 | 1 |
| 32 | 16 | 10 | 0.312500 | 10 | 4 | 12 | 14 | 2 |
| **128** | 64 | **42** | 0.328125 | 42 | 20 | 60 | 62 | **2** |
| 256 | 128 | 85 | 0.332031 | 85 | 42 | 126 | 127 | 1 |
| 2²⁰ | 2¹⁹ | 349 525 | 0.333333 | 349 525 | 174 762 | 524 286 | 524 287 | 1 |

**DEFAULT = rung 2 HOLDS** (`E > 0`, overdetermined). A violation is the surprise.

#### The reduction chain (exact, an ⟺ at every step)

1. Rung-2 violation at `(n',k',j)` ⟺ ∃ `f`, ∃ distinct `c₁,c₂,c₃` with
   `|agree(f,cᵢ)| ≥ a`. Given sets `Sᵢ` with `Sᵢ∩Sⱼ ⊆ Z(cᵢ−cⱼ)`, such an `f`
   **always exists** (define `f = cᵢ` on `Sᵢ`, free elsewhere) — so `f` is
   eliminable and the object is the triple plus the pattern.
2. Work with **complements** `Dᵢ = μ_{n'} ∖ Sᵢ`, `|Dᵢ| = j`. Minimal (hardest to
   satisfy ⇒ the only ones that can violate) patterns have the `Dᵢ` **pairwise
   disjoint**, leaving `Rest = μ_{n'} ∖ (D₁⊔D₂⊔D₃)`, `|Rest| = n' − 3j = E`.
   Then `Sᵢ∩Sⱼ = D_k ⊔ Rest`.
3. `Q_{ij} = cᵢ − cⱼ` vanishes on `Sᵢ∩Sⱼ`, so `Q_{ij} = σ_{D_k}·σ_{Rest}·R_k`
   with `deg R_k < 2j − n'/2`. The syzygy `Q₁₂+Q₂₃+Q₃₁ = 0` divides through by
   the common `σ_{Rest}`:

> **RUNG 2 FAILS at `(D₁,D₂,D₃)` ⟺ `σ_{D₁}R₁ + σ_{D₂}R₂ + σ_{D₃}R₃ = 0` has a
> nonzero solution with `deg Rᵢ < 2j − n'/2` ⟺ the `(3j − n'/2) × 3(2j − n'/2)`
> matrix `M(D₁,D₂,D₃)` (columns `Xᵈ·σ_{Dᵢ}`) is rank-deficient.**

4. **Non-degeneracy is automatic — no side conditions to check.** If a kernel
   element had `R₁ = 0`, then `σ_{D₂}R₂ = −σ_{D₃}R₃` with `D₂∩D₃ = ∅` forces
   `σ_{D₂} ∣ R₃`, impossible since `deg σ_{D₂} = j > deg R₃`. So **every nonzero
   kernel element has all three `Rᵢ ≠ 0`**, hence all three `Q_{ij} ≠ 0`, hence
   `c₁,c₂,c₃` distinct. **[Lemma, 3 lines, Lean-ready.]**

#### The per-pattern test: one extended Euclidean algorithm

Because `gcd(σ_{D₁},σ_{D₂}) = 1` (disjoint), put `A ≡ −σ_{D₃}σ_{D₁}^{-1} mod
σ_{D₂}`. The syzygy is `R₁ ≡ A·R₃ (mod σ_{D₂})` with `deg R₁, deg R₃ < d :=
2j − n'/2` and `deg σ_{D₂} = j`. Since `2d < j` fails only marginally
(`2·20 = 40 < 42` at `n'=128`), this is **rational reconstruction**: the solution
is unique up to scalar if it exists, and it exists iff the EEA on `(σ_{D₂}, A)`
has a step with `deg r_{i−1} > j − d` and `deg r_i < d` — i.e. **iff the
continued-fraction expansion of `A/σ_{D₂}` has a partial quotient of degree
`≥ j − 2d + 1`** (`≥ 4` at `n' = 128`) straddling the balance point `j/2`.

So the test is: *does this pattern's continued fraction have a large partial
quotient?* Generically no (a positive-codimension condition, matching `E = 2`),
and a violation is a genuine arithmetic coincidence in `μ_{n'}`'s special
position. Cost: one EEA on degree-`j` polynomials.

#### Transfer to the prize field — **the union bound CLOSES here** (this is the point)

`M` is `62 × 60` over `ℤ[ζ_128]`; full rank ⟺ some `60×60` minor `≠ 0`, an
algebraic integer whose norm to `ℤ` is a nonzero rational integer. Entries are
elementary symmetric functions of 42 roots of unity, `|e_r| ≤ C(42,21) = 2^{80.5}`:

```text
   |minor| ≤ 60!·(2^{80.5})^{60} = 2^{5101} per embedding
   |Norm|  ≤ 2^{5101·64} = 2^{326 436}
   ⟹ ≤ 1275 prize-legal (256-bit) primes are bad PER PATTERN
   union over 2^{205.4} patterns:      2^{215.8} bad primes
   prize-legal primes p ≡ 1 (128), p < 2^{256}:  ≈ 2^{242.5}
   ────────────────────────────────────────────────────────
   MARGIN: 26.8 bits.  The union bound CLOSES.
```

**This is the first union-bound over configurations that has closed all session**,
and the reason is exactly the coordinator's structural fact: the pattern count is
`2^{205}` because `n'` is *fixed*, versus O1's `2^{138 000}` because there the
object scales with `n`. Contrast with P1's 137 992-bit deficit is the whole story.
Consequence: **a char-0 rung-2 answer at `n' = 128` decides rung 2 for all but a
`2^{−26.8}` fraction of prize-legal fields**, with an explicit exceptional set; a
*specific* field is settled by re-running the rank computation mod that `p`
directly, which is cheaper than char 0.

#### The honest asymmetry — this is a REFUTATION engine

`Descent.listSize_le_powDescend` lifts violations upward and preserves the radius
exactly. So a violating triple at `μ_{n'}` lifts to `μ_{2^{20}}` **within the
prize field**, at radius `δ = j/n'`, and since `j/n' ≤ 1/3` this refutes rung 2 at
the prize (lists are monotone in `δ`). **But a clean run proves nothing upward**:
`Λ_max(2^{20}) ≥ Λ_max(n')`, so no-violation at `n'` says nothing at `n = 2^{20}`.
The coordinator's "rung 2 holding starts the ladder" is therefore **only true if
rung 2 is proved by a theorem covering all patterns at `n = 2^{20}`**, not by
enumeration. State that up front to whoever runs this.

#### Enumeration strategy, with justified scope

Pattern counts (triples of pairwise-disjoint `j`-sets; symmetry group =
`n'` translations × `φ(n')` power maps × `S₃`):

| `n'` | raw | after symmetry | verdict |
|---|---|---|---|
| 16 | 2^{23.5} (1.2·10⁷) | 2^{13.9} | **complete, seconds** |
| 32 | 2^{51.3} | 2^{39.7} (≈10¹²) | **complete, 10–40 core-days** |
| 128 | 2^{205.4} | 2^{189.9} | impossible — partial only |
| 256 | 2^{403.9} | 2^{386.3} | impossible |

**Screening trick that makes it fast: work mod a prime, not in char 0.** A char-0
rank drop forces a rank drop mod *every* `p`, so screening mod `p ≡ 1 (mod n')`
is a **complete filter with no false negatives**; there `μ_{n'} ⊂ 𝔽_p` and the
whole EEA is scalar arithmetic in `𝔽_p`. Spurious hits are exactly the p=17-style
full-group artifacts the q-sweep already characterised; separate them with a
second prime, then verify survivors exactly over `ℤ[ζ_{n'}]`. Throughput
≈ 10⁶ patterns/core/second with a 64-bit prime.

Scoped plan, in order:
1. **`n' = 16` complete** (seconds). Any hit refutes rung 2 at the prize outright.
2. **`n' = 32` complete** (10–40 core-days, symmetry-reduced by fixing `D₁` to
   orbit representatives). The largest complete decision available.
3. **`n' = 128` structured strata** — enumerate only where extra algebra could
   create a large partial quotient: (a) `Dᵢ` unions of `μ₂`-cosets (the syzygy
   then splits by parity into two `31×30` systems — a descent, and note
   `j = 42 = 2·3·7` admits only `m ∈ {1,2}` among 2-power block sizes);
   (b) `Dᵢ` exponent-intervals / arithmetic progressions; (c) `D₂ = gD₁`,
   `D₃ = g²D₁` (cyclically related triples) with `D₁` itself structured;
   (d) uniform random sampling, 10⁸–10⁹ patterns, giving a density bound on
   violating patterns rather than a decision.
4. **Do not attempt `n' = 256`.**

#### What Crystal/Vanishing can rule out a priori — check before enumerating

The `σ_{Dᵢ}` are squarefree divisors of `X^{n'} − 1`, so a syzygy with low-degree
cofactors is a three-term relation among such divisors. Two a-priori filters
worth implementing (both cheap, both may prune heavily):
* If `D₁,D₂,D₃` are all unions of `μ_E`-cosets with `E > deg Rᵢ`, then
  `Vanishing.psum_block_eq_zero` forces the syzygy to descend to `μ_{n'/E}`
  (`Descent.powDescend` on the syzygy) — so those strata are decided by a much
  smaller computation. Since `E ∣ n'` is a 2-power and `E ∣ j` is needed,
  `j = 42` at `n' = 128` allows only `E ∈ {1,2}`.
* `Crystal.lean`'s cyclotomic descent applies verbatim to any candidate whose
  cofactors have `{−1,0,1}` coefficients; those are excluded outright in char 0.

#### Compute budget summary

`n'=16`: < 1 core-minute. `n'=32`: 10–40 core-days. `n'=128` structured strata +
10⁹ samples: ~1 core-day. Exact char-0 re-verification of any hit: minutes.
**Total: one core-month, dominated by `n' = 32`, with the decisive cheap step
(`n' = 16`) runnable immediately.**

### R2.10 — Completeness repaired: the generalized witness space, and a positive theorem at `n' = 16`

The formalizer is right: R2.9 step 2 is false as an `⟺`. Disjointification via
private parts preserves the syzygy but not the cardinalities, and padding costs
degrees. Here is the exact repair, with the cost of padding computed — it turns
out to be **exactly `s`, the number of shared positions**, which both explains the
failure and hands back a complete space small enough to enumerate at `n' = 16`.

#### (1) The generalized witness — per-index budgets, derived

Let `Dᵢ` be the actual disagreement sets, `|Dᵢ| ≤ j`, arbitrary overlaps. Put
`Aᵢ = Dᵢ ∖ (Dⱼ∪D_k)` (private parts, pairwise disjoint, `aᵢ := |Aᵢ|`),
`U = D₁∪D₂∪D₃`, `W = μ_{n'} ∖ U`, and `s = |U| − Σaᵢ` (positions in ≥ 2 of the
`Dᵢ`). Since `μ ∖ (Dᵢ∪Dⱼ) = W ⊔ A_k`, the locator `σ_W` is a common factor of all
three terms and divides out:

> **`σ_{A₁}P₁ + σ_{A₂}P₂ + σ_{A₃}P₃ = 0`,  `Aᵢ` pairwise disjoint,
> `deg Pᵢ < dᵢ := k − |W| − aᵢ = k − n' + Σa + s − aᵢ`.**

Writing the overlap counts as `s₁₂,s₁₃,s₂₃` (pairwise-only) and `s₁₂₃` (triple),
and using `|Dᵢ| = aᵢ + sᵢⱼ + sᵢ_k + s₁₂₃`, this collapses to a clean form:

```text
        dᵢ  =  d₀ − s_{jk} − s₁₂₃ ,        d₀ := 2j − (n' − k)   (R2.9's budget)
        aᵢ  =  j − sᵢⱼ − sᵢ_k − s₁₂₃      (at maximal patterns, |Dᵢ| = j)
        E   =  2(n'−k) − 2s − Σa  =  2(n'−k) − 3j + s₁₂₃ .
```

**The budget for `Pᵢ` is reduced by exactly the shares not involving `i`.** That
is the mechanism the formalizer hit, quantified.

**The padding lemma (and why R2.9 was right for `s = 0`).** Pad `Aᵢ → Aᵢ ⊔ Bᵢ`
with `|Bᵢ| = tᵢ`, all disjoint and fresh, and multiply the syzygy by
`σ_{B₁}σ_{B₂}σ_{B₃}`. The new cofactor `Pᵢ∏_{l≠i}σ_{B_l}` has degree
`< dᵢ + Σ_{l≠i}t_l`, and the new budget is `dᵢ^{new} = dᵢ + Σ_{l≠i}t_l` —
**an exact match, no slack lost.** So *within a fixed share vector* every pattern
reduces to the maximal one (`|Dᵢ| = j` for all `i`). In particular:

* **`s = 0` ⟹ everything reduces to R2.9's `(j,j,j)`** (room: `3j ≤ n'` ✓). R2.9
  is therefore complete on the `s = 0` stratum — its claim was right there and
  wrong only for `s ≥ 1`.
* **Padding across `s` fails by exactly `s`**: the transformed cofactor overshoots
  `d₀`-type budgets by `s`. That is the formalizer's "padding costs degrees",
  with the price named.

> **COMPLETE WITNESS SPACE:** `{(s₁₂,s₁₃,s₂₃,s₁₂₃) ∈ ℤ⁴_{≥0} : dᵢ ≥ 1, aᵢ ≥ 0,
> Σa + s ≤ n'}` × `{pairwise-disjoint triples (A₁,A₂,A₃) of sizes (a₁,a₂,a₃)}` ×
> `{rank test of the (k−n'+Σa+s) × Σdᵢ matrix with columns Xᵉ·σ_{Aᵢ}, e < dᵢ}`.

**Backward still holds** (checked): from any such syzygy with all `Pᵢ ≠ 0`, set
`Q_{ij} = σ_W σ_{A_k} P_k` — each has `deg = |W| + a_k + deg P_k < k` on the nose —
take `c₁ = 0, c₂ = −Q₁₂, c₃ = Q₃₁`, choose the `s` shared positions and `W`
anywhere compatible, and define `f = cᵢ` on `Sᵢ` (consistent because
`Sᵢ∩Sⱼ = W ⊔ A_k ⊆ Z(Q_{ij})`). Sizes `|Sᵢ| = n' − |Dᵢ| ≥ a`. **So it is still a
certificate class, just larger.** `RungTwo.lean`'s `Rung2Witness` generalizes by
replacing the single `j`/`d` with per-index `aᵢ`/`dᵢ` and adding `Rest = W`
together with the `s` shared positions; its non-degeneracy lemma
(`R_eq_zero_of_syzygy`, root counting) goes through verbatim under
`max_i dᵢ ≤ min_i aᵢ − 1`, **which holds for every type at `n' = 16`** (`d ≤ 2`,
`a ≥ 3`), so no new hypothesis is needed there.

#### (2) Feasibility — enumerable at `n' = 16`, NOT at `n' = 32`

`n' = 16, k = 8, j = 5, d₀ = 2`. Condition `s_{jk} + s₁₂₃ ≤ 1` gives **exactly 5
types up to `S₃`**:

| `(a₁,a₂,a₃)` | `(d₁,d₂,d₃)` | `s` | matrix | `E` | ordered patterns |
|---|---|---|---|---|---|
| (5,5,5) | (2,2,2) | 0 | 7×6 | 1 | 12 108 096 |
| (5,4,4) | (1,2,2) | 1 | 6×5 | 1 | 50 450 400 |
| (4,4,4) | (1,1,1) | 1 (triple) | 5×3 | 2 | 63 063 000 |
| (4,4,3) | (1,1,2) | 2 | 5×4 | 1 | 50 450 400 |
| (3,3,3) | (1,1,1) | 3 | 4×3 | 1 | 19 219 200 |

**Total 195 291 096 = 2^{27.5} ordered patterns; `2^{20.5}` after the
`n'·φ(n') = 128`-element domain symmetry.** Matrices are at most `7×6`, so the
per-pattern test is a tiny exact rank — **no EEA needed at this size** (R2.9's
continued-fraction test was designed for `n' = 128`; at `n' = 16` direct rank is
simpler and faster). At `10⁶–10⁷` patterns/core/second: **seconds to a couple of
minutes for the complete space.** ✅

`n' = 32, k = 16, j = 10, d₀ = 4`: **35 types**, total `2^{60.3}` ordered,
`2^{51.3}` after symmetry ≈ `2.8×10^{15}`. At `10⁶/s` that is **~90 core-years**.
❌ **The complete decision at `n' = 32` is out of reach** — R2.9's "complete,
10–40 core-days" estimate was for the equal-size stratum only and does not
survive generalization. Say so plainly.

#### (3) The transfer, redone for the generalized space at `n' = 16`

Largest minor is `6×6`; entries are elementary symmetric functions of ≤ 5 roots
of unity, `|e_r| ≤ C(5,2) = 10`:

```text
   |minor| ≤ 6!·10⁶ = 2^{29.4} per embedding ;  [ℚ(ζ₁₆):ℚ] = 8
   |Norm to ℤ| ≤ 2^{235.4} .
```

Two consequences, and the first is the good one:

* **Every field of characteristic `p > 2^{236}` containing `μ₁₆` has NO
  exceptional primes at all** — a prime that large cannot divide a nonzero
  integer below `2^{235.4}`. **A 256-bit prize prime field (`p > 2^{255}`) is
  therefore covered unconditionally.**
* For `2^{128} ≤ p ≤ 2^{235}`: at most **1** bad prime per pattern, union
  `≤ 2^{27.5}` out of `≈ 2^{245.5}` legal primes — **margin 218 bits**, and the
  exceptional set is explicitly computable (the minors' norms).

> **THE POSITIVE THEOREM (conditional only on the run coming back clean).** If the
> complete `n' = 16` enumeration finds no syzygy, then
> `RS[F, μ₁₆, 8]` is `(5/16, 2)`-list-decodable — **rung 2 holds at `μ₁₆` — for
> every field `F ⊇ μ₁₆` of characteristic `> 2^{236}`, with no exceptions, and for
> every prize-legal field outside an explicit set of `≤ 2^{27.5}` primes.**

#### (4) Honest scope — what this does and does not start

This would be the program's **first positive genericity theorem**, and it repairs
the upward asymmetry *at fixed `n'`*: a clean run now proves something instead of
nothing. But be exact about the reach:

* It is a theorem about **`μ₁₆`**. `Descent` lifts *violations* upward, never
  bounds, so it says nothing about `μ_{2^20}`. `MDS(128)` is not started in the
  sense of being implied — what is started is the **method**: complete space +
  exact norm transfer = a theorem generator at fixed small `n'`.
* The method does not scale: `n' = 32` is already `90` core-years and `n' = 128`
  is `2^{190}`-ish. So the ladder cannot be climbed by enumeration; a *structural*
  completeness argument (one covering all share vectors and all `Aᵢ` at once)
  is what would generalize, and none is in hand.
* Value of a clean `n' = 16` run beyond the theorem: it is the first data point
  on whether `μ_{n'}`'s special position ever drops the rank, and it validates
  every piece of the pipeline (type enumeration, rank test, norm transfer,
  `RungTwo.lean` certificate) end to end before anyone spends compute at 32.

#### (5) Engine spec — deltas from R2.9 only

1. **Outer loop is now over share vectors**, not just disjoint triples: enumerate
   `(s₁₂,s₁₃,s₂₃,s₁₂₃)` with `s_{jk}+s₁₂₃ ≤ d₀−1`, derive `(aᵢ)` and `(dᵢ)`, then
   enumerate disjoint triples of sizes `(a₁,a₂,a₃)`. 5 types at `n'=16`.
2. **Columns have per-index degree budgets**: `Xᵉσ_{Aᵢ}` for `e < dᵢ`, not a
   common `d`. Matrix is `(k−n'+Σa+s) × Σdᵢ`.
3. **Drop the EEA test at `n' = 16`** — direct exact rank of a `≤7×6` matrix.
   Keep EEA only if `n' = 128` structured strata are ever attempted (and note it
   needs re-derivation for unequal budgets there).
4. **Screen mod `p ≡ 1 (mod 16)`** exactly as before (complete filter, no false
   negatives); at `n'=16` the whole space fits in one pass, so screen at two
   primes and verify any survivor over `ℤ[ζ₁₆]`.
5. **`RungTwo.lean` delta**: generalize `Rung2Witness` to per-index `(aᵢ, dᵢ)`
   plus `Rest` and the shared positions; the non-degeneracy hypothesis becomes
   `max dᵢ < min aᵢ`, automatic at `n'=16`. The four implicit hypotheses the
   formalizer extracted all have per-index analogues (`dᵢ + n' ≤ aⱼ+a_k+s+k` is
   the generalized `hd`).
6. **`n' = 32` is descoped.** Do not attempt the complete space there; if a
   partial run is wanted, run the `s = 0` stratum only (which R2.9's spec already
   covers and which the padding lemma shows is self-contained) and label it
   explicitly partial.

**Compute budget: minutes for the complete, theorem-producing `n' = 16` run.**

### R2.11 — Attempting the structural completeness argument: one theorem, two kills, one correction

Attempted as instructed. Outcome: **the right invariant is identified and one
stratum is closed at all `n'` simultaneously; the general statement is not
reachable by any machinery in this program, and I can now say exactly why.**

#### R2.11.0 The right invariant: the syzygy gap

For pairwise-disjoint `A₁,A₂,A₃ ⊆ μ_{n'}` the locators are coprime, so the graded
syzygy module of `(σ_{A₁},σ_{A₂},σ_{A₃})` in `F[X]` is **free of rank 2** with
generator degrees `δ₁ ≤ δ₂` satisfying (Hilbert–Burch / Euler characteristic)

```text
        δ₁ + δ₂  =  a₁ + a₂ + a₃  =  Σa .
```

Grading a syzygy `(P₁,P₂,P₃)` by `δ = maxᵢ deg(σ_{Aᵢ}Pᵢ)` — which is the *same*
`δ` for all three terms in our setting, because `aᵢ + dᵢ = k−n'+Σa+s` is
independent of `i` — R2.10's witness condition becomes a single inequality:

> **Rung 2 fails at a pattern ⟺ `δ₁ ≤ k − n' + Σa + s − 1` ⟺ the syzygy gap
> `δ₂ − δ₁ ≥ E + 2`, where `E = 2(n'−k) − Σa − 2s`.**

Verified against R2.9's independently-derived EEA test at `n' = 128`
(`Σa = 126`, `E = 2`): balanced `δ₁ = 63`, budget `61`, gap `≥ 4` — exactly
R2.9's "partial quotient of degree `≥ 4`". **The continued-fraction partial
quotient IS the syzygy gap.** This is the invariant everything below is about,
and it replaces "rank of a matrix per pattern" with one integer per pattern.

#### R2.11.1 Angle 1 — Crystal does NOT extend; the descent does

**(a) Crystal-style rigidity is dead here, and the reason is exact. [KILLED]**
`Crystal.lean`'s mechanism needs `F = 1_A − 1_B` to have coefficients in a
*bounded integral* set: that is what forces divisibility by the cyclotomic
minimal polynomials and lets the 2-power tower telescope. In the triple syzygy
the cofactors `Pᵢ` are **arbitrary** elements of `F[X]` — no integrality, no
bound, and a continuous parameter's worth of freedom (see R2.11.2). There is
nothing for the telescoping to act on.

The structural reason the *pair* case works and the *triple* case cannot: a
two-term syzygy `σ_A R₁ = σ_B R₂` with `A ∩ B = ∅` is a **divisibility**
statement — `σ_A ∣ R₂`, killed by root counting, exactly as
`RungTwo.R_eq_zero_of_syzygy` does it, with no coefficient hypothesis at all.
The three-term case has no ideal-theoretic obstruction: the third term absorbs
any residue, and the syzygy module of three coprime polynomials is free of rank 2
with generator degrees that are simply *not* determined by the ideal. **The pair
case is about an ideal; the triple case is about a module, and modules have
moduli.**

**(b) But `Descent` extends to the syzygy, exactly. [THM-shape, Lean target]**
If each `Aᵢ` is `μ_m`-block-aligned, `Aᵢ = ψ_m^{-1}(Bᵢ)` with `Bᵢ ⊆ μ_{n'/m}`
pairwise disjoint, then `σ_{Aᵢ}(X) = σ_{Bᵢ}(X^m)`, and splitting
`Pᵢ = Σ_{r<m} X^r P_{i,r}(X^m)` the syzygy separates by residue:

```text
        Σᵢ σ_{Bᵢ}(Y)·P_{i,r}(Y) = 0     for each r < m,   deg P_{i,r} ≤ ⌊(dᵢ−1−r)/m⌋ .
```

So **a block-aligned syzygy at level `n'` is exactly a syzygy at level `n'/m`**,
and the descended instance is again of rung-2 shape with `s'' = s/m` and
`E'' = E/m ≥ 1` (never underdetermined at the target radius, checked). Lean
target, the syzygy-side twin of `Descent.powDescend`:

```text
    theorem syzygy_descend (D : Smooth F) {m : ℕ} (hm : m ∣ D.n)
        {B₁ B₂ B₃ : Finset F} (hB : pairwise disjoint ⊆ D.powImage m) :
      (∃ P, Σ (locator (ψ_m⁻¹ Bᵢ)) * Pᵢ = 0 ∧ deg Pᵢ < dᵢ)
        ↔ (∃ r < m, ∃ P', Σ (locator Bᵢ) * P'ᵢ = 0 ∧ deg P'ᵢ ≤ ⌊(dᵢ−1−r)/m⌋)
```

**(c) Corollary, proved here — the pure-coset stratum is empty at EVERY `n'`, and
by exactly one degree. [THM]** Take each `Aᵢ` a single `μ_m`-coset (`|Bᵢ| = 1`).
Then `Σa = 3m`, `s = 0`, and

```text
        dᵢ  =  k − n' + Σa − aᵢ  =  2m − n'/2 .
```

`dᵢ ≥ 1` needs `m > n'/4`; but `m` must be a 2-power divisor of `n'` **and**
`m ≤ j = ⌈n'/3⌉ − 1 < n'/3 < n'/2`, so the largest admissible `m` is `n'/4`,
giving **`dᵢ = 0` exactly**. Computed for every `n' = 2^v`, `4 ≤ v ≤ 20`: the
budget is `0` on the nose in every case, never `1`. So:

> **The crystalline stratum carries no rung-2 witness at any 2-power `n'` — and it
> misses by a single degree, uniformly.** Note the shape: three `μ_m`-cosets *do*
> admit a constant-cofactor syzygy (`Σcᵢ(X^m − αᵢ) = 0` has a 1-dimensional
> solution space, gap `= m`, maximally unbalanced) — the crystal is exactly where
> the syzygy gap is largest. It fails only because the *budget* `dᵢ` closes to
> zero at the same rate. The two razors cancel to `0` at every level.

Combined with (b), **the whole block-aligned stratum is decided recursively by
small instances** — a genuine all-`n'` completeness result, for that stratum.

#### R2.11.2 Angle 2 — the `w`-legacy connection is real, clarifying, and not a route

Take `dᵢ = 1` (constant cofactors), the extreme stratum. The syzygy becomes
`Σᵢ cᵢ·e_r(Aᵢ) = 0` for every `r`, i.e. — after `Σcᵢ = 0` from the leading
coefficient — **the elementary-symmetric vectors `(e_r(Aᵢ))_r ∈ F^{a}` are
affinely collinear.** That is a *weighted* PTE condition, and the legacy `E_w`
fibre object (`Basic.IsPTE`, `Rigidity.Ew`) is precisely its `c ∈ {+1,−1}` slice:
`e_r(A) = e_r(B)` is collinearity with weights `(1,−1,0)`.

> **The syzygy object strictly contains the PTE object, and the containment is by
> a *continuous* parameter `λ ∈ F`** (`c = (1, λ, −1−λ)`). That is the precise
> reason `Crystal.lean` and the no-go machinery do not import: they all live on
> the bounded-integer-weight slice, which is measure zero in the syzygy space.

Useful, but a kill: the legacy track cannot be pointed at this. **[KILLED as a
route; retained as the correct dictionary entry.]**

#### R2.11.3 Angle 3 — right object, WRONG technology: a correction to R2.1(c)

The syzygy space *is* the smaller, better object: rung 2 asks whether the three
subspaces `σ_{Aᵢ}·F[X]_{<dᵢ}` are in **direct sum** inside `F[X]_{<δ+1}`
(dimensions `dᵢ` inside `Σdᵢ + E`) — a transversality question on a bounded
Grassmannian rather than on the full configuration variety. So far so good.

**But it is a BGM / higher-order-MDS question, not an MTV / Gaudin one.**
MTV–Shapiro is transversality for **osculating** flags — the confluent limit where
evaluation points collide, and the Wronskian/Bethe-ansatz machinery applies. Our
conditions are vanishing at `aᵢ` *distinct* points of `μ_{n'}`: intersections of
evaluation (coordinate-type) Schubert conditions, which is exactly `MDS(ℓ)`.
**R2.1(c)'s cyclotomic-Gaudin lead is therefore aimed at the wrong degeneration,
and SCAN #1 should be re-pointed**: the question to ask the literature is not
"spectrum simplicity of the cyclotomic Gaudin model" but *"is `MDS(ℓ)` known, or
known to fail, for the roots of unity / any cyclic evaluation set?"* — SCAN #2's
question, which R7.4 already predicts is `[NOT FOUND]` because the random-point
machinery consumes deletion-closed genericity. **[CORRECTION to R2.1(c).]**

#### R2.11.4 The minimal sufficient statement, and the honest verdict

> **(RUNG2-STRUCT)** For every `v`, `n' = 2^v`, `k = n'/2`, `j ≤ ⌈n'/3⌉−1`, every
> share vector `(s₁₂,s₁₃,s₂₃,s₁₂₃)`, and every pairwise-disjoint
> `A₁,A₂,A₃ ⊆ μ_{n'}` with the induced sizes: the minimal graded syzygy degree
> satisfies `δ₁(σ_{A₁},σ_{A₂},σ_{A₃}) > k − n' + Σa + s − 1`.

Everything in R2.10's enumeration is one instance of this. What would prove it is
**a lower bound on `δ₁` for locators of disjoint subsets of `μ_n`** — equivalently
an upper bound on the largest partial quotient in the Euclidean algorithm of two
such locators. The available tools, and why each fails:

| tool | verdict |
|---|---|
| root counting / divisibility | works for two terms, provably not for three (R2.11.1a) |
| `Crystal` cyclotomic descent | needs bounded integer coefficients; cofactors are free (R2.11.1a) |
| Mason–Stothers / `abc` | empty: the locators are squarefree, `rad = deg` (already in-repo) |
| `Descent` | closes the block-aligned stratum only (R2.11.1b,c) |
| PTE / `E_w` legacy | the `{±1}`-weight slice only (R2.11.2) |
| MTV / Gaudin | wrong degeneration (R2.11.3) |
| resultant heights | char-0 only; this is P1, priced at 137 992 bits |

**Verdict: the program has no path to (RUNG2-STRUCT).** `δ₁` is a
Euclidean-algorithm invariant of the specific triple, and no structural lower
bound for roots-of-unity supports is known to me or derivable from anything
proved here. The honest position: (i) the crystalline stratum is closed at all
`n'` (R2.11.1c — a real, new, uniform theorem); (ii) the complement is decidable
only by enumeration, feasible at `n' = 16` (R2.10) and not beyond; (iii) the
gap between those is not a missing lemma but a missing *theory* — the balance of
syzygy degrees for structured supports.

One thing worth flagging as the only visible crack: **the pure-coset budget is
`2m − n'/2`, which is `0` and not `−1`, at every level.** A rung-2 radius one
grid step *coarser* (`j = ⌈n'/3⌉`, where `E ≤ 0`) makes it positive, and that is
precisely the underdetermined regime where witnesses exist for free. So the
crystal sits exactly on the boundary at every `n'` — the same "razor-thin" pattern
as `UMIN.NOGO.COSET.CLASS`'s 4.83 bits and `MDS(128)`'s single rung. Whether that
recurrence is a coincidence or a theorem is, at this point, the most interesting
unanswered question in the program.

### R2.12 — Adversarial scrutiny of the 540: the construction survives, one `f` is wrong, and the census hands us an explicit prize-scale counterexample

Attacked on all four angles. **Verdict: the backward construction is sound for
all five types — but the stated `f` is wrong for two of them, and the census's
lattice diagnostic yields something far stronger than the census itself.**

#### (ii)/(iv) The prime suspect is eliminated — it is an identity, not a coincidence

`dᵢ` was *defined* in R2.10 as `dᵢ = k − |W| − aᵢ`. Hence

```text
        |W| + a_k + d_k  =  k    identically,   so   deg Q_{ij} ≤ k − 1 < k .
```

Computed for all five types: `|W| + a_k + d_k − 1 = 7 = k−1` in **all fifteen**
(type, index) slots. **The backward degree condition is exactly the forward
budget, never stricter.** The rank drops are not forward-shadows.

#### (i) The agreement counts hold — but the ORCHESTRATOR'S `f` FAILS FOR TYPES 4 AND 5

R2.10's maximal types have `|Dᵢ| = j = 5` for every `i` and every type (verified),
so `|Sᵢ| = n' − j = 11` exactly. The *general* construction takes
`Sᵢ = μ_{16} ∖ Dᵢ` and defines `f := cᵢ` on `Sᵢ`. Well-definedness is exact:

```text
        Sᵢ ∩ Sⱼ = μ ∖ (Dᵢ ∪ Dⱼ) = A_k ⊔ W        (every shared point lies in Dᵢ∪Dⱼ),
        Q_{ij} = σ_W σ_{A_k} P_k  vanishes on  W ⊔ A_k .
```

So `f` is well defined, `agree(f,cᵢ) ⊇ Sᵢ`, `|Sᵢ| = 11`. ✓ for all five types.
On a triple-shared point (type 3) `f` is *unconstrained* — it lies in no `Sᵢ`,
disagrees with all three, and is already counted in each `|Dᵢ| = 5`. No break.

**But the specific `f` in the derivation — "`f = c₁` off `A₁`, `= 0` on `A₁`" —
needs `a₁+|W|+a₂ ≥ 11` and `a₁+|W|+a₃ ≥ 11`.** Best over all relabelings:

| type | `(a)` | `\|W\|` | best | needed | |
|---|---|---|---|---|---|
| 1 | (5,5,5) | 1 | 11 | 11 | OK |
| 2 | (5,4,4) | 2 | 11 | 11 | OK |
| 3 | (4,4,4) | 3 | 11 | 11 | OK |
| 4 | (4,4,3) | 3 | **10** | 11 | **FAILS** |
| 5 | (3,3,3) | 4 | **10** | 11 | **FAILS** |

> **Action for the formalizer: replace that `f` with the general one
> (`f := cᵢ` on `Sᵢ = μ ∖ Dᵢ`, the `Dᵢ` reconstructed from the share vector).**
> The `Z`-based `f` only sees the *forced* zeros of the `Q`s and loses the shared
> positions; types 4 and 5 (216 of the 540 survivors) need the `Dᵢ`-based `f`.
> This is a real defect in the stated derivation, not in the result.

**(iii) Distinctness:** unchanged and automatic — `max dᵢ = 2 < 3 = min aᵢ` at
`n' = 16`, so the root-counting argument (`RungTwo.R_eq_zero_of_syzygy`) forces
all `Pᵢ ≠ 0`, hence all `Q_{ij} ≠ 0`, hence pairwise-distinct polynomials, hence
distinct words (`deg < k = 8 ≤ 16`). No gap.

#### The census diagnostic — and a correction to my own R2.11.1c

540 survivors, by type: **type 1 `(5,5,5)`, `s = 0`: ZERO**; type 2: 270;
type 3: 54; type 4: 180; type 5: 36. So R2.9's original space (`s = 0`) would
have found **nothing** — the R2.10 completeness repair was not a technicality, it
was the whole result.

Lattice diagnostic (union-of-`μ_m`-cosets test on all three `Aᵢ`): **510
non-lattice, 27 fully `μ₂`-aligned, 3 fully `μ₄`-aligned.** The sample witness
`A₁ = {0,1,2,3,8}` is `{0,8} ⊔ {1,2,3}` — one `μ₂`-coset plus a non-aligned
remainder, confirming non-lattice. So:

* **`OBJECT.SUBGROUP.GENERICITY`'s "extremal configurations are lattice-derived"
  is REFUTED at `n' = 16`** — 94 % of the witnesses are non-lattice.
* **But my R2.11.1c headline was over-stated and must be scoped.** That theorem
  assumed `s = 0`; the general budget is `dᵢ = 2m + s − n'/2`, so `s ≥ 1`
  *reopens* the coset stratum. The 3 `μ₄`-aligned survivors are exactly
  `m = n'/4 = 4`, `s = 1`, `dᵢ = 1`. **"The crystalline stratum carries no rung-2
  witness at any 2-power `n'`" is true only for `s = 0`.** Correction on record.

#### And that correction is the real prize: an EXPLICIT counterexample at `n' = 2^20`

The 3 `μ₄`-aligned survivors are an instance of a closed-form family. Take
`m = n/4`, three of the four cosets `A₁,A₂,A₃` of `μ_m` (labels `α₁,α₂,α₃ ∈ μ₄`
distinct), one point `x₀` from the fourth coset shared by all three `Dᵢ`, and
`W` = the fourth coset minus `x₀`:

```text
     σ_{Aᵢ} = X^m − αᵢ ,   Σᵢ cᵢ(X^m − αᵢ) = 0  ⟺  Σcᵢ = 0 and Σcᵢαᵢ = 0
                                              ⟹ a 1-dimensional space of (cᵢ), nonzero.
     c⁽²⁾ = 0 ,  c⁽¹⁾ = σ_W(X^m−α₃)c₃ ,  c⁽³⁾ = −σ_W(X^m−α₁)c₁ ,   deg = 2m−1 = k−1 < k
     Dᵢ = Aᵢ ∪ {x₀} ,  |Dᵢ| = m+1 ,  f := cᵢ on μ ∖ Dᵢ  (well defined: μ∖(Dᵢ∪Dⱼ) = A_k ⊔ W)
```

Verified at `n' = 2^5, 2^8, 2^16, 2^20` — every condition on the nose. At the
**prize instance** `n = 2^20`, `k = 2^19`:

```text
     m = 262 144 ,  |W| = 262 143 ,  deg Q = 524 287 = k−1 ,  |Dᵢ| = 262 145 ≤ j = 349 525
     three distinct codewords at relative distance 262 145/2^20 = 0.2500010
                                        against  δ₂ = 0.3333340 .
```

> **ST20 rung 2 is FALSE for `RS[F, μ_{2^20}, 2^19]` — the prize's own code — over
> every field containing `μ_{2^20}` (i.e. `2^20 ∣ |𝔽|−1`), in every
> characteristic ≠ 2, by a three-line explicit construction.** No census, no
> descent, no exceptional primes: the syzygy has coefficients in `ℤ[ζ₄]` and
> primitivity survives reduction mod every prime.

Admissibility of the family: `|Dᵢ| = n/4 + 1 ≤ ⌈n/3⌉ − 1` holds for all
`n' ≥ 32`, so **rung 2 fails at every `n' = 2^v ≥ 32` as well.** (`n' = 16` needs
the census's non-lattice witnesses; `n' = 16` is the boundary case.)

#### Implications — precise, and one of them corrects R2.0

1. **`MDS(128)` is refuted.** `MDS(3) ⟹` rung 2, and `MDS(ℓ) ⟹ MDS(ℓ−1)`, so
   rung-2 failure kills `MDS(ℓ)` for every `ℓ ≥ 3`. **R2.0's primary route — prove
   `MDS(128)` for `μ_{2^20}` — is DEAD.** The `[SCAN]` targets on cyclotomic
   Gaudin / higher-order MDS for cyclic sets are answered in the negative by
   construction; retire them.
2. **The grand challenge is UNTOUCHED, and R2.0 over-claimed.** R2.0 said "the
   grand list challenge IS ST20 rung 127". Wrong: rung 127 gives `|Λ| ≤ 127`,
   the challenge asks `|Λ| ≤ 2^128`, so rung 127 is **sufficient, not
   necessary** — I flagged the `2^121` slack as a curiosity, and it is in fact
   **load-bearing**. Our witness gives `|Λ(0.2500010)| ≥ 3`, entirely compatible
   with `|Λ(0.4960938)| ≤ 2^128`. **The prize is a counting question after all**
   — the exact inverse of R2.0's slogan, and R2.0's §1 should be read with that
   correction.
3. **`ST20.LADDER.L2.FALSE.SMALLQ` is superseded: "small q" was never the frame.**
   The failure is characteristic-independent and structural — it comes from
   `μ_n`'s coset lattice, not from field size — and now holds at *all* `q` with
   `2^v ∣ q−1`, at the prize length, constructively.
4. **R2.10's method is vindicated and becomes the template.** Its `s ≥ 1` strata
   contained 100 % of the witnesses; R2.9's space contained none. Immediate next
   computations: (a) **rung 3** — the same coset mechanism caps at `M = 4` cosets
   (from `deg(c⁽ⁱ⁾−c⁽ʲ⁾) < k` one gets `2m + |X| > n/2`, i.e. `m > n/4`), so four
   codewords is the natural next test and it may already follow from the 4-coset
   syzygy (2 conditions, 4 unknowns, 2-dimensional kernel) — **check, do not
   assume**; (b) re-run R2.10's complete `n' = 16` engine at rung 3's polytope.
5. **What this does NOT do.** It does not bound `|Λ|` anywhere, does not touch
   `δ*_C = 520192/2^20`, and does not refute the budget. The window
   `[0.2929, 0.4961)` is unchanged. What died is the *ladder route to it*.

**Net.** The adversarial pass confirms the result, finds one genuine defect (the
`f` for types 4–5), corrects one of my own over-statements (R2.11.1c's scope),
refutes a standing conjecture (`OBJECT.SUBGROUP.GENERICITY` at `n'=16`), kills
R2.0's primary route by explicit construction at the prize instance, and inverts
R2.0's headline slogan. The 540 were worth the compute.

## R8 — Guerra interpolation: the sign is real, the quantifier is fatal

Assessed 2026-07-28 against the actual derivative. **The impression that the
session's machinery is assembled for this is CORRECT at the level of the order
parameter and WRONG at the level of the quantifier** — and the second is not a
constant to improve, it is `2^21`.

### R8.0 The quantifier mismatch, priced first

Spin-glass free energy is `E_J log Z`; the grand challenge is `max_f log|Λ|`.
Guerra–Toninelli controls averages, and **the challenge has no average in it**.
Translating the max into moments,

```text
        max_f |Λ|  ≤  (q^n · E_f |Λ|^m)^{1/m}   ⟹   need  m ≳ n·log₂q / 128 = 2^{21} replicas.
```

So the challenge is not the quenched (`m → 0`) limit but the `m ≈ 2·10^6`
moment. Equivalently, at the cavity level: the per-coordinate increment is
`log(1 + λ·π_{f(x₀)})`, whose **average** over `f(x₀)` is `log(1+λ/q)` (annealed)
but whose **maximum** is `log(1+λ)`. The gap is `log₂ q = 256` bits per position,
`n·256 = 2^{28}` bits in total — **exactly the `q^n` union bound**. The whole
difficulty of the problem is that one gap, and interpolation averages it away by
construction.

### R8.1 The one interpolation that exists here — and Guerra's sign DOES hold

There is no `√t H₁ + √(1−t) H₀` in characteristic `p`: our Hamiltonian
`agr(f,c) = Σ_x 1[f(x)=c(x)]` couples disorder to configuration through
*equality in `𝔽`*, not a bilinear form, and admits no Gaussian split. The one
legitimate path is the **position cavity**: turn positions on one at a time.
With `Z_A = Σ_{c∈C} e^{β·agr_A(f,c)}`, `λ = e^β − 1`, and
`π_v = ⟨1[c(x₀)=v]⟩_A` the Gibbs marginal at the new position,

```text
   log Z_{A∪x₀} − log Z_A = log(1 + λ π_{f(x₀)}) ,
   E_{f(x₀)}[·] = λ/q − (λ²/2q)·Q(x₀) + O(λ³) ,   Q(x₀) := Σ_v π_v²  = ⟨1[c(x₀)=c'(x₀)]⟩ ,
```

and the annealed increment is `log(1+λ/q) = λ/q − λ²/(2q²) + …`. Hence

> **`d(quenched − annealed) = −(λ²/2q)·Σ_v (π_v − 1/q)² + O(λ³) ≤ 0`.**

The bracket is a **perfect square**, and `Q ≥ 1/q` is Cauchy–Schwarz. This is
Guerra–Toninelli's shape exactly, in our setting, with the *two-replica
single-position overlap* as the order parameter. **[THM-shape, and it is the one
genuinely new positive finding here.]**

But note what it proves: `E_f log|Λ| ≤ log E_f|Λ|` — **which is Jensen, free.**
The sign is in the right direction and on the wrong object.

### R8.2 The three candidate endpoint pairs, adjudicated

**(a) `μ_n` → `n` i.i.d. random points. [DEAD, twice.]** In characteristic `p`
there is no continuous path in the space of evaluation sets at all; and the
endpoint theorem (random evaluation points achieve capacity —
Brakensiek–Gopi–Makam, Guo–Zhang, Alrabiah–Guruswami–Li) is a statement about
*most* point sets. Interpolating "most sets are good" to "**this** set is good"
is precisely the de-randomization R7.4 priced at 397 080 bits.

**(b) `C` → random linear code. [DEAD, but the path exists.]** A legitimate
column-cavity path does exist (each generator column independently RS-or-random
with probability `t`), and the derivative is again the single-position overlap.
The endpoint is the known `L = O(1/ε)` random-code bound — which at our budget
gives `δ` within `2^{−128}` of capacity (`HANDOFF` §3). What it would establish is
`E_{codes} log|Λ| ≤ annealed`: **the known result, re-derived.** Same quantifier
wall.

**(c) Syndrome Hamiltonian with interpolated frequency set. [BEST SHAPE, same
wall.]** `H_R(M) = Σ_{r∈R}|\widehat{1_M}(r)|²`, path `R_t` swapping consecutive
frequencies `{1..q}` for uniform ones. This is the most natural path — the
frequency set is *exactly* what distinguishes our problem — and its cavity
derivative is, by Parseval,

```text
        E_{r₀ uniform}[ \widehat{1_M}(r₀)·\overline{\widehat{1_{M'}}(r₀)} ]
              = (1/n)·Σ_r (…) = |M ∩ M'| / n ,
```

i.e. **the real-space overlap again**. The endpoint is a genuine random code.
So all three paths have the *same* order parameter, which is a good sign about
the dictionary — and all three deliver an average over the randomized object,
never a statement about our one non-random realization.

### R8.3 Overlap inventory — the repo does control the right quantity

| quantity in the derivative | repo control |
|---|---|
| off-diagonal `\|agree(c,c')\|` | **exact**: `Cocycle.card_common_lt`, `κ = k−1` |
| the same under crystallinity | sharper: `QuantizedMoment.QuantizedOverlap`, `≤ m − E` |
| the overlap *distribution* | measured: `ANTIPODAL.EXCESS.AT.CHANCE` (Johnson-scheme), `O1.CENSUS.N32.CRYSTALLINE` |

And a clean new identity falls straight out, worth a Lean target:

> **`Q := Σ_{c,c'} μ(c)μ(c')·|agree(c,c')|/n  ≤  ρ + (1−ρ)·Y`,  `Y := Σ_c μ(c)²`,**

by splitting diagonal from off-diagonal and applying `κ = k−1`. So the overlap
order parameter is pinned by the **participation ratio** `Y = 1/|Λ_eff|`.
`Cocycle.sum_covMult_sq_eq` + `Cocycle.offdiag_le_of_pairwise_le` give it
directly. **[THM-shape, Lean target, ~30 lines.]**

**And it inverts the physics reading.** Replica symmetry is `Y → 0` (large,
spread list); the crystal is `Y = Θ(1)`. The challenge *wants the list small*,
i.e. it wants the **condensed** phase — which is exactly the regime where the
Parisi/Guerra scheme is hardest, not easiest. The dictionary's "grand challenge =
replica symmetry" reading should be corrected: the challenge is a statement about
the condensed side.

### R8.4 The crystal as a ground-state correction — the arithmetic is encouraging

Shape: `log|Λ| ≤ (annealed) + (explicit crystal count)`. Evaluated at the two grid
points that matter, using `ClassCeiling`'s exact count `C(n/c − 1, n/2c)` with
`c = n − k − j + 1`:

| `j` | annealed | `c` | crystal | RS + crystal | budget 128 |
|---|---|---|---|---|---|
| **520 192** | −56.5 | 4097 (∤ `n`) | **0** | **−56.5** | **HOLDS** |
| 520 193 | +199.5 | 4096 (∣ `n`) | 250.67 | 450.2 | FAILS |

> **The "replica-symmetric bound + explicit crystal correction" shape gives
> exactly the right answer at exactly the right grid point**, and fails one step
> above — because `c = 4097` does not divide `2^20` and the crystal contributes
> *nothing* at `520192`. The conjectured `δ*_C` therefore has the correct
> *thermodynamic form*, and that is the strongest positive statement available.
> **[PLAUS.]** The "IF" is total: proving `max_f log|Λ| ≤ annealed + crystal` is
> the challenge restated, and Guerra supplies only `E_f ≤ annealed`.

### R8.5 The wall — and it is sharper than the `√`-wall

The interpolation derivative is **extensive**: `−(λ²/2q)Σ_{x}Σ_v(π_v(x)−1/q)²`,
a `Θ(n)` object with resolution `Θ(n log q) = 2^{28}` bits. The challenge's target
is `128` bits — and, worse, it sits **exactly at the zero of the extensive free
energy**: `log₂E|Λ| = n(ρ+δ+h₂(δ)/256−1)·log₂q` is tuned to `−56.5`, an `O(1)`
number, precisely because `δ*` is the capacity point where the extensive part
cancels. So:

> **Interpolation controls the exponent; the challenge lives in the prefactor, at
> the point where the exponent vanishes. Off by `2^{21}`.** This is the same
> phenomenon as R5's "the answer is one grid step" and R7.2's `√`-wall, in its
> sixth costume — and it is the *sharpest* of them, because here the controlled
> quantity is not merely lossy but of the wrong order.

### R8.6 Verdict, and what would suffice

**[DEAD for the grand challenge. THM-shape for two by-products.]**

* Dead because: (i) Guerra controls `E_f`, the challenge is `max_f`, and the gap
  is the full `q^n` union bound (`2^{28}` bits, `2^{21}` replicas); (ii) for
  `m > 1` moments the interpolation sign **flips**, so the one-sided lemma is
  unavailable in the regime the max requires; (iii) the resolution is `Θ(n)`
  where the target is `O(1)` at the zero of the extensive term.
* Survives as: the **cavity derivative with Guerra's sign** (R8.1) and the
  **overlap/participation identity `Q ≤ ρ + (1−ρ)Y`** (R8.3) — both Lean-shaped,
  both new, neither on the critical path.
* What would suffice, stated so nobody re-derives it: **a large-deviation
  principle for `log|Λ(f)|` at rate `n log q`** — i.e. `P_f[log|Λ| > 128] < q^{−n}`
  — with the rate function's `O(1)` correction computed exactly. Concentration
  (Azuma/Talagrand) reaches tails `e^{−t²/n}`, needing `t ≈ n√(log q) ≈ 2^{24}`
  bits to hit `q^{−n}`, so it is off by `2^{17}` on its own. **No tool in the
  physics toolbox operates at `O(1)` resolution at a critical point; that is what
  the challenge asks for.**

**Net.** The dictionary is faithful — the order parameter is right, the repo
controls it exactly, and the conjectured answer has the correct thermodynamic
form (R8.4). But the method computes the extensive free energy of an *averaged*
model, and the prize is an `O(1)` worst-case correction at the critical point.
The impression of assembly does not survive the derivative.

---

## R9 — the circle method over `μ_n`: exact, and exactly unorganizable

*Charge (DEEP.md "sampling frame completed", `SAMPLING.CIRCLE.METHOD`): can the
circle-method sum be **organized** — not bounded — at `O(1)` resolution, with the
major-arc terms equal to the exactly-counted crystal contributions? Failure = a
seventh costume of the `√`-wall.*

**Verdict up front. The sum is exact and lands on repo objects; the organization
fails, and it fails for a reason that is one line long and prize-scale
quantifiable. [WALL-CONFIRMED, seventh costume.]** Two corrections to the frame
are required first, and one of them reverses a stated identification.

### R9.0 The counting problem and the exact identity  [THM-shape]

Take the object the charge names: `N(z) := #{M ⊆ μ_n : |M| = m̄, E_q(M) = z}`.
This is **already in the repo**: `Rigidity.Ew w M = fun j => ∑_{a∈M} a^{j+1}`,
`Rigidity.fiber D.pts m w z`, `Smooth.fibre`, and

```text
        max_z N(z)  =  D.lambdaMax m̄ q          (Domain/Basic.lean:227)
```

so the circle method is, precisely, *a formula for `lambdaMax`* — the program's
central order parameter. Let `F` be the field, `ψ : F → ℂ*` a nontrivial additive
character, and for `ξ : Fin q → F` put `Φ_ξ(x) := ∑_j ξ_j x^{j+1}`. Character
orthogonality plus the generating identity for elementary symmetric functions
(`Finset.esymm_map_val`: `esymm m = ∑_{t ∈ powersetCard m} ∏ f`) give the finite,
integral-free statement

```text
   N(z)  =  |F|^{-q} · ∑_{ξ ∈ F^q}  ψ(−⟨ξ,z⟩) · e_{m̄}( (ψ(Φ_ξ(x)))_{x ∈ μ_n} )   (★)
```

with `Em(ξ) := e_{m̄}((ψ(Φ_ξ(x)))_x)` the **arc amplitude**. `Em(0) = C(n,m̄)`,
so the `ξ = 0` term is exactly the annealed density `A := C(n,m̄)/|F|^q` — R5's
first-moment row, recovered as the trivial arc. Verified numerically to `10^-14`
at `n=16, q=3, m̄=8, p=97` (`N(0,0,0) = 6.000000000000001`).

*Lean feasibility of (★):* needs `AddChar F ℂ` + orthogonality + `esymm_map_val`;
all three are in Mathlib. Cost is the `ℂ`-valued character layer, not the
combinatorics. **Formalizable, ~150 lines, but see R9.5 — it would formalize a
route already known dead, so it is not recommended.**

### R9.1 The arcs: what a "major arc" is here, and what it computes  [THM-shape]

The dual group is `F^q`; the analogue of "rational with small denominator" is
the divisor lattice of `n`. For `d ∣ n` set `V_d := {ξ : ξ_j = 0 unless d ∣ j+1}`.
`Φ_ξ` is `μ_d`-invariant exactly on `V_d`, and `V_1 = F^q ⊃ V_2 ⊃ V_4 ⊃ …`.
Summing (★) over `V_d` collapses by orthogonality in the free coordinates:

```text
   |F|^{-q} ∑_{ξ ∈ V_d} ψ(−⟨ξ,z⟩) Em(ξ)
        =  |F|^{dim V_d − q} · #{ M : |M| = m̄,  p_{sd}(M) = z_{sd} ∀ sd ≤ q }
```

and `p_{sd}(M) = p_s(ψ_d(M))` for `ψ_d : x ↦ x^d`. **So the major arcs are exactly
the divisor-lattice descent** — the partial sum over `V_d` is the count of `M`
conditioned only on the syndrome of its image under `powDescend`
(`Domain/Descent.lean`). That dictionary entry is right, mechanism-for-mechanism:
the same operation `x ↦ x^d` on both sides, not the same symbol.

### R9.2 **Correction: major arcs are NOT the crystal.** [refutation of a stated identification]

`SAMPLING.CIRCLE.METHOD` asserts "MAJOR ARCS = THE CRYSTAL (lattice-rational
**syndromes**)". The parenthetical gives the error away: syndromes are `z`; arcs
are `ξ`. These are the primal and dual variables of (★), and the Fourier
transform does not exchange them.

* **Primal side (what was measured, and it is correct).** The theta falsifier's
  finding — deviations from the flat null concentrate on coset-union syndromes —
  is a statement about *which `z` are anomalous*, and the census confirms it
  exactly. At `n = 16, q = 3`: `Λ_max` is attained at `z = 0`, and
  `N(0) = 6 = C(4,2)` = the number of unions of two `μ_4`-cosets; at `m̄ = 4`,
  `N(0) = n/4` (4 at `n=16`, 8 at `n=32`) = the number of `μ_4`-cosets, which is
  forced: `p_1=p_2=p_3=0 ⟹ e_1=e_2=e_3=0` (Newton, `char > 3`) `⟹ X^4 − e_4`.
  Pure `Crystal.lean` rigidity, reproduced from the fibre side.
* **Dual side (what was claimed, and it is false).** The crystal count does *not*
  live on the major arcs. Measured at `n=16, q=3, m̄=8, p=97` (912 673 arcs):

```text
        crystal count           N(0)                    = 6.000000
        all major arcs (V_2, 97 arcs)                   = 0.048252   (0.80 %)
        best 2-dim coord. subspace (supp ⊆ {1,3}, 9409) = 0.721650   (12.0 %)
        ξ = 0 alone (annealed)                          = 0.014101   (0.24 %)
        L¹ mass carried by V_2                          = 0.125 % of ∑|Em|
        conductor d(ξ) of the 199 largest |Em|          = 1  (i.e. all MINOR)
```

  The largest arc amplitudes are minor arcs: `max_{ξ≠0}|Em| = 4153.3`, attained
  on full-support `ξ`, versus `2526.5` over all of `V_2`. Reproduced at `p = 113`
  (where all 199 largest are `d = 1`), at `m̄ = 4`, and at `n = 32`.

**Mechanism of the failure, named.** "Crystalline" is a symmetry of the *subset*
`M` (`M` is a union of `μ_d`-cosets); "major" is a symmetry of the *phase* `Φ_ξ`.
The indicator of `μ_d`-invariance of `M` is not a function of `z` at all, so it
has no Fourier localization in `ξ`. In the classical circle method the two
coincide because the primal object is a single integer with no symmetry of its
own; over `μ_n` the primal object carries its own divisor tower, and the analogy
breaks exactly there.

### R9.3 The arc-sparsity floor — the whole obstruction in one line  [THM-shape]

`|Em(ξ)| ≤ ∑_M 1 = C(n,m̄) = Em(0)`, with equality only at `ξ = 0`. Hence for
**any** `S ⊆ F^q`,

```text
        | |F|^{-q} ∑_{ξ∈S} ψ(−⟨ξ,z⟩) Em(ξ) |  ≤  |S| · C(n,m̄)/|F|^q  =  |S| · A.
```

> **Any truncation of (★) to `|S|` arcs produces a quantity of magnitude at most
> `|S|` times the annealed density. Therefore an arc family that reproduces
> `Λ_max` to within a constant must have `|S| ≥ Λ_max / A` arcs — the required
> resolution is the very enhancement factor one is trying to bound.**

That is the exact point where "organize at `O(1)` resolution" is *equivalent to
the original problem*, and it is not a heuristic: it is the triangle inequality
plus a one-line `esymm` bound. `O(1)` arcs give `O(A)` — i.e. the annealed bound,
which is already known and already insufficient at the neighbouring grid point
(R5: `+198.5` at `j = 520193`).

Checked: at `n=16,q=3,m̄=8,p=97` the floor is `6/0.014101 = 425.5`, so `≥ 426`
arcs; empirically 4010 arcs (0.44 %) recover 50 %, 34 876 arcs (3.82 %) recover
90 %, and the top 28.7 % by amplitude still give only `5.896` of `6`. The answer
is delocalized over a positive fraction of the dual group.

### R9.4 The remainder: Parseval is an identity, and it is the wrong norm  [WALL]

Question (b) was whether the minor-arc remainder has a sign or an exact
evaluation. It has an exact evaluation — and that is precisely why it is useless.
Parseval on (★) is

```text
        |F|^{-q} ∑_ξ |Em(ξ)|²  =  ∑_z N(z)²  =  #{(M,M') : E_q(M) = E_q(M')}
```

i.e. **the two-replica overlap of R8**, available for free. Consequences, all
measured and all matching to 4 digits:

```text
   n=16,q=3,m̄=8,p=97 :  ∑_z N² = 13716,  C = 12870,   RMS_z N = 0.12259
   remainder R(z) := N(z) − (major-arc prediction) :  RMS R = 0.121505
   predicted RMS  = √A = √(C/|F|^q) = 0.118749        ratio 1.0232
   (p=113: 1.0265;  m̄=5: 1.0073;  m̄=4: 1.0015;  q=4,5,6,8: 0.998–1.000)
```

So "square-root cancellation on average" holds **exactly and trivially**: it is
nothing but the statement that `N` is a sum of `C(n,m̄)` unit spikes, `‖N‖₂ ≈
√‖N‖₁`. It delivers `‖N‖₂`; the prize needs `‖N‖_∞`. And the two available
regimes bracket the truth **on the wrong sides**:

```text
   triangle inequality   Λ_max ≤ mean_ξ|Em|                   :  38.69   (6.4× too big)
   Parseval / L²         Λ_max ≤ √(∑_z N²) = 117.1 ; RMS_z N  :   0.1226 (48.9× too small)
   perfect √-cancellation prediction  √A                      :   0.1187
   TRUTH                              Λ_max                   :   6
```

> **Weyl-type square-root cancellation over the arcs is not merely insufficient
> here — it is FALSE, unconditionally.** `Λ_max ≥ 1` always (every `M` has a
> syndrome), while `√A < 1` whenever `C(n,m̄) < |F|^q`, which is the entire prize
> regime. So the classical minor-arc technology cannot even be *true* in this
> range, let alone sharp. That is a stronger negative than "the wall wears a
> seventh costume": the seventh costume does not fit.

### R9.5 Prize-scale arithmetic: the 524 288-bit window  [WALL]

Prize point, R5's row at `δ*_C = 0.49609375`: `n = 2^20`, `w = q = 4096`,
`m̄ = 520192` (or the complement `k + q = 528384` — same binomial),
`log₂|F| = 256`.

```text
   #arcs = |F|^q                     = 2^1 048 576
   log₂ C(n, m̄)                      = 1 048 519.51
   annealed  A = C/|F|^q             = 2^−56.49                    (R5's −56.5 ✓)

   L¹ / triangle:  Λ_max ≤ mean_ξ|Em| ≤ √(∑_z N²),  and ∑_z N² ≥ ∑_z N = C
                   ⟹ this bound is ≥ √C = 2^524 259.75
                   ⟹ ≥ 524 131.75 bits over the 128-bit budget, UNCONDITIONALLY
   L² / Parseval:  RMS_z N = √(∑_z N²/|F|^q) ≥ √A = 2^−28.25
                   the "perfect √-cancellation" prediction √A is < 1 ≤ Λ_max,
                   so that heuristic is provably an UNDER-estimate
   window:         √C / √A = |F|^{q/2} = 2^524 288 = ½·log₂(#arcs)  — an identity
   sparsity floor: |S| ≥ Λ_max/A ≥ 1/A = 2^56.49 arcs
```

**The window between the two bounds is identically `|F|^{q/2}` — the square root
of the number of targets, i.e. the union bound over the syndrome space.** This is
the same object as the fifth costume (Majorization's `½log₂ p` per agreement
point, 64 690 701 bits over budget) and the same object as R8's `max_f` vs `E_f`
gap: *one square root of the ambient search space*. The circle method does not
supply a new estimate; it re-derives the union bound in the dual basis and
charges the same `½log₂` per degree of freedom.

**And the wall is basis-free.** (★) is the expansion of `N` in the character
basis of `F^q`; the argument of R9.3–R9.4 uses only that `N ≥ 0`,
`‖N‖₁ = C(n,m̄)`, and `#cells = |F|^q`. For *any* orthonormal basis, cheap
linear analysis yields `‖N‖_p` for `p ≤ 2` (these are moments) and the prize asks
for `‖N‖_∞`. No linear transform closes an `L¹ → L^∞` gap. **The circle method
is therefore not a new route; it is the union bound with a Fourier accent.**

### R9.6 The one residue: the moment order is 8192, and it collapses into R8.4  [PLAUS]

The honest constructive content of (★) is the moment ladder
`Λ_max ≤ (∑_z N(z)^t)^{1/t}`, whose `t = 2` case is the free Parseval identity.
Under diagonal dominance `∑_z N^t ≈ C(n,m̄)` this gives `Λ_max ≤ C^{1/t}`, and

```text
        C^{1/t} ≤ 2^128   ⟺   t ≥ 1 048 519.51/128 = 8191.6   ⟹   t = 8192 replicas.
```

So the prize follows from an **8192-replica** diagonal-dominance statement —
not a `2^128`-fold one. That is a genuine exponent reduction and the only door
(★) opens. It shuts on inspection: the `n = 16` census shows exactly where.

```text
   t  | ∑_z N^t  |   C   | (∑N^t)^{1/t} | Λ_max^t | diagonal-dominated?
   1  |    12870 | 12870 |   12870.0    |       6 | yes
   2  |    13716 | 12870 |     117.1    |      36 | yes
   4  |    19872 | 12870 |      11.87   |    1296 | yes
   5  |    32880 | 12870 |       8.01   |    7776 | NO
   6  |    84816 | 12870 |       6.63   |   46656 | NO
   8  |  1796112 | 12870 |       6.05   | 1679616 | NO  (∑N^8/Λ_max^8 = 1.07)
```

Diagonal dominance survives to `t = 4` and dies at `t = 5`; from `t = 6` the
moment is dominated by the single crystalline cell. The bound does converge —
`(∑N^8)^{1/8} = 6.05` against the truth 6 — but **the moment at the order that
suffices is itself the crystal count**, so "estimate the 8192-th moment" =
"count the crystal at the prize instance". That is R8.4's shape verbatim
(`annealed + explicit crystal correction`), reached from the dual side. The
circle method contributes **no new ingredient**; it contributes an independent
confirmation that `annealed + crystal` is the right functional form and that the
missing lemma is the crystal count, not an analytic estimate.

### R9.7 Net, and the honest sentence the charge asked for

1. **(a) NO.** The major arcs reproduce the *descent-conditioned* counts exactly
   (`Descent.powDescend`, R9.1) — a real dictionary hit — but **not** the crystal
   counts: 0.80 % of the answer at `n = 16`, with every one of the 199 largest
   amplitudes on minor arcs. `SAMPLING.CIRCLE.METHOD`'s "major arcs = the
   crystal" conflates the syndrome variable `z` with the frequency variable `ξ`
   and **should be corrected in the ledger**. The theta-falsifier measurement it
   rests on is correct and is a primal-side statement.
2. **(b) The remainder is exactly evaluable and the evaluation is Parseval**,
   which returns `‖N‖₂ = √A` — free, exact, and 48.9× below the truth at
   `n = 16`, 28.25 bits below the trivial floor `Λ_max ≥ 1` at prize scale.
   Bounding the minor arcs does not "require" `√`-cancellation input: at prize
   parameters `√`-cancellation over the arcs is **false**. The costume does not
   fit; the wall is wearing the union bound again, at `½ q log₂|F| = 524 288`
   bits.
3. **(c) Checked exactly** at `n = 16, q = 3` (and `p = 97, 113`; `m̄ = 4, 5, 8`;
   `q = 2,3,4,5,6,8`; `n = 32`). Cross-validates the repo's own census:
   `Λ_max(n=16,w=2,m=8,p=97) = 8` reproduces `aligned_condensate_sweep.py`
   exactly, and `Λ_max(n=16,w=3,m=8) = 6` = condensate, gas 0.
4. **Where the equivalence bites, stated exactly:** *at the triangle inequality
   in R9.3.* The only lossless step in the arc decomposition is summation over
   all `|F|^q` arcs; every truncation to `|S|` arcs is bounded by `|S|·A`, so
   reproducing `Λ_max` needs `|S| ≥ Λ_max/A` — you must already know the answer
   to choose the resolution. `O(1)` resolution yields precisely the annealed
   bound and nothing more.

**Recommendation.** Do not formalize (★). Log the ledger correction (R9.2), log
the sparsity floor as the reusable object — it kills *any* future "expand in a
basis and truncate" proposal in one line — and note that R9.6 independently
re-derives R8.4's functional form. The frontier is unchanged and is still the
crystal count.

---

## R10 — the counting proposals: the transfer operator and max-at-zero

*Charge (DEEP.md "the rethink, and how to actually count"): the dead frames were
estimates; these two proposals use what none of them used — the counts are
**nonnegative integers with exact recursions**. Make both exact.*

**Verdict up front.** (1) The transfer recursion is exact, elementary, and now
verified; **the positivity machinery attached to it (Birkhoff) is real and
violently effective — in a regime the prize point is not in, by exactly one grid
step.** (2) Max-at-zero is **false at the prize instance, and provably so up to
one measured rigidity**: the prize radius is crystal-incompatible, so `N(0)`
carries no crystalline witness at all, and no multiplicative weakening survives.
Both proposals fail — but **neither fails by a `√`-cancellation mechanism**. This
is the first mechanism class whose obstruction is *support*, not cancellation.
That is a genuinely new failure mode and it is worth its own ledger line.

---

## R10.1 The transfer operator — exact

### The split, and which fold it is

`μ_{2^{v+1}} = μ_{2^v} ⊔ ζ·μ_{2^v}` with `ord ζ = 2^{v+1}`; `μ_{2^v}` is the
subgroup of squares, `ζμ_{2^v}` the non-squares. For `M ⊆ μ_{2^{v+1}}` put
`A := M ∩ μ_{2^v}`, `B := ζ^{-1}(M ∩ ζμ_{2^v})`, both `⊆ μ_{2^v}`. Then

```text
        p_r(M) = ∑_{a∈A} a^r + ∑_{b∈B} (ζb)^r = p_r(A) + ζ^r · p_r(B)
```

i.e., in the repo's own notation (`Proxigap/Rigidity.lean:32,35`),

```text
        Ew q M  =  Ew q A  +  twist ζ (Ew q B).                              (†)
```

**`Rigidity.twist` is already exactly the operator this recursion needs** — it
was introduced for the `X_z = X_{ζ⋆z}` symmetry and it is the *same* map, same
formula `(ζ⋆z)_j = ζ^{j+1} z_j`, not a coincidence of notation.

> **Anti-overclaim, and it matters.** This coset split is **not**
> `Domain/Fold.lean`'s `foldE/foldO`. That fold is the FRI/squaring fold —
> fibres `{x,−x}`, target `powImage 2`, `f(x) = f_e(x²) + x f_o(x²)`. Ours
> partitions the *domain* into subgroup and coset; the FRI fold *quotients* the
> domain by `x ↦ x²`. The two are dual halves of the same exact sequence
> (`ker` vs. `coker` of squaring), and the squaring side is what R9.1 identified
> as the major arcs. The recursion below uses the coset side.

### The transfer

`N_v(m, z) := #{M ⊆ μ_{2^v} : |M| = m, Ew q M = z}`, so `max_z N_v(m,z) =
D.lambdaMax m q` (`Domain/Basic.lean:227`). By (†) and the bijection
`M ↦ (A,B)`:

```text
   N_{v+1}(m, z) = ∑_{a+b=m} ∑_{z₂ ∈ F^q}  N_v(a, z − twist ζ z₂) · N_v(b, z₂)   (T)
```

* **State space.** `𝒦_v := (ℤ_{≥0})^{{0..2^v} × F^q}` — a finite simplicial cone.
  Everything is a nonnegative integer; **no field of characteristic 0, no
  characters, no complex numbers appear**.
* **The object `T`.** `T(N) = N ⋆ (T_ζ)_* N`, where `⋆` is convolution on the
  group `(F^q,+)` composed with the Cauchy product in the size index, and
  `(T_ζ)_*` is pushforward along `twist ζ`. `T` is **quadratic**, not linear;
  polarize to the positive bilinear `B(N,N') := N ⋆ (T_ζ)_* N'`, so `T(N) =
  B(N,N)`.
* **Lean shape [THM-shape, recommended].**
  `(Rigidity.fiber D₂ m q z).card = ∑_{a+b=m} ∑_{z₂} (Rigidity.fiber D₁ a q (z −
  twist ζ z₂)).card * (Rigidity.fiber D₁ b q z₂).card` for
  `D₂ = D₁ ∪ ζ • D₁`. Proof: `Finset.card_bij` on `M ↦ (M ∩ D₁, ζ⁻¹ • (M \ D₁))`
  plus additivity of `Ew` and `Ew (ζ • B) = twist ζ (Ew B)` — the last is
  already the content of `Rigidity`. **Unlike R9's identity this is worth
  formalizing**: no analysis, ~120 lines, and it is the program's first exact
  prize-relevant recursion.

### (a) The crystal family is invariant — exactly, in both directions [THM]

Let `s ≤ v` and let `Cry_s` be the family of unions of `μ_{2^s}`-cosets. Since
`μ_{2^s} ⊆ μ_{2^v}` acts on `μ_{2^v}` and on `ζμ_{2^v}` separately, `M ∈ Cry_s`
**iff** `A ∈ Cry_s` and `B ∈ Cry_s`. So `Cry` is an invariant subcone of `T` and
the restricted recursion is Vandermonde:

```text
        C(2^{v+1-s}, m/2^s)  =  ∑_{a+b=m}  C(2^{v-s}, a/2^s) · C(2^{v-s}, b/2^s).
```

Cited objects: `Domain/Basic.lean` `block`/`blockCount`, `Domain/Tower.lean`
`cosetFamily`/`powImage`, `Vanishing.psum_block_eq_zero` (why crystal syndromes
are `0` for `q < 2^s`), `Domain/Descent.lean` `powDescend`.

**And this invariance is precisely the obstruction of §(c)** — see R10.2.

### (b) Numerical verification [MEASURED, exact]

Implemented (`q = 3`, `p = 97`, exact `int64`, FFT convolution with integrality
assertion at `10^-3`):

```text
   μ_8  → μ_16 :  EXACT MATCH against direct census, all m = 0..16
   μ_16 → μ_32 :  ∑_z N₅(m,·) = C(32,m) for all m = 0..32; direct census
                  agreement at m = 3,4,5 (the largest enumerable)
```

and the recursion **computed `N₅(16,·)` — the fibre profile of all 601 080 390
16-subsets of `μ_32` — which direct enumeration cannot reach.** That is the
proposal's demonstrated value: it is a working machine.

### (c) The gap conjecture, stated precisely — and its exact fate [WALL]

**Statement.** Let `R_v := max_z N_v / min_z N_v` on the support and let
`d_H` be the Hilbert projective metric on `𝒦_v`. Birkhoff for the bilinear `B`:

```text
   d_H(B(x,x), B(y,y)) ≤ 2κ · d_H(x,y),     κ = tanh(Δ/4),  Δ = proj. diam of B(K,K).
```

For convolution by a strictly positive kernel `μ`, `Δ ≤ 2 log R(μ)` hence
`κ ≤ (R−1)/(R+1)`. **Contraction of the quadratic map therefore needs `2κ < 1`,
i.e. `R < 3`.** The budget statement at grid `520192` needs `max_z N ≤ 2^128`
against mean `A = 2^{−56.5}`, i.e. Hilbert distance from flat
`D ≤ ln 2^{184.5} = 127.9` nats. So the target gap value is:

> **`2κ ≤ ½` sustained over the last `L` folds, with `κ^L · D₀ ≤ 127.9` nats.**

**Fate — three independent kills, all measured.**

**(i) The Birkhoff coefficient of the raw transfer is exactly `1`.** `B(δ_{z₁},
δ_{z₂}) = δ_{z₁ + twist ζ z₂}`: the image of the cone contains boundary points,
so `Δ = ∞` and `κ = tanh(∞/4) = 1`. Convolution by a *fixed* positive kernel
contracts; convolution of two cone elements does not, because `δ ⋆ δ = δ`. And
this is not an artifact of extreme inputs: **it is exactly the crystal
invariance of §(a)** — `Cry` and the flat ray are *both* projectively fixed, and
a contraction has a unique fixed ray. **§(a) and §(c) are the same fact with
opposite signs.**

**(ii) The interior is reached only when occupancy exceeds 1 — and the prize
radius is the last grid point on the wrong side.** Measured tower (`q = 2`,
`p = 257`, `m = n/2`, exact recursion, profiles normalised):

```text
   v    n     m |    C(n,m) | occupancy C/p^q |  R = max/min |   κ    | 2κ<1 ?
   3    8     4 |        70 |        1.06e−03 |      ∞ (bdry)|  1.0   |  no
   4   16     8 |  1.287e04 |        1.95e−01 |      ∞ (bdry)|  1.0   |  no
   5   32    16 |  6.011e08 |        9.10e+03 |     1.063412 | 0.0307 |  YES
   6   64    32 |  1.833e18 |        2.77e+13 |     1.000000 | 6e−09  |  YES
   7  128    64 |  2.395e37 |        3.63e+32 |     1.000000 | ~0     |  YES
```

(The `v ≤ 4` rows are boundary by the exact integer census: at `n=16, q=3, p=97`
the support is `0.0136` of the cells, i.e. **98.6 % of cells are empty**.)

So contraction is real and, once it starts, **violent**: `R−1` falls from
`6.3e−2` to `6e−9` in one fold. The mechanism is transparent and is R9's:
in Fourier the recursion is `Ĝ_{v+1}(ξ) = Ĝ_v(ξ)·Ĝ_v(twist ζ ξ)`, so relative
Fourier coefficients *multiply* — flatness converges doubly-exponentially. The
entry condition is `occupancy = C(n,m̄)/|F|^q > 1`. At the prize:

```text
        j = 520193  ⟹  q = 4095  ⟹  occupancy = 2^{+198.5}   INTERIOR
        j = 520192  ⟹  q = 4096  ⟹  occupancy = 2^{−56.5}    BOUNDARY
```

> **The conjectured threshold `δ*_C = 520192/2^20` is exactly the occupancy-1
> threshold of the transfer cone.** R5's `−56.5 / +198.5` pair is not two
> first-moment numbers; it is the interior/boundary transition of `T`, and the
> prize point sits on the **empty-interior** side by one grid step.

**(iii) Even granting perfect contraction, the conclusion is the annealed
bound.** Contraction proves flatness, flatness gives `max ≈ mean = annealed`.
On the dense side (`q = 4095`) that reads `2^{198.5} > 2^{128}` — **false against
the budget**. So the pincer is complete: *on the sparse side the method has no
hypothesis; on the dense side its conclusion fails.* The occupancy-1 line
separating them is `δ*_C` itself.

**(iv) `2κ < 1` needs `R < 3`, and `R` is the quantity to be bounded.** Even
inside the interior the hypothesis of the Birkhoff step is a ratio bound of `3`,
while the target is a ratio bound of `2^{184.5}`. The contraction hypothesis is
strictly stronger than the conclusion.

### The honest wall-check — and it comes out NEW [important]

> **Does estimating the contraction coefficient itself need cancellation? NO.**
> Birkhoff coefficients are `tanh(Δ/4)` with `Δ` a finite `max/min` of explicit
> nonnegative entries — the hope in the charge is correct, there is no square
> root and no oscillatory sum anywhere in the estimation. **The seventh-costume
> mechanism does not reappear in the estimate.** It is replaced: positivity
> methods here die on **support** (the cone has empty interior at the prize
> point), not on cancellation. That is a different obstruction from all seven
> costumes and should be logged as such.
>
> The *payload*, however, is unchanged: what mixing computes is the mean, and
> every dead frame also computed the mean. The novelty is in the failure mode,
> not in the reach.

---

## R10.2 Max-at-zero — assessed, and it is false at the prize point

### The symmetry is real and already formalized

`M ↦ ζM` is a bijection of `m`-subsets of `μ_n` with `Ew(ζM) = twist ζ (Ew M)`,
so `N(twist ζ z) = N(z)` — this is `Rigidity`'s `X_z = X_{ζ⋆z}` verbatim. For
`q < n`, `z = 0` is the **unique** `μ_n`-fixed point (a nonzero `z` is fixed by
all `ζ ∈ μ_n` only if `n ∣ j+1` for every `j ∈ supp z`). So the question is
well-posed: is the unique fixed cell the maximum?

### The one positivity structure that does force max-at-zero — and it is L² again

Let `P := N ⋆ Ñ`, i.e. `P(z) = #{(M,M') : Ew M − Ew M' = z}`. `P` is an
autocorrelation, so **`P(0) = max_z P(z)` unconditionally, by Cauchy–Schwarz.**
But `P(0) = ∑_z N(z)² = ‖N‖₂²` — R9.4's Parseval quantity, which R9.5 priced at
`524 288` bits below what is needed. **The positivity that forces max-at-zero
exists only for the autocorrelation, and its value is the L² norm.** `N` itself
is not an autocorrelation of anything, so the argument does not transfer.
[This is the precise sense in which (A) is "the L∞ statement one wants and the
L² statement one can have".]

### The classical cousin: max-at-zero is FALSE, with an exact sign criterion [THM, computed]

`m`-subsets of `ℤ/n` with sum in `ℤ/n` have the exact Ramanujan formula
`N(s) = (1/n) ∑_{d ∣ gcd(n,m)} (−1)^{m+m/d} C(n/d, m/d) · c_d(s)` (verified
numerically for `n ≤ 16`). Since `|c_d(s)| ≤ c_d(0) = φ(d)`, **max-at-zero holds
iff every sign `(−1)^{m+m/d}` is `+1`.** For `n = 2^v`, writing `m = 2^t·u` with
`u` odd, the only negative sign occurs at `d = 2^t = gcd(n,m)` and only when `m`
is even. Hence:

```text
        classical cousin, n = 2^v :  max-at-zero  ⟺  m is ODD.
   n=16: m=1,3,5,7,9,11,13,15 → holds;  m=2,4,6,8,10,12,14 → fails
         (m=8: N(0)=809, max=810 at s=4,12;  m=2: 7 vs 8;  m=6: 497 vs 504)
        Over 3 ≤ n ≤ 18 it fails in 25 of 152 (n,m) pairs — every failure even-m.
```

**The prize's `m̄` is even** (`520192` or its complement `528384`). And the proof
mechanism does not survive the move to `F`: the cousin has a closed form because
the syndrome map is a *linear functional* of the indicator vector, so its Fourier
transform factors over an arithmetic progression of characters. Over `μ_n ⊆ F`
the transform is `∏_{x∈μ_n}(1 + Tψ(Φ_ξ(x)))` with `Φ_ξ` of degree `q` — R9's
`Em(ξ)`, which has no closed form even at `q = 1`. **Nothing of the cousin's
proof survives; only its verdict does, and the verdict is NO.**

### Over `F`: an exact dichotomy, and the prize point is on the bad side [MEASURED + THM]

Call `m` **crystal-compatible** at `(n,q)` if some `d ∣ n` has `q < d` and
`d ∣ m` (so a union of `μ_d`-cosets of size `m` exists, and it has syndrome `0`
by `psum_block_eq_zero`). Exhaustive censuses (all `p ≡ 1 mod n` up to 900 at
`n = 16, 32`; transfer-recursion checks at `p = 97,193,257,449,577`, `n ≤ 128`):

```text
   crystal-COMPATIBLE m :  N(0) = max_z N in every instance except small fields.
        n=16,q=3,m=8 : holds for all 17 primes except p=17 (6 vs 7)
        n=16,q=2,m=8 : holds for all except p=97 (6 vs 8), p=113 (6 vs 7)
        n=32,q=2,m=4 : holds for all except p=97 (8 vs 10)
        n=32..128, q=2, m=n/4, n/2, p=193..577 : holds (ratio 1.0000)
        exact int64 exception in the DENSE regime: n=32,q=3,m=16,p=97 → 870 vs 894
        ⟹ [PLAUS] true for p ≫ n; the violations are the known small-field artifact.

   crystal-INCOMPATIBLE m :  N(0) = 0 while max_z N ≥ 3 — for EVERY prime tested.
        (n,q,m) = (16,3,5),(16,3,6),(16,3,7),(16,2,6),(16,2,10),(16,4,6),(32,3,6)
        × p ∈ {97,113,193,241,257,353} : N(0) = 0 uniformly, max = 3…13.
```

**The prize point is crystal-incompatible, and this is a theorem.** At grid
`j = 520192`: `q = n−k−j = 4096`, so a crystalline witness needs block size `d`
with `q < d`, `d ∣ n = 2^20` — hence `d ≥ 2^13` — and `d ∣ m̄`. But

```text
        m̄ = 520192 = 2^12 · 127        (v₂ = 12)
        m̄ = 528384 = 2^12 · 129        (v₂ = 12)   [the complementary convention]
        2^13 ∤ m̄ in either case.
```

**No crystalline `M` exists at the prize radius** — R8.4's crystal column `0`,
now with its arithmetic reason: `520192/4096 = 127` is *odd*. (That `127` is
R2.0's ST20 rung 127 / MDS(128); `127 + 129 = 256 = n/4096`.)

> **Conclusion for (A).** At the prize instance `N(0)` carries no crystalline
> witness, and in every measured crystal-incompatible instance `N(0) = 0`
> exactly. Max-at-zero is therefore **false at the prize point in the strongest
> possible way**, and *every* multiplicative weakening — `N(z) ≤ poly·N(0)`,
> `N(z) ≤ c·N(0)`, anything of that shape — is vacuous or false there, because
> the right-hand side is `0` while the left-hand side is `≥ 1`. **[WALL, and it
> is a clean one: no estimate is involved.]**

### The minimal weaker form that survives — and where it lands

The measurement that *does* survive, and is the sharpest structural picture of
the list distribution the program has, is the **fibre-size histogram**:

```text
   n=16, q=3, m=8 :  {size 1: 12048,  size 2: 408,  size 6: 1}
                     — identical at p = 97, 193, 257 (p-INDEPENDENT)
   n=32, q=3, m=8, p=193 :
                     {1:2507520, 2:1868640, 3:859168, 4:274912, 5:77824, 6:24640,
                      7:6160, 8:1504, 9:256, 10:80, 11:64, 12:16, 13:16, 28:1}
```

**Bimodal with an isolated crystal atom and a clean spectral gap** (`2 → 6` at
`n=16`; `13 → 28` at `n=32`), the atom sitting exactly at `z = 0` with value the
crystal count (`C(4,2)=6`; `C(8,2)=28`). So the correct weakening of (A) is not
a comparison to `N(0)` but a **stratified** statement:

```text
        max_{z ∉ Z_cry} N(z)  ≤  (gas ceiling)      and      N(0) = crystal count,
```

`Z_cry := Ew(crystalline M) = {0}` for `q < d`. At grid `520192` the crystal
count is `0`, so the entire budget rests on the gas ceiling — which is **R8.4's
`annealed + crystal` shape with the crystal term provably zero**, i.e. the grand
challenge with nothing subtracted. (A) therefore reduces to the same open
statement every other route reduces to; it contributes the new, exact fact that
the crystal correction *vanishes* at the prize grid point.

---

## R10.3 Net

| proposal | exactness | fatal point | failure mode |
|---|---|---|---|
| (1) transfer operator | **exact and verified** (`8→16` all `m`; `16→32`) | cone interior requires occupancy `> 1`; grid `520192` is the last point with occupancy `< 1` (`2^{−56.5}` vs `2^{+198.5}` one step up) | **support / empty interior — NOT cancellation** |
| (2) max-at-zero | symmetry exact (`Rigidity.twist`) | `m̄ = 2^12·127` is crystal-incompatible ⟹ `N(0)` has no crystalline witness and measures `0` | **arithmetic (2-adic valuation) — NOT cancellation** |

**Three findings worth keeping independently of the two verdicts.**

1. **[THM-shape, recommend formalizing]** The fold recursion (T). Elementary,
   integer, `~120` Lean lines on top of `Rigidity.twist`; the program's first
   exact prize-relevant recursion, and a working computational machine
   (it produced the `601 080 390`-subset profile at `n = 32`).
2. **[THM]** `δ*_C = 520192/2^20` **is the occupancy-1 threshold**: `C(n,m̄)` vs
   `|F|^q` crosses `1` exactly between grid `520193` and grid `520192`. This
   *explains* R5's `−56.5 / +198.5` pair structurally and pins why every
   mixing/positivity/mean-field method must break at exactly that grid point and
   not one step earlier.
3. **[THM]** No crystalline configuration exists at the prize radius, because
   `v₂(520192) = v₂(528384) = 12 < 13`. R8.4's crystal column `0` is not a
   numerical accident; it is the oddness of `127`.

**And the meta-finding the charge asked for.** Positivity *does* survive contact
in the sense that mattered: no cancellation is needed anywhere in either
proposal, and the Birkhoff estimate is a finite ratio of explicit nonnegative
entries exactly as hoped. What does not survive is the *hypothesis*: at the
prize point the counting cone has empty interior (`98.6 %` of cells empty at
`n=16`; occupancy `2^{−56.5}` at prize scale) and the distinguished cell is
empty too. **The prize sits in the sparse regime, where every method that
computes a mean — analytic or positive — is computing the wrong functional.**

---

## R11 — OPINIONS (not results): four seeds, and what I would actually do

*Free-form, requested. Everything here is tagged `[OPINION]` unless it carries a
computation, in which case the computation is tagged normally. Novelty claims are
checked against the repo and the negative results are flagged where the repo got
there first — in three of four cases it did.*

### R11.0 One number that retires two of the four seeds

```text
        |μ_n| = 2^20        √|F| = 2^128        ratio = 2^−108
```

Every character-sum technology — Weil, Deligne, Kloosterman, Salié, Gauss/Jacobi,
vertical Sato–Tate — is calibrated to sums of length `~p` or `~√p`. **Our sums have
at most `2^20` terms in a field of size `2^256`: the trivial bound beats the Weil
bound by 108 bits.** `gauss_jacobi_expansion_of_the_moment.md` §4 already says this
in its own window ("Weil gives only `2√p` — trivial at `n ≈ √p`"); at the *prize*
instance it is 108 bits worse than where that sentence was written. This is not a
statement about the strength of any particular theorem; a **perfect** monodromy
theorem would still output `√p`-scale information about an object of size `2^20`.
[OPINION: this is the single fact that should gate all future analytic seeds.]

### R11.1 Gaussian periods / the `U(ρ)` form — the scanner's best find, and my judgment is: **mean-computer, dies on the positivity R10.2 already priced**

The scanner is right that this is the most unexploited overlap and right that
`psum_block_eq_zero` is literally a period-vanishing statement. My judgment on
`U(ρ)` specifically:

1. **The non-negativity is the one we already have.** `Σ_{u,v}|S|⁶ = (p−1)/N⁶ ·
   Σ_ρ |U(ρ)|²` is an *autocorrelation* positivity — structurally identical to
   R10.2's `P := N ⋆ Ñ`, which has `max_z P = P(0)` unconditionally and
   `P(0) = ‖N‖₂²`. In both cases the positivity is real, free, and delivers an
   `L²`-type functional. R9.5 priced that functional at `524 288` bits short.
   **Same positivity, same ceiling, different vocabulary.**
2. **It is a sixth moment, and six is provably too few.** R9.6's exact `n = 16`
   moment table: diagonal dominance survives to `t = 4`, dies at `t = 5`, and the
   moment order that would deliver the budget is `t ≈ 8192`. A sixth moment
   cannot see `‖N‖_∞`. (`THE_LARGE_VALUES_REFORMULATION.md` says the dual of
   this for its own track: "any method that controls only `max|S|` is blind to
   Conj:SA". Our problem is the mirror — any method that controls only low
   moments is blind to `Λ_max`.)
3. **Its own calibration is a small-`p` artefact.** §4 notes `N = (p−1)/n ≈ n`
   "throughout our window" and concludes the route does not trade for a smaller
   problem. At prize scale `N = (p−1)/n = 2^236` — the character group is `2^216`
   times larger than `μ_n`. It trades for a **vastly larger** one.
4. Its own §4 also flags the blocking step honestly (the quadratic phase gives
   Salié, which Hasse–Davenport does not collapse). I have nothing to add there
   except that even if it collapsed, (1)–(3) stand.

> **[OPINION]** Do not spend on `U(ρ)` for the gas ceiling. The one narrow piece
> I would endorse is the scanner's named gap — `psum_block_eq_zero` × Stickelberger
> — and *not* for the analytic reason: because R10.2 turned the live crystal-side
> question into a **valuation** statement, and Stickelberger computes valuations.
> That is seed (4)'s territory, see next.

### R11.2 Ramanujan — I **upgrade** this seed, agreeing with the scanner, and then bound how far the upgrade goes

The old dismissal (`what_math_must_be_invented.md`: "wrong group — sums live in
`F` not `ℤ/n`") was correct about *cancellation estimates* and is now aimed at a
question that no longer exists. R10.2's live obstruction is

```text
        v₂(520192) = v₂(2^12·127) = 12   <   13 = log₂ d0(4096)
```

— a pure **divisibility/support** statement, which is exactly the Ramanujan-sum
apparatus's home turf. And R10.2's classical-cousin criterion *is* a Ramanujan-sum
sign: max-at-zero holds iff every `(−1)^{m+m/d}` is `+1`, i.e. iff `m` is odd.

**But here is the ceiling on the upgrade, and I think it is decisive.** The
apparatus is the theory of the **crystal atoms** — where they sit, what their
counts are, when they cancel. At grid `520192` the crystal is **empty** (R10.2,
theorem). So Ramanujan summation is now the right language for a question that has
been *answered*, and it has no purchase on the gas, which is the entire remaining
content. [OPINION: rank it 2nd for elegance of fit, last for reach. Worth one
paragraph in the write-up, not a work item.]

### R11.3 Kloosterman — dead, and the legacy stall is not where the death is

The legacy track stalled at joint monodromy. [OPINION: that is a *proximate*
blocker, not the real one.] The real one is R11.0: at `n/√p = 2^−108`, a
completed monodromy theorem still yields nothing. "Vertical Sato–Tate" distributes
*normalised* sums of length `~p`; ours have `≤ 2^20` terms, so the normalisation
is meaningless. **I would retire the analytic half of the monodromy track and keep
only its algebraic half (Galois/`G°_geom = SL₂`), which is dimension information,
not size information, and therefore immune to R11.0.**

### R11.4 Nevanlinna — virgin territory, and I can close it in a paragraph. **Do not build it.**

The proposed analogy is correct and it is exactly why the theory is empty here.
Nevanlinna's engine is the **truncated** counting function `N₁` (counting without
multiplicity); the entire `O(1)`/defect sensitivity lives in the gap `N − N₁`,
which is ramification. The function-field Second Main Theorem *is* Mason–Stothers:
`max deg ≤ deg rad(abc) − 1`.

```text
   Our objects are the degree-m̄ divisors of X^n − 1.   p ∤ 2n  ⟹  X^n − 1 is squarefree
   ⟹ rad = id ⟹ N₁ ≡ N ⟹ every deficiency δ(a) = 0 ⟹ SMT degenerates to Singleton.
```

Singleton is already in the repo and already known tight. **So "Mason–Stothers is
empty on squarefree" was correctly aimed, not wrongly aimed** — and the reason is
`R7.5-bis` in its third costume: `μ_n` is **étale**, so there is no ramification
anywhere in the tower (the FRI fold `x ↦ x²` is étale too, `char ≠ 2`). The five-
point theorem *is* list-decoding, and its degenerate form here is exactly "two
polynomials of degree `< k` agreeing at `k` points are equal" — unique decoding.
The only way to build a finite-field Nevanlinna with content is to manufacture
ramification, i.e. wild ramification in characteristic 2 (Artin–Schreier, Swan
conductor). Our setting forbids it: `p` odd, `n ∣ p−1`. [OPINION: verdict NO, and
this closes the seed rather than deferring it.]

**Answer to (a):** none of the four touches the gas ceiling, and (1),(3) share one
kill (R11.0) while (2),(4) share another (they are crystal-side tools and the
crystal is empty at the prize radius).
**Answer to (b):** no. `N₁ ≡ N` identically; there is no `O(1)`-sensitive object to
build a theory around.

---

### R11.5 What I would actually do — and I checked, most of the *framing* is already the repo's

Before opinions, the honesty pass. **The reformulation I would have proposed is
already the program's own**: power sums are *linear* in the indicator vector, so
`H = (x^r)_{r≤q, x∈μ_n}` is a GRS parity-check matrix, `Λ` is a set of binary
weight-`m̄` vectors in one coset, pairwise differences are `{−1,0,1}` codewords of
an `[n, n−q, q+1]` code — i.e. **PTE pairs of order `q`** — so `Λ` is a
constant-weight binary code with `d ≥ q+1`. All of this is in
`coding_reframe.md`, `notes/collar_bound_and_collective_routes.md` §127,
`notes/delsarte_lp.md`, and the PTE-clique horn is `notes/pte_bridge_and_pure_products.md`
(finding X4: "per-pair in disguise; the clique horn needs a barred counting
statement"). **I claim no novelty there.** What I think I can add is three numbers
and one strategic reframing.

**(i) The budget is exactly `√|F|`.** `ε* = 2^{−128}`, `|F| < 2^256`, so
`ε*|F| = 2^128 = √|F|`. The prize asks for a list bound *at* the square-root-of-
the-field scale. [OPINION: the "√-wall in eight costumes" narrative is therefore
slightly mis-framed — the target sits *on* the √-line. What the costumes lose is
one square root of the **search space** (`2^524260`, R9.5), not of the field. The
whole game is getting the union bound onto the right space.]

**(ii) The double-vacuity window — my one-sentence answer to "why is this hard".**
Two transfer technologies, vacuous in opposite directions:

```text
   character sums need   |μ_n| ≳ √p :   2^20  vs  2^128            short by 108 bits
   height / char-0 lift  needs log₂p ≳ 21·φ(n) = 1.1×10^7 :  we have 256
                                       (p^{1/φ(n)} = 2^{0.000488} = 1.00034)
```

The second is the sharp form of `pte_bridge`'s X4. A `{−1,0,1}` difference
polynomial `c` has `c(ζ^r) ∈ ℤ[ζ_n]` with every conjugate of modulus `≤ n = 2^20`
and divisible by `𝔭`; forcing `c(ζ^r) = 0` needs `p > n^{φ(n)}`. **The prize's
field is short by a factor of 43 000 in the exponent.** The instance sits precisely
between: the field is too large for `ℂ`-combinatorics to transfer down, and too
small for algebraic geometry to say anything up. [OPINION: I would put this
sentence at the top of the paper.]

**(iii) The reframing I would actually push: STOP BEING SHARP. Burn 114 bits.**

Everyone has chased the sharp law. The right comparison is not max-vs-mean
(184.5 bits) but **max-vs-annealed-max**. The `k`-tuple union bound:

```text
   log₂ E[#{k-tuples sharing a syndrome}] ≤ Q − 56.5k − log₂ k! ,  Q = q·log₂|F| = 1 048 576
   zero at  k* ≈ 15 210     ⟹   annealed Λ_max ≈ 2^13.89 ,   budget 2^128
                            ⟹   114 BITS OF SLACK.
```

`notes/rem_extreme_value.md` (2026-07-21) explored the EV route and killed it with
two blockers. **I think both have expired, and this is my most actionable claim:**

* Its kill was *"the Poisson tail model is unsound — errors up to `2e19`, in both
  directions."* `2e19 = 2^64`. **The measured unsoundness is 50 bits smaller than
  the available slack.** That measurement kills a *sharp* EV law in a regime with
  `O(1)` slack; it does not kill a **lossy** one at prize scale. (Caveat, stated
  plainly: extrapolating a measured error from `n ≤ 64` to `n = 2^20` is not
  sound. The point is the *shape* of the argument, not the extrapolation.)
* Its other blocker was *"a union bound over cells cannot see `z=0`; any EV proof
  must treat `z=0` as a separate algebraic term."* **R10.2 discharges this at the
  prize radius**: `v₂(m̄) = 12 < 13`, so there is no crystalline configuration at
  grid `520192` at all — the separate algebraic term is provably absent, and the
  note's own precondition for a clean EV argument is met for the first time.

The concrete target I would chase:

> **`Σ_z C(N(z), k) = 0` at grid 520192 for `k = 2^128`**, by any argument allowed
> to lose `2^114`. Equivalently: no `2^128` distinct `m̄`-subsets of `μ_{2^20}`
> pairwise related by PTE-order-4096 moves. Each move has support `≥ d0(4096) =
> 8192` per side (`Domain/Basic.lean` `d0`), and the annealed count of even *one*
> anchored such pair is `2^{−46}`, maximised at `s = m̄(n−m̄)/n = 262 128` — **the
> same 262 128 as `QuantizedMoment.prize_threshold`.** Room per pair: 46 bits.
> Pairs to kill: `2^128`. Lossy budget: enormous.

**(iv) The variable I think the theorem is stated in.** At the prize,
`q = 4096 = n/log₂|F|` exactly (R5's sliver law `n·H₂(δ_cap)/log₂|F| ≈ n/256`), and
`d0(q) = 8192 = 2q`. The whole instance is parameterised by the single ratio
`n/log₂|F|`. [OPINION: if a clean theorem exists it will read `Λ_max ≤ f(n/log₂|F|)`,
not a two-variable statement in `n` and `|F|`. Nobody has looked for it in that
variable.]

### R11.6 What I think the answer is

**`δ* = the capacity grid point 520192`; the conjecture is TRUE; and the true
`Λ_max` there is around `2^14`, not `2^128`.** [OPINION, confidence: high on
"true", moderate-high on the size.]

Reasoning, in the order I actually weight it:

1. The only known mechanism that beats the annealed count is the crystal, and it
   is **arithmetically absent** at that radius (R10.2, theorem). Every measured
   histogram is (chance bulk) ⊔ (one crystal atom) with a clean gap, `p`-independent
   (`{1:12048, 2:408, 6:1}` at `n=16` for `p = 97,193,257`). Remove the atom and
   what is left is the bulk.
2. Gas coincidences require PTE-order-4096 moves; the annealed count of one is
   `2^{−46}`; my char-0 2-power PTE rigidity says **no** non-coset 2-power PTE
   family exists over `ℤ[ζ]`. The only door is a mod-`p` accident, and R11.5(ii)
   is exactly why we cannot close that door — but "we cannot rule it out" is not
   evidence that it happens.
3. R2.12's `2^121` slack, R9.6's `t = 8192`, and R11.5(iii)'s `k* ≈ 15 210` are
   three independent estimates all landing at `2^{13}–2^{14}`, from three unrelated
   directions. That coherence is the strongest evidence on the board.

**What would change my mind:** a non-crystalline PTE-order-`q` family in `μ_{2^v}`
with more than the annealed number of members, at *any* scale. The `n = 16` census
shows none. That is the one experiment I would run next if I could run only one —
and it is cheap: enumerate PTE-order-`q` pairs in `μ_{2^v}` for `v = 5,6,7` and
`q` just below `d0`, and check whether the count ever exceeds `C(n,s)²/|F|^q`
by more than the crystal term. If it does, the whole `δ*_C` conjecture is in
danger and we would have found the mechanism. If it does not — and I expect it
does not — that is the first direct evidence for the gas ceiling itself rather
than for the absence of a proof of it.

---

## R12 — the anchored derivation, and a correction that voids my own R11

**Read R12.0 before acting on anything in R11 or on the R12 brief.**

### R12.0 RETRACTION: there is no 114-bit budget. The margin is **4.83 bits**. [CORRECTION]

R11.5(iii) claimed the annealed extreme value gives `Λ_max ≈ 2^13.9` against a
`2^128` budget, hence "114 bits of slack", and R11.6 predicted the truth is
`≈ 2^14`. **Both are wrong, and the repo already contained the refutation.**

`Proxigap/Domain/GDCeiling.lean` exhibits, machine-checked, a family at **exactly
the prize radius `j = 520 192`** — `Smooth.antiFamily` at `m = 4096, t = 64,
r = 2t+1 = 129`, agreement `528 384`, radius `n − m·r = 520 192` — of size

```text
        C(n/(2m) − 1, t)  =  C(127, 64)  ≈  2^123.17 .
```

So `Λ_max(520192) ≥ 2^123.17`, unconditionally and already proved. Against the
`2^128` budget the true margin is

```text
        128 − 123.171  =  4.829 bits          (a factor of 28.4, not 2^114).
```

Consequences that must propagate:

* **R11.5(iii) "burn 114 bits" is dead.** The strategy was predicated on an
  arithmetic error of 109 bits.
* **R11.6's prediction `Λ_max ≈ 2^14` is wrong by 109 bits.** The correct
  conditional answer is `2^123.17` (R12.2). The three "independent" estimates I
  cited as coherent (`2^121`, `t = 8192`, `k* ≈ 15 210`) were coherent with each
  other and wrong together: they all estimate the *generic/gas* population and
  none of them sees the block family.
* **R10.2's conclusion was mis-drawn.** "No crystalline `M` at `j = 520192`
  (`v₂(m̄) = 12 < 13`)" is *true* — no `M` of size `520192` is a **union** of
  `μ_{8192}`-blocks. But the fibre count is governed by how many blocks `M`
  **contains**, not by whether `M` *is* a union of them. `520192 = 8192·63 +
  4096`: `M` holds 63 whole blocks and a `4096`-point defect. The crystal is not
  absent at the prize radius; it is **fractional**, and `63.5` blocks is exactly
  what produces `C(127,64)`.
* **The R12 brief's instruction "the 114 bits as the total loss budget across all
  three" must be re-issued with `4.83` bits.** Every method named in it —
  Chen–Stein, Poisson/negative-association, stratified unions — has relative
  error far exceeding a factor of 28. See R12.5.

### R12.1 The anchor identity — exact, and it is the right handle [THM-shape]

For `M` with `E_q(M) = z`, partners are `M' = (M∖A) ∪ B` with `A ⊆ M`,
`B ⊆ M^c := μ_n ∖ M`, `|A| = |B| = t`, and `E_q(M') = z ⟺ E_q(A) = E_q(B)`.
Hence exactly

```text
   Λ_max = 1 + max_{M ∈ layer} P(M),   P(M) = Σ_{t≥1} #{PTE_q pairs (A,B) : A ⊆ M, B ⊆ M^c}
         = 1 + max_M Σ_t ⟨α_t^M , β_t^M⟩,   α_t^M(z)=#{A⊆M,|A|=t,E=z},  β likewise on M^c.
```

Two exact identities follow, both worth formalizing:

```text
   Σ_{M} P_t(M)  =  |Π_t| · C(n−2t, m̄−t)            (Π_t = all PTE_q pairs of half-size t)
   Σ_z N(z)²     =  C(n,m̄) + Σ_t |Π_t| · C(n−2t, m̄−t)
```

The second says **the two-replica count *is* the PTE census, weighted** — so
R11's "one experiment I would run" is not heuristic calibration, it measures
`‖N‖₂²` exactly. And note `avg_M P(M) = ‖N‖₂²/‖N‖₁ − 1` while
`max_M P(M) = ‖N‖_∞ − 1`: **the anchor relocates the L¹→L^∞ gap into a
mean-vs-max gap over the layer; the mean is the L² datum Parseval hands us
free.** That relocation is the whole content — it is not new information, but it
is a *different* quantifier, and R12.2 exploits it.

### R12.2 The anchored partner classification — Theorem P's mechanism, with the cyclotomic invariant [THM in char 0; conditional at char p]

`notes/formula11_W_bound.md` Theorem P is the correct template: **anchor at one
configuration, decompose the partner set by an algebraic invariant, bound each
piece.** Its invariant is the square class (`≤ 4` pieces, `partners ≤ 4(F_U−1)`).
The invariant for `m`-subsets — the brief's "open choice" — is **cyclotomic**, and
it does not merely stratify the partner set, it *classifies it completely*.

**Rigidity (char 0) [THM].** Let `c = 1_A − 1_B ∈ {−1,0,1}^{μ_n}` with
`p_r(A) = p_r(B)` for `r = 1..q`, `n = 2^v`. Writing `c(Y) = Σ c_i Y^i`,
`c(ζ^r) = 0` for `r ≤ q` forces `Φ_{2^s} ∣ c` for every
`s ∈ {v − v₂(r) : r ≤ q}` `= {v−⌊log₂q⌋, …, v}`. Telescoping,

```text
   (Y^n − 1)/(Y^{D} − 1) ∣ c ,   D := d0(q) = 2^{⌊log₂ q⌋+1}     ⟹   c_i = c_{i mod D'},
```

with `D' = n/D` blocks — i.e. **`c` is constant on the `B := n/D` cosets of
`μ_D`, so `A` and `B` are unions of `μ_D`-blocks.** This is the repo's
`PTE.TWOPOWER.RIGIDITY` and the `d0` of `Domain/Basic.lean`.

**Evaluation under rigidity [THM, given H].** Let `j_M` = number of whole
`μ_D`-blocks inside `M`, `j_c` = number inside `M^c`. Every block-pair swap is a
valid partner (`p_r(block) = 0` for `r < D`), and by Vandermonde

```text
   P(M) = Σ_{j≥1} C(j_M, j) C(j_c, j) = C(j_M + j_c, j_M) − 1 ,
   Λ_max = max C(j_M + j_c, j_M) = C(B, ⌊m/D⌋) if D ∣ m,  else  C(B − 1, ⌊m/D⌋).
```

**This formula is already in the repo, machine-checked, as
`ClassCeiling.card_le_choose_d0`: `#(fibre ∩ 𝔊_E) ≤ C(blockCount(d0 q) − 1,
m / d0 q)`.** I claim no novelty for the formula. **What the anchored derivation
adds is the quantifier**: `ClassCeiling` bounds the fibre *intersected with the
class* `𝔊_E`; the anchored argument classifies the **moves** rather than the
**members**, so under rigidity it bounds the **whole** fibre. That missing
quantifier is exactly the open half of `R2.MDS128.ONE.RUNG` (`gd ≥ 127`).

**Validation — the formula matches every large-`p` sparse-regime measurement I
have** (R10's censuses), with no fitted parameter:

```text
   (n,q,m)      D=d0(q)  B    ⌊m/D⌋ s   predicted        measured Λ_max
   (16,3,8)      4       4     2    0   C(4,2)=6         6   (p=97,193,257 — all)
   (16,3,4)      4       4     1    0   C(4,1)=4         4
   (16,3,5)      4       4     1    1   C(3,1)=3         3   (all 5 primes)
   (16,2,6)      4       4     1    2   C(3,1)=3         3   (p=193,241)
   (16,2,10)     4       4     2    2   C(3,2)=3         3   (p=193,241)
   (16,4,8)      8       2     1    0   C(2,1)=2         2
   (16,5,8)      8       2     1    0   C(2,1)=2         2
   (32,3,4)      4       8     1    0   C(8,1)=8         8
   (32,3,8)      4       8     2    0   C(8,2)=28        28  (p=193)
   (32,3,6)      4       8     1    2   C(7,1)=7         7   (p=193,353)
```

Exceptions are exactly the known small-field gas (`p = 97, 113, 17`) and the
dense regime (`n=32,q=3,m=16`, occupancy `658`). **Eleven exact hits at large `p`
is strong evidence that rigidity survives mod `p` in the sparse regime** — i.e.
evidence for H, which is the only remaining gap.

**At the prize, and why `δ*_C` is where it is [the mechanism]:**

```text
   j = 520192 : q = 4096 = 2^12  ⟹ D = d0(q) = 8192, B = 128, 520192 = 8192·63+4096
                ⟹ Λ_max = C(127,63) = C(127,64) = 2^123.171   ≤ 2^128   HOLDS (4.83 bits)
   j = 520193 : q = 4095 < 2^12  ⟹ D = 4096,        B = 256, 520193 = 4096·127+1
                ⟹ ceiling C(255,127) = 2^250.673            > 2^128   FAILS
```

> **`δ*_C = 127/256` is a 2-adic jump in `d0(q)`.** At `j = 520192` the syndrome
> depth `q = n−k−j` is *exactly* `2^12`, so the smallest admissible block is
> `2^13`; one step further and `q` drops below `2^12`, the block halves, the
> block count doubles, and the ceiling squares. That is a **structural** reason
> for the grid point, not a first-moment coincidence, and it reproduces R5's
> `−56.5 / +198.5` pair and R8.4's `250.67` entry. (Honest: at `520193` this is a
> *ceiling*; `GDCeiling.lean`'s attaining witness sits at `j = 522240`. Sharpness
> strictly between `520193` and `522240` is not established.)

**Correction to R8.4's table.** Its crystal column used `c = n−k−j+1 = 4097`,
which does not divide `2^20`, and read `0`. The admissible block size is
`d0(q) = 8192` — cyclotomic telescoping over a 2-group permits only 2-power
periods — and the entry is `C(127,64) = 123.17`. R8.4's "annealed + crystal"
shape is therefore right *and* nontrivial at the prize point: `−56.5` (annealed)
`+ 123.17` (crystal) `≈ 123.2 < 128`, with the correct margin.

### R12.3 The annealed anchored profile (brief item 1) [computed]

`f(t) := log₂C(m̄,t) + log₂C(n−m̄,t) − q·log₂|F|`, and `avg_M P_t(M) = 2^{f(t)}`:

```text
   t* = m̄(n−m̄)/n = 262 128 = 2^18 − 16     (= QuantizedMoment.prize_threshold)
   f(t*) = −65.818 ,  effective width 2^9.33 = 642 values of t
   Σ_t 2^{f(t)} = 2^{−56.492}              — reproduces R5's annealed −56.49 EXACTLY
   f(2049) = −1 009 908  (BCH floor 2t ≥ q+1) ;  f(8192) = −926 837
```

So the generic/anchored population is annealed-dead everywhere, the dominant
half-size is the *typical* half-symmetric-difference `t*`, and the small-`t`
(rigidity-floor) region contributes nothing. **The `2^123.17` therefore comes
entirely from the block family, at `t = 8192j` — a measure-zero sliver of the
`t`-profile that the annealed integral cannot see.** That is the precise sense in
which every mean-computing method missed it.

### R12.4 Where worst-case anchored is, and is not, the original problem (item 2)

* **Cauchy–Schwarz on `⟨α,β⟩` reproduces the `√`-wall exactly.**
  `⟨α,β⟩ ≤ ‖α‖₂‖β‖₂ ≈ √(C(a,t)C(b,t)) = 2^{524 255}` at `t*`. Costume one again.
* **Alignment/`L^∞` bound is vacuous.** `⟨α,β⟩ ≤ C(a,t)·max_z β(z)` gives
  `2^{520 159}` even at `max β = 1`.
* **The needed statement is decorrelation**: `⟨α,β⟩ ≤ 2^{4.83}·ΣαΣβ/|F|^q`. With
  the corrected margin this is nearly *exact* decorrelation — there is no lossy
  version.
* **It is NOT circular.** The feared circular term is `t = m̄` (`P_{m̄}(M)` is the
  same problem on the punctured domain `M^c`); it is annealed-dead by
  `987 514` bits. The genuine content is the block sliver, which rigidity
  resolves exactly.
* **So worst-case anchored = `N_sp` and nothing else.** Under rigidity the answer
  is `C(127,64)` exactly; the entire residue is the *sporadic*, genuinely
  characteristic-`p` partner population `N_sp` — the brief's item (1), and I
  agree it is now the central object. **Its budget is `2^{4.83} = 28.4×` the
  block count, not "poly vs exponential".** That is a far sharper target than
  `rem_extreme_value.md` §15/§16/§19.3 could state, and the anchored framing
  gives it a fixed-`M` form: `N_sp(M) = #{non-block PTE_q pairs anchored at M}`.

At `w = Θ(n)` (item 2), the stratified short-orbit union collapses under
rigidity: **every stratum is a `μ_D`-block stratum for a single `D = d0(q)`**, so
the union over `d ∣ n` is one term, not a family. Without rigidity the union is
`N_sp` again.

### R12.5 Conservation, negative dependence, Chen–Stein (item 3) — dead on a 4.83-bit budget

`Σ_z N = C(n,m̄)` gives `max ≤ Σ`: vacuous. Orbit constancy (`Rigidity.twist`)
reduces the cell count by `log₂ n = 20` bits against `1 048 576`: negligible.
Moment convexity up to order 2 gives at best `√(Σ N²)`: the wall.

**Chen–Stein and every Poisson/negative-association device is now excluded by
arithmetic, not by taste.** Their output is a total-variation or relative error;
the budget admits a multiplicative factor of `28.4` on a quantity of size
`2^{123}`. `rem_extreme_value.md` §8.2 measured plain-Poisson unsoundness at up
to `2e19 = 2^64`; Chen–Stein improves the *dependence* handling, not by 59 bits.
And `reciprocals_occupancy_fermat_catalan.md`'s warning is now exactly on point:
**naive occupancy predicted `2^{13.9}` here and the truth is `2^{123.17}` — the
documented mistake pattern reproduced at 109 bits.** I made it in R11; it should
be logged as a second instance.

**Conjecture C, formalized and evaluated.** "argmax is crystal-orbit" is not a
lemma but a *definition* unless a gas ceiling is supplied — and R12.2 shows the
useful form is different: **argmax is `block-rich`**, i.e. the extremal `M` is
`63` whole `μ_{8192}`-blocks plus a `4096`-point defect confined to a single
block (`4096 = q = n/log₂|F|` exactly — R5's sliver width). That is a sharp,
falsifiable structural prediction and the census can test it directly.

### R12.6 Ninth-failure-mode candidates, named in advance [WALL-CHECK]

1. **Degree.** `P(M) = Σ_π 1[A(π) ⊆ M, B(π) ∩ M = ∅]` is a polynomial of degree
   `2t ≈ n/2` in the layer variables. Every concentration technology on the
   Johnson scheme (hypercontractivity, log-Sobolev, bounded differences) is
   exponential in the degree. **Not cancellation (costumes 1–7), not support
   (R10's eighth): DEGREE.** This is my ninth candidate.
2. **Margin.** With `4.83` bits, any method whose error is a *relative* constant
   worse than `28` is excluded a priori. This retires an entire class (all
   probabilistic approximations) on arithmetic alone — a tenth mode: **the
   problem is TIGHT, and tight problems admit no approximate method.**
3. **Quantifier.** `ClassCeiling` bounds `fibre ∩ 𝔊_E`; removing `∩ 𝔊_E` is
   exactly `N_sp = 0`. Any argument that silently drops the class restriction is
   assuming the conclusion.

### R12.7 What the census should record (requested)

Priority order, all at `v = 5,6,7` and `q` straddling a power of two:

1. **`Λ_max` vs `C(B−1, ⌊m/D⌋)` with `D = d0(q)`** — the R12.2 formula. Record
   the *ratio*, not just the values; the prize needs it `≤ 2^{4.83}`.
2. **`N_sp(M) := P(M) − (block-swap count)` for the argmax `M`** — the sporadic
   partner count, anchored. This is now the central open quantity.
3. **The block profile of the argmax `M`**: `j_M`, `j_c`, and whether the defect
   is confined to one block (tests the R12.5 structural prediction).
4. **`|Π_t|` split into block-pairs and sporadic pairs**, by half-size `t` — this
   measures `Σ_z N²` exactly (R12.1) and isolates `N_sp` at the pair level.
5. **The `p`-dependence of the sporadic fraction** — does `N_sp/block-count → 0`
   as `p/n → ∞`? The `p = 97 → 193` transitions in my data say yes; a growth law
   in `log p / log n` is what H needs.
6. `Σ_z N³` (for `Var_M P`) — cheap once the census exists, and it prices the
   degree-mode of R12.6.

**Net.** The brief's target is right and its budget was wrong because I supplied
the wrong number. The anchored route is live, it is Theorem P's mechanism with a
cyclotomic invariant, it reproduces `ClassCeiling`'s formula with the class
restriction *removed*, it explains `δ*_C` as a 2-adic jump in `d0(q)`, and it
reduces the prize to a single statement: **PTE-order-`q` rigidity mod `p`, with
`28.4×` of slack.**

### R12.5 The census verdict (2026-07-29) — first direct evidence FOR the gas ceiling

Consolidated verdict of the PTE-pair census (v5 complete, v6 complete, v7
partial: q1 done, q2/q3 still computing; primes 97/193/257/641, spot-checks
at 449/577/12289). Corpus: `CENSUS.GAS.VERDICT`, `FRENKEL.KNEE.JOIN.NOT.RATIO`.

**(a) The anchored formula, with the +1, is EXACT in every clean cell.**
The zero-syndrome bucket always contains precisely the `B = n/D` pure-block
subsets (12/12 spot-checks, zero sporadics in the zero bucket), so the
correct conditional ceiling is `Λ_max = C(B−1, ⌊t/D⌋) + 1` — and the
measured `Λ_max` HITS it exactly in every cell except one. This upgrades
R12's 11/11 validation to ~20/20 with the convention pinned. (One
transcription slip in the builder's verdict table — v5_q3_t4 row said 4/4,
checkpoint and independent arithmetic say 8/8 clean — verdict unaffected,
checkpoint numbers are authoritative.)

**(b) The single real excess fails all three mechanism tests.** v5_q2_t4
at p=97: `Λ_max = 10` vs `8`, +2 carried by 62 sporadic pairs at a
non-block argmax. It (i) dies by p=193 and stays dead through p=12289
(empirical trend — NOT adjudicated by `histBound`, whose crude explicit
form 2^48 is far above all tested primes); (ii) quotients to dust under
the full `AGL(1, ℤ/32)` (order 512): 31 orbits of size exactly 2, the
trivial swap — no hidden operator among twist/Galois/reflection; (iii) is
0/62 homometric — no factor-swap mechanism, all pairs band-limited-only
accidents (orchestrator-verified on a sampled pair: syndromes equal mod
97, char-0 differences nonzero, difference multisets unequal). Three
independent diagnostics, one conclusion: **accidental low-p gas.**

**(c) The annealed model is an unbiased noisy heuristic** — z-scores
scatter −14..+12 with no systematic sign across 20 cells. It prices means;
it does not see the lattice; both facts as expected.

**(d) The Frenkel knee is NOT ratio-law.** The sporadic-fraction crossover
at fixed t is real (0.9999 → 0 across q at v5, t=8, endpoint q = t−1
Newton-forced) but the deciding cell v6_q3_t4 (also q = t−1!) stays at
0.99 sporadic — same ratio, different D, opposite behavior. Fold-rate law
(knee at q/t = 1/2) FALSIFIED; join-threshold law (d0(q) = 2q) consistent.
**Open puzzle for the theory side**: q = t−1 collapses sporadics
completely at (n=32, t=8) and not at all at (n=64, t=4), though Newton
forces e₁..e_{t−1} in both — and the naive norm-size story predicts the
opposite ordering (more roots = bigger norms = more accidents, yet the
big-t cell is the clean one). Something structural — B, or n/t — controls
the collapse, and whatever it is, it is a piece of the rigidity mechanism.

**Standing:** by the census-request contract, *no excess = first direct
evidence for the gas ceiling*. That is the outcome, at every tested scale,
modulo the two v7 cells still computing. The mod-p PTE rigidity statement
(§R12.3) remains THE statement; the census now backs it with a clean
sweep, a pinned convention, three independent null diagnostics on the only
candidate counterexample, and one new structural puzzle whose answer would
be mechanism-grade information.

---

## R13 — the sporadic collapse criterion: row-simultaneity, and it is the capacity condition

*Answers `FRENKEL.KNEE.JOIN.NOT.RATIO`. Checked against all 20 completed census
cells (`pte_pair_census_CHECKPOINT.json`). Script: `experiments/r13_collapse_criterion.py`.*

### R13.1 The criterion [THM-shape heuristic, 20/20 against census]

A sporadic PTE pair `(A,B)`, `|A|=|B|=t`, disjoint in `μ_n`, needs
`p_r(A) ≡ p_r(B)` for **all** `q` rows simultaneously. Pricing each row at `1/p`:

```text
        A(n,t,q,p)  :=  C(n,t) · C(n−t,t) · p^{−q}        [ordered disjoint pairs]

        COLLAPSE (zero sporadics)   ⟺   A < 1   ⟺   q·log₂p  >  log₂[C(n,t)C(n−t,t)]
```

Equivalently, with the **critical field exponent** `π*(n,t,q) :=
log₂[C(n,t)C(n−t,t)]/q`: sporadics survive iff `log₂p < π*`.

**Measured against every completed cell** (`obs/A` = observed sporadic ordered
pairs divided by the model):

```text
 cell         p     q  t   B |  model A     log2A |   observed |  obs/A | frac obs / pred
 v5_q1_t2    97     1  2  16 |     2224     11.12 |       1984 |  0.892 | 0.8921 / 0.9026
 v5_q1_t2   193     1  2  16 |     1118     10.13 |        832 |  0.744 | 0.7761 / 0.8233
 v5_q2_t4    97     2  4   8 | 7.825e+04     16.26 |      78400 |  1.002 | 0.9993 / 0.9993
 v5_q2_t4   193     2  4   8 | 1.977e+04     14.27 |      19264 |  0.975 | 0.9971 / 0.9972
 v5_q3_t4    97     3  4   8 |    806.7      9.66 |        736 |  0.912 | 0.9293 / 0.9351
 v5_q3_t4   193     3  4   8 |    102.4      6.68 |         64 |  0.625 | 0.5333 / 0.6465
 v5_q4_t8    97     4  8   4 | 8.738e+04     16.42 |      87120 |  0.997 | 0.9999 / 0.9999
 v5_q4_t8   193     4  8   4 |     5575     12.44 |       4544 |  0.815 | 0.9974 / 0.9979
 v5_q5_t8    97     5  8   4 |    900.8      9.82 |       1264 |  1.403 | 0.9906 / 0.9869
 v5_q5_t8   193     5  8   4 |    28.89      4.85 |         96 |  3.323 | 0.8889 / 0.7065
 v5_q7_t8    97     7  8   4 |  0.09574     −3.38 |          0 |  0.000 | 0.0000 / 0.0079
 v5_q7_t8   193     7  8   4 | 7.756e−04    −10.33 |          0 |  0.000 | 0.0000 / 0.0001
 v6_q1_t2   193     1  2  32 | 1.975e+04     14.27 |      18816 |  0.953 | 0.9499 / 0.9522
 v6_q1_t2   257     1  2  32 | 1.483e+04     13.86 |      13952 |  0.941 | 0.9336 / 0.9373
 v6_q2_t4   193     2  4  16 | 8.318e+06     22.99 |    8324928 |  1.001 | 1.0000 / 1.0000
 v6_q2_t4   257     2  4  16 | 4.691e+06     22.16 |    4681536 |  0.998 | 0.9999 / 0.9999
 v6_q3_t4   193     3  4  16 |  4.31e+04     15.40 |      42432 |  0.985 | 0.9944 / 0.9945
 v6_q3_t4   257     3  4  16 | 1.825e+04     14.16 |      19264 |  1.055 | 0.9877 / 0.9870
 v7_q1_t2   257     1  2  64 | 2.491e+05     17.93 |     246016 |  0.988 | 0.9839 / 0.9841
 v7_q1_t2   641     1  2  64 | 9.986e+04     16.61 |      96256 |  0.964 | 0.9598 / 0.9612
```

> **`A < 1` ⟺ zero sporadics: 20/20.** The sporadic *fraction* is predicted by
> `A/(A + n_block)` to 3 decimals in 17/20 cells. Deviations of `obs/A` from 1
> are largest exactly where `A` is smallest (`A = 28.9 → obs 96`): **small-count
> noise, not structure.** This disposes of the brief's angle (2) — the row
> constraints are effectively independent; the resultant-ideal dependence is a
> bounded `O(1)` correction, and it shrinks as `A` grows.

### R13.2 The Frenkel puzzle, resolved: the norm story priced one row, the truth is `q` rows

At `q = t−1` the three puzzle cells are not "same forcing, opposite outcome" —
the amount of forcing is `q = t−1`, which **grows with `t`**, while the candidate
supply `C(n,t)C(n−t,t)` grows only like `n^{2t}/t!²`:

```text
   n=32, t=8, q=7  :  log₂A = −3.38 (p=97), −10.33 (p=193)   →  ZERO      ✓ observed 0
   n=32, t=4, q=3  :  log₂A = +9.66 (p=97), +6.68 (p=193)    →  abundant  ✓ 0.93 / 0.53
   n=64, t=4, q=3  :  log₂A = +15.40 (p=193), +14.16 (p=257) →  abundant  ✓ 0.99
```

**The naive norm-size intuition was backwards because it priced a single row.**
Larger `t` does give larger per-instance norms — but at `q = t−1` it also demands
*seven* simultaneous divisibilities instead of *three*, and `p^{−(t−1)}` beats the
polynomial growth of the candidate count. Collapse threshold in `t` at `q = t−1`:

```text
        n =  32 : first collapse at t = 8   (p = 97,193,257,641)
        n =  64 : t = 16 (p ≤ 257), t = 8 (p = 641)
        n = 128 : t = 32 (p ≤ 257), t = 16 (p = 641)
        n = 256 : t = 64 (p ≤ 257), t = 32 (p = 641)
```

**Answer to angle (3): the knee is neither the fold-rate ratio nor the join
threshold `d0(q) = 2q`.** The two puzzle cells have *identical* join structure —
`D = d0(t−1) = t` in both `(32,8)` and `(64,4)` — and opposite outcomes. `d0`
governs which `t` are **block**-realisable (`t = D·j`); the criterion governs the
**sporadic** supply, and it is a joint condition on `(n, t, q, log p)`. Fixing any
one ratio necessarily fails; that is why both proposed laws did.

### R13.3 Closed forms — and the anchored criterion **is** the capacity condition [the real result]

Both maxima have clean closed forms.

**Global** (all pairs in `μ_n`): `C(n,t)C(n−t,t)` is the trinomial
`multinomial(n; t,t,n−2t)`, maximised at `t = n/3` with value `n log₂3 − O(log n)`.

```text
        π*_global  =  (n/q) · log₂ 3 .
```

**Anchored** (pairs a *single* `M` of size `m̄ = δn` can use: `A ⊆ M`, `B ⊆ M^c`):
`C(m̄,t)C(n−m̄,t)` is maximised at `t* = m̄(n−m̄)/n` with value
`m̄H₂(1−δ) + (n−m̄)H₂(δ) = n·H₂(δ) − O(log n)`. Hence

```text
        π*_anch  =  (n/q) · H₂(δ)          and       COLLAPSE  ⟺  q·log₂|F| > n·H₂(δ).
```

> **`q·log₂|F| > n·H₂(δ)` with `q = n−k−j` is precisely the `q`-ary capacity /
> first-moment condition that defines R5's `δ_cap`.** So the anchored sporadic
> collapse criterion is *not a new inequality*: it is R5's annealed condition,
> re-derived from the PTE-pair side. This is the **third independent derivation
> of `δ*_C = 127/256`** — after R5's first moment and R12.2's `d0(q)` 2-adic
> jump — and the first that explains it as a statement about *sporadic partners*
> rather than about codeword counts.

### R13.4 What it predicts at the prize point — and the brief's hope is half right [CORRECTION]

`n = 2^20`, `q = 4096`, `m̄ = 520192`, `log₂|F| = 256`:

```text
  GLOBAL  : π*_global = (2^20/4096)·log₂3 = 405.75  >  256  ⟹  NO collapse.
            log₂ A_global = 1 661 933 − 1 048 576 = +613 357 .
            There are ≈ 2^613357 sporadic PTE-4096 pairs in μ_{2^20}.
            Global collapse would need |F| ≥ 2^406 — short by 150 bits.

  ANCHORED: π*_anch = (2^20/4096)·H₂(127/256) = 255.98393  <  256  ⟹  COLLAPSE.
            log₂ A_anch(t*) = −65.818 at t* = 262 128 ;  Σ_t A_anch(t) = 2^−56.492
            (reproducing R5's −56.49 exactly).
            Margin in the exponent: 0.01607 — a relative 6.3×10^−5.
```

> **The brief's "if (1) holds, sporadics at the prize point are DEAD for free" is
> TRUE anchored and FALSE globally, and it is not "astronomically" dead — it is
> dead by 56.5 bits on a 1 048 576-bit ledger.** Sporadic pairs exist in
> profusion (`2^613357`); they are simply spread so thinly that the *average*
> `m̄`-set anchors `2^{−56.5}` of them. **The prize parameters sit on the
> knife-edge of the anchored criterion**, which is the same knife-edge R5 already
> named (`prize_annealed_tolerance_lt_one`, `n(δ_cap−δ*_C) = 0.18 < 1`).

**How the gas-ceiling argument sharpens.** Against the exact block term:

```text
        block (exact, R12.2)      C(127,63) = 2^123.171
        sporadic, anchored, mean            = 2^−56.492
        MEAN-LEVEL MARGIN                   = 179.66 bits
```

So the 4.83-bit total budget of R12.0 is *entirely* consumed by the block term,
which is exact and not an estimate; the **sporadic** term has 179.7 bits of
headroom at the mean. The remaining gap is unchanged in kind — mean versus
worst-case `M` — and R12.6's mode 1 (degree) and mode 2 (tightness) still gate it.
But the target is now quantitative and one-dimensional: **show that no single
`m̄`-set anchors more than `2^{179.7}` times the mean sporadic count.**

### R13.5 Falsifiable predictions for the two cells still computing

```text
   v7_q2_t4  p=257 : log₂A = 30.50  →  ≈ 1.52e9 sporadic ordered pairs  (ABUNDANT)
   v7_q2_t4  p=641 : log₂A = 27.86  →  ≈ 2.44e8                          (ABUNDANT)
   v7_q3_t4  p=257 : log₂A = 22.49  →  ≈ 5.90e6                          (ABUNDANT)
   v7_q3_t4  p=641 : log₂A = 18.54  →  ≈ 3.80e5                          (ABUNDANT)
```

with sporadic fractions `≈ 1 − n_block/A`, i.e. `> 0.999` in all four. A zero, or
a fraction below `0.99`, falsifies R13.1. **The first collapse reachable by the
census at `n = 128` is `t = 32` (`p ≤ 257`) or `t = 16` (`p = 641`)** — worth a
targeted cell, since it would test the criterion where it predicts *zero* rather
than where it predicts abundance.

### R13.6 Wall-check

The criterion is a heuristic count, not a theorem: it prices each row at `1/p`
and the census shows that pricing is accurate to `O(1)`. Turning it into a bound
needs an upper estimate for `#{(A,B) : all q rows agree}`, which is a point count
on the PTE variety mod `p` — and by R11.0 (`|μ_n| = 2^20 ≪ √|F| = 2^128`) no
character-sum technology can supply it. **So R13 predicts correctly and proves
nothing**, which is exactly the status the census verdict already assigned to the
annealed model (R12.5(c)); the advance is that the *sporadic* population now has
the same one-line law as the rest, its knee is explained, and its prize-point
value is pinned at `2^{−56.5}` anchored with a 179.7-bit margin under the block term.

### R12.6 Anchored.lean lands, and the "+1" dissolves by Pascal (2026-07-29)

`Anchored.lean` (c4fb31f, verified: build 3363 green, standard axioms)
machine-checks the move classification — `RigidPair` (both symmetric-
difference halves are block unions) ⟹ a fibre is determined by its
`fullBlocks` set ⟹ `card ≤ C(B−1, j)` — and chains it through the sliver:
**`rigidity_implies_prize : Λ ≤ C(127,64)+1 → Λ < 2^128`, with factor-16
slack** (the sliver gives 2^4·C(127,64) < 2^128, so the hypothesis need
not be tight). The composite-move subtlety lands entirely in the
hypothesis (RigidPair quantifies over all same-syndrome pairs), which is
exactly why the quantifier upgrade is free. THE one hypothesis left is
`RigidPair` at char p — Crystal's char-0 conclusion transplanted. The
module proves that this single hypothesis suffices for the grand list
challenge: THE statement is now the ONLY statement, machine-checked.

**The census "+1" puzzle, resolved (orchestrator, against the
formalizer's non-rigid-member hypothesis).** The formalizer noted its
ceiling is `C(B−1, j)` while the census hits `C(B−1, ⌊t/D⌋) + 1`, and
proposed a non-rigid member at the top of each fibre. Not needed: the top
fibre is the PURE-BLOCK fibre (the zero-syndrome bucket = all block
unions), where `hpart` (some block partial in every member) FAILS and the
un-decremented count `C(B, j)` applies — all members pairwise rigid, no
anomaly. Every completed census cell has `j = ⌊t/D⌋ = 1`, where Pascal
collapses the two readings: `C(B,1) = C(B−1,1) + 1` identically. So the
census could never distinguish them. The DECIDING CELL is any `j = 2`
cell, e.g. `(n=32, q=1, t=4)`: pure-block zero fibre must have exactly
`C(16,2) = 120` members vs the anchored `C(15,2)+1 = 106` — a cheap
builder check, queued. **At the prize radius the dichotomy closes in our
favor**: `m̄/D = 63.5` is non-integer, so no pure-block fibre exists there
— that is precisely `no_crystal_prize_radius` [THM] — and only the
anchored `C(127,64)` branch applies. The remaining Finset bookkeeping
(`hj`: j constant on a fibre; the two-branch statement replacing `hpart`)
is formalizer round 2.

### R12.7 The builder's consolidated wrap: Weil relation exact, sweep clean, branch law confirmed (2026-07-29)

**(a) S/T verdict — the finite modular structure is REAL, with the
metaplectic anomaly measured in closed form.** With the linear twist,
⟨S, T⟩ confirms Heisenberg–Weyl exactly as predicted (S² = n·J and
S⁴ = n²·I exact in the true minimal ring; (ST)³ proportional to nothing —
the expected no-SL₂ signature). With the QUADRATIC twist (τ a primitive
2n-th root): T_quad^n = diag((−1)^j) exact, and the true relation is
**(S·T_quad)³ = c·I — an exact hit at both n = 16 and n = 32, with the
anomaly scalar c = n·√(n/2)·(1+i) confirmed by exact ring-coefficient
equality** (orchestrator re-verified the closed form: |c| = 64 and
128√2 = 181.019 at n = 16, 32). The centre is order-3-central to the
IDENTITY, not to S² — the metaplectic/Gauss-sum fingerprint, measured not
rounded. Honest negative: raw crystal indicators are NOT individual
S-eigenvectors (support-size separation holds — crystal atoms map to
support-E vectors, gas to dense — but true theta-eigenvector status needs
Gauss-sum linear combinations; unresolved, not overclaimed). CSP bonus:
100% exact (22/22 cells tested) — Reiner–Stanton–White confirmed on our
census counts. Harness bug fixes recorded in-file (unreduced zero-tests;
the classical-cousin N(z) is itself crystal-like under S — replaced by a
quadratic-residue gas vector; CSP brute-force capped).

**(b) pairSep certificate sweep, all 350 stored sporadic witnesses**:
261/350 (75%) PROVABLY isolated to exactly their observed prime; 89/350
carry extra odd primes in their gcd — checkable predictions, and pairSep
is necessary-not-sufficient: the most extreme witness (gcd divisible by
257·641·769·3457) was spot-checked to collide ONLY at its observed 641.
0/350 anomalies. The gas verdict's large-p trend is now proven isolation
for three quarters of the witness population and bounded eligibility for
the rest.

**(c) The deciding micro-cell (n=32, q=1, t=4, p=12289) — decisive.**
Λ_max = 120 = C(16,2) EXACTLY, achieved at the zero-syndrome fibre with
all 120 members verified pure unions of blocks; the max non-pure-block
fibre is 21, far under the anchored ceiling 105. First j = 2 cell, clean
separation, the two-branch law of R12.6 confirmed: pure-block fibres obey
C(B,j), anchored fibres obey C(B−1,j) — and the prize sits on the
anchored branch (no pure-block fibre at its radius, machine-checked).

**(d) Honest undone**: v7_q2/q3_t4 still computing (genuine O(ΣL²)
bottleneck, not a hang); the R13 predicted-collapse cell at n = 128 is
infeasible by any sound method found (meet-in-the-middle still ~2^65; no
provably-complete subfamily identified) — left undone rather than faked
with sampling.

---

## R14 — the concentration statement: all four angles priced, and locality is degenerate

*SYNTHESIS §8 top item. Target: `Λ_sp(M) := #{sporadic PTE_q pairs (A,B) : A ⊆ M,
B ⊆ M^c}` satisfies `max_M Λ_sp ≤ 2^123` given `E_M[Λ_sp] = 2^{−56.492}` (R13.4),
without assuming rigidity. Constants: `log₂|L| = log₂C(2^20,520192) = 1 048 519.51`,
`ln|L| = 726 778`, `t* = 262 128`, `2t*/n = 0.499969`.*

**Verdict: all four angles fail, three of them for one reason — `Λ_sp` is a sum of
indicators of support `2t* ≈ n/2`, so local and global control are the SAME
quantity up to a factor of 2. Concentration cannot manufacture worst-case
information from local information when the summands are not local.** Priced
below; the one genuinely new artefact is an elementary lemma that makes this
precise and is Lean-ready.

### R14.1 The locality lemma — elementary, and it decides angles 1 and 2 [THM, Lean-ready]

> **Lemma (locality degeneracy).** Let `Π` be any family of pairs `(A,B)` of
> subsets of `μ_n` with `|A| = |B| = t` and `A ∩ B = ∅`. For `M ⊆ μ_n` put
> `Λ(M) := #{π ∈ Π : A_π ⊆ M, B_π ⊆ M^c}` and, for `x ∈ μ_n`,
> `D(M,x) := #{π counted by Λ(M) : x ∈ A_π ∪ B_π}`. Then
> ```text
>         ∑_{x ∈ μ_n} D(M,x) = 2t · Λ(M) ,     hence     max_x D(M,x) ≥ (2t/n)·Λ(M).
> ```
> *Proof.* Double counting: each anchored `π` contributes exactly `|A_π ∪ B_π| =
> 2t` to the left side. Pigeonhole over the `n` points. ∎

Lean form (fully general, no arithmetic of the instance):

```lean
theorem exists_local_ge {α : Type*} [DecidableEq α] [Fintype α] (t : ℕ)
    (Π : Finset (Finset α × Finset α))
    (hA : ∀ p ∈ Π, p.1.card = t) (hB : ∀ p ∈ Π, p.2.card = t)
    (hd : ∀ p ∈ Π, Disjoint p.1 p.2) (M : Finset α) :
    ∃ x : α, 2 * t * (Π.filter fun p => p.1 ⊆ M ∧ Disjoint p.2 M).card
             ≤ Fintype.card α * (Π.filter fun p =>
                 (p.1 ⊆ M ∧ Disjoint p.2 M) ∧ x ∈ p.1 ∪ p.2).card
```

(`Finset.sum_card_fiberwise` / `Finset.exists_le_of_sum_le`; ≈ 40 lines.)

### R14.2 Angle 1 — bounded differences (McDiarmid): **strictly lossy by 17.7 bits**

Bounded differences over the slice with transposition-Lipschitz constant `c`:
`P(|Λ−E| ≥ λ) ≤ 2exp(−2λ²/(m̄c²))`. Beating the union over the layer needs
`2λ²/(m̄c²) ≥ ln|L|`, i.e.

```text
      λ  ≥  c·√(ln|L|·m̄/2)  =  c·4.348e5  =  c·2^18.730
      λ ≤ 2^123            ⟹   c ≤ 2^104.270           (the coordinator's ~2^103)
```

Any admissible `c` must dominate `max_{M,x} D(M,x)`. **But by R14.1,
`c ≤ 2^104.270` already forces `Λ_sp ≤ 2.00012·c = 2^105.270` — 17.73 bits
STRONGER than the `2^123` the inequality then concludes.**

> **The concentration step is pure loss.** Its hypothesis is a bound on a
> quantity that differs from its conclusion by a factor of `n/2t = 2.00012`. This
> is not circularity (the hypothesis is about a different, rooted object); it is
> **equivalence**: the local and global statements are the same statement up to
> one bit. McDiarmid contributes nothing and costs 17.7.

The reason is structural and was named in advance as R12.6 mode 1 (degree):
**`Λ_sp` is a sum of indicators each of support `2t* = 524 256 ≈ n/2`.**
Concentration inequalities convert *local* control into *global* control; at
linear degree there is no locality to convert. The small-`t` strata, where
`2t/n = 2^{−8}` at the BCH floor `t = 2049` and locality would buy 8 bits, are
annealed-dead by `f(2049) = −1 009 908` (R12.3) — **the degeneracy is worst
exactly where the mass is.**

### R14.3 Angle 2 — self-bounding / Talagrand: same wall, same number

`Λ_sp` is **not** self-bounding with constant 1 (deleting `x` removes
`D(M,x) ≫ 1` pairs). It is `(a,b)`-weakly-self-bounding with `a = 2t = 524 256`,
`b = 0`, `c = D_max`, since `∑_x (Λ − Λ_{−x}) = 2t·Λ` (R14.1's identity — the
same double count). The Boucheron–Lugosi–Massart tail
`P(Λ ≥ EΛ + λ) ≤ exp(−λ²/(2(aEΛ+b) + 2cλ/3))` has `aEΛ = 2^{−37.5}` negligible,
so it degenerates to `exp(−3λ/(2c))` and requires **`c ≤ 2^104.27`: the identical
hypothesis, hence the identical 17.7-bit loss.** Talagrand's convex distance is
worse still — its `λ` scales with `√(Λ)·c`, and `√Λ ≈ 2^{61.5}` at the target.

**Angles 1 and 2 are the same angle.** Both reduce, by R14.1, to:

> **`D_max := max_{M, x} #{sporadic PTE_q pairs anchored at M through the point
> x} ≤ 2^104`** — and this is *equivalent* to the target within one bit.

That is the honest surviving reformulation, and it is worth stating as the
recommended attack surface: **the rooted count is a smaller combinatorial object
than the fibre** (one distinguished point, `A ∖ {x}` of size `t−1`), even though
its bound is not weaker.

### R14.4 Angle 3 — Chen–Stein: dead by **1 048 407 bits**, and for a reason independent of the dependency graph

Chen–Stein bounds `d_TV(Λ_sp, Pois(λ)) ≤ b₁+b₂+b₃` and yields, for every `k`,

```text
        P(Λ_sp ≥ k)  ≤  P(Pois(λ) ≥ k)  +  d_TV .
```

The union over the layer demands `P(Λ_sp ≥ k) ≤ 1/|L| = 2^{−1 048 519.5}`. **An
additive error can never certify a tail event below itself.** The best
conceivable value here is `d_TV ≳ b₁ ≈ (∑_α p_α)² = λ² = 2^{−112.98}`. Deficit:

```text
        1 048 519.5 − 112.98  =  1 048 406.5 bits .
```

This is structural, not a defect of the dependency estimate: **Chen–Stein prices
distance in total variation, and the union bound needs a tail probability
1 048 407 bits below any achievable TV.** (The dependency graph is also maximally
dense — every pair shares points with essentially every other at `2t ≈ n/2`, so
`|N(α)| ≈ |Π|` and `b₁` cannot be improved by sparsity. R13's measured
`obs/A ∈ [0.63,3.3]` is *mean*-level independence; it says nothing about a
`2^{−10^6}` tail.) **First time Chen–Stein has been priced in this program; it is
not a near miss.**

For completeness, the Poisson *heuristic* — ignoring the TV floor — gives
`k* ≈ 15 210` (R11.5), and `rem_extreme_value.md` §8.2 measured plain-Poisson
tails unsound by `2^{64}` at `n ≤ 64`. Both are consistent with R14's verdict:
the Poisson picture predicts the mean-level behaviour and is unusable in the tail.

### R14.5 Does Theorem P extend? **No — and the obstruction is a dimension count, not a constant**

Theorem P (`notes/formula11_W_bound.md`): `partners(U) ≤ 4(F_U − 1)`. Its
mechanism has two parts: (i) the partner set is indexed by an invariant taking
**boundedly many** values (`≤ 4` square classes, since `|im L_U| ≤ 8` and the
global flip pairs them), and (ii) each class contributes at most one fibre.

The literal transplant is: fix `x ∈ A`; then for each `B ⊆ M^c`, `A∖{x}` lies in
the fibre of `(t−1)`-subsets of `M∖{x}` over `E_q(B) − (x, x², …, x^q)`, so

```text
   #{pairs through x}  ≤  C(n−m̄, t) · max_z #{A' ⊆ M∖{x}, |A'| = t−1, E_q(A') = z}.
```

Same shape — (index-set size) × (reduced fibre count) — but the index set is the
**whole complement layer**:

```text
        Theorem P's factor      4              = 2^2
        the transplant's factor C(528384, 262128) = 2^528 350.9      gap 528 349 bits.
```

**Why the factor is bounded in the W-track and unbounded here.** Theorem P is a
Bézout bound in the *overdetermined* regime: the configuration is a 3-multiset,
`w = 2`, and the invariant is cut out by more equations than unknowns, so its
solution set is finite. At the prize:

```text
        configuration dimension  2t*  =  524 256
        equations                 q   =    4 096
        overdetermined  ⟺  q ≥ 2t ;   deficit  2t* − q = 520 160
        2t*/q = 127.992  =  B  =  n / d0(q)          [since d0(4096) = 2q = 8192]
```

> **The PTE incidence variety at the prize is positive-dimensional of dimension
> `520 160`; Theorem P's mechanism requires dimension `0`. The extension
> threshold is `q ≥ 2t`, and the prize is short by exactly the block count
> `B = 128`.** That `2t*/q = B` is not a coincidence: `q` an exact power of two
> forces `d0(q) = 2q`, hence `B = n/2q`, and `t* = m̄(n−m̄)/n ≈ n/4`.

This is also the consistency check with R13: the sporadic population is huge
globally (`2^{613 357}`) *because* the variety is positive-dimensional, and small
anchored (`2^{−56.5}`) because `A ⊆ M, B ⊆ M^c` is a codimension-`Θ(n)` cut.

**So: no. And the gap is not a missing lemma — it is `q ≪ 2t`.** The only cells
where Theorem P's mechanism could transplant are `q ≥ 2t`, i.e. the deep-`q`
census cells; note `v5_q7_t8` (`q = 7 < 16 = 2t`) is still underdetermined, so
even the one cell with zero sporadics is *not* explained by overdetermination —
it is explained by R13's counting criterion. Consistent, and it means R13 and
Theorem P are genuinely different mechanisms.

### R14.6 Angle 4 — the honest wall-check

**Is a concentration bound a mean-computer in disguise?** Here, **yes**, and the
mechanism is exact rather than rhetorical. Every concentration inequality
delivers `mean + (deviation rate) × (local constant)`. The deviation rate *is* a
genuinely new object — but it is multiplied by a local constant, and R14.1 says
that at summand-degree `Θ(n)` the local constant equals the answer up to `2×`.
**The new object is therefore never evaluated: whatever it is, it is applied to a
quantity that already contains the conclusion.** That is a cleaner failure than
"it computes the mean": it computes the mean *and* a deviation rate, and the
deviation rate is annihilated by the degeneracy.

**Relative to the 108-bit character-sum gate (R11.0).** The surviving object
`D_max` is a point count on a *rooted* PTE incidence variety mod `p` — the same
class of object R13.6 and R11.0 forbid, since `|μ_n| = 2^20 ≪ √|F| = 2^128`
makes every Weil/Deligne estimate vacuous by 108 bits. **The reformulation does
not escape the gate; it relocates to a rooted version of it.**

**Mode 11, named:** *local–global degeneracy at linear degree.* A counting
function whose summands have support `Θ(n)` admits no concentration gain, because
its Lipschitz constant and its value differ by `O(1)`. This is distinct from
mode 8 (support/empty interior) and from modes 1–7 (cancellation): it is a
statement about the **degree** of the counting function, and it retires the entire
concentration-inequality family in one line.

### R14.7 What survives, and the recommended next target

1. **[Lean-ready, R14.1]** The locality lemma. Elementary, general, ~40 lines;
   it is the formal object that retires angles 1–3 and it belongs in the repo
   independently of this route.
2. **[the equivalent reformulation]** `D_max ≤ 2^104` — the rooted anchored
   sporadic count. Equivalent to the target within one bit, but combinatorially
   smaller (one distinguished point, `(t−1)`-subsets). If anything is attacked
   next it should be this, *not* a concentration inequality.
3. **[moment ladder over the layer]** `max_M Λ_sp ≤ (∑_M Λ_sp^k)^{1/k}` needs
   `k ≥ log₂|L|/(123.171+56.492) = 5836` — the same `10^3–10^4` scale as R9.6's
   `t = 8192` and R11.5's `k* = 15 210`. Three routes, three independent
   derivations, one answer: **the required replica order is `≈ 2^{12.5}`, and every
   one of them needs `k`-fold PTE coincidence counts that the gate forbids.**
4. **Standing.** With `Anchored.lean`, the grand list challenge follows from
   rigidity with factor-16 slack. R14 establishes that it does **not** follow
   from any concentration lemma: the concentration family is retired, and
   rigidity (or the equivalent rooted bound) remains THE statement.

---

## R15 — Galois equivariance at char `p`: the route is UNGATED, and it misses by exactly the defect entropy

*SYNTHESIS §6.1's endorsed fragment. Script: `experiments/r15_galois_multiplicity.py`.
Objects: `c = 1_A − 1_B ∈ {−1,0,1}^{ℤ/n}`, `x_r := c(ζ^r) ∈ ℤ[ζ_n]`, band `r ≤ q`.*

**Headline. The route is the first in the program that lies entirely OUTSIDE the
108-bit character-sum gate — and it still fails, but by a clean factor of `10`
rather than by a structural impossibility. Galois equivariance improves the naive
height transfer (R11.5(ii)) by a factor of `4301`, from "needs `log₂|F| ≥ 1.1×10⁷`"
to "needs `log₂|F| ≥ 2560`", against the prize's `256`.**

### R15.1 The equivariance is an identity, and it permutes ROWS [THM]

`c` has **integer** coefficients, so for `σ_u ∈ Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^×`:

```text
        σ_u(x_r) = σ_u(c(ζ^r)) = c(σ_u(ζ)^r) = c(ζ^{ur}) = x_{ur mod n} .
```

> **Correction to the brief.** The action does not produce "`x_{ur}`-of-the-`u`-scaled
> pair": the pair `(A,B)` is held **fixed** and only the row index moves. There is
> nothing to compute and nothing to verify — it is one line.

### R15.2 The orbit of the band is exactly the complement of the block support [THM, computed]

Odd units preserve `v₂`, so `orbit(r) = {m : v₂(m) = v₂(r)}` exactly, and

```text
   orbit({1..q}) = {m : v₂(m) ≤ ⌊log₂q⌋} = ℤ/n ∖ (d0(q)·ℤ/n),   d0(q)=2^{⌊log₂q⌋+1}.

   v= 5 n=      32 q=   2 : orbit 24/32,   missed = multiples of 4     = d0(2)   ✓
   v= 5 n=      32 q=   7 : orbit 28/32,   missed = multiples of 8     = d0(7)   ✓
   v= 6 n=      64 q=   3 : orbit 48/64,   missed = multiples of 4     = d0(3)   ✓
   v=20 n= 1048576 q=4096 : orbit 1048448/1048576, missed = the 128 multiples of 8192 = d0(4096) ✓
```

And a block-periodic `c` (period `n/D`, `D = d0(q)`) has `c(ζ^m) = 0` **exactly**
off `Dℤ` — the missed residues. Hence:

> **Char-0 rigidity is pure Galois equivariance.** `x_r = 0` for `r ≤ q` ⟹ (apply
> `σ_u`) `x_m = 0` on the whole orbit ⟹ `x_m = 0` off `d0(q)ℤ` ⟹ `c` is
> block-periodic. This replaces `Crystal`'s cyclotomic telescoping with a
> two-line argument and makes the mechanism transparent: **the band's Galois
> orbit and the block support are exact complements.** [Lean-ready: the orbit
> identity is `v₂`-preservation of odd units; ≈ 30 lines on top of `Crystal`.]

### R15.3 Item 1 answered: the leak exists — at the level of the NORM, not of a single prime

`p ≡ 1 mod n` splits completely; `Gal` acts simply transitively on the `φ(n)`
primes above `p`. From `P | x_r` (all `r ≤ q`) equivariance gives
`σ_u(P) | x_{ur}` — **a different prime for each `u`.** The decomposition group is
trivial, so **no constraint on `P` itself propagates past the band edge: there is
no per-prime leak.** But counting is available. Fix `m = 1`: each odd `r ≤ q`
contributes the prime `σ_{r^{-1}}(P) | x_1`, and distinct `r` give distinct
primes. In general for `v₂(m)=s` there are `2^{11−s}` band rows and `2^s` units
each, so:

```text
        #{distinct primes above p dividing x_m}  ≥  q/2   for every m in the orbit
        ⟹   v_p(N(x_m))  ≥  q/2 ,   i.e.   p^{q/2} ∣ N(x_1) .
```

**That is the leak: band-vanishing mod one prime forces `q/2` bits' worth of
divisibility in the norm — a global, archimedean-comparable quantity.**

### R15.4 The pricing, and it is exactly the defect entropy [THM]

Forced divisibility versus the archimedean bound (AM–GM/Parseval:
`Σ_{m}|c(ζ^m)|² = n·2t`, so the geometric mean over the `φ(n)` odd `m` is
`≤ 2√t`):

```text
        forced   :  (q/2)·log₂p                     = 2048·256 = 524 288 bits
        bound    :  φ(n)·(1 + ½log₂ t)  = 2^19·10   = 5 242 857 bits
        DEFICIT FACTOR = 1 + ½log₂ t = 10.000  at t* = 262 128
```

If forced > bound then `N(x_1) = 0`, hence `x_1 = 0`, hence (R15.2) `c` is a
block. So the criterion is:

> **`(q/2)·log₂|F| ≥ φ(n)·(1 + ½log₂ t)` ⟹ RigidPair at `p`. [THM]**

At the prize, `φ(n) = n/2` and the knife-edge identity `q·log₂|F| = n` (R13) turn
this into `1 ≥ 1 + ½log₂ t` — **impossible for any `t ≥ 1`, by exactly the
entropy of the defect.**

```text
        t =   2049 (BCH floor)  deficit 6.500        t = 262128 (t*)   deficit 10.000
        t =   8192 (d0)         deficit 7.500        t = 520192        deficit 10.494
        needs log₂|F| ≥ (n/q)(1+½log₂t) = 2560 ;  prize has 256.
```

**The `10×` is not slack in the estimate.** For a random `±1` polynomial the
Mahler measure really is `≈ √(deg)`, so the AM–GM bound is tight up to constants;
and `q/2` is exactly the number of odd rows, so the prime count cannot be raised
without widening the band. The route closes iff the field is `10×` larger, or the
band `10×` wider, or the defect `2^18×` smaller.

**Against R11.5(ii).** The naive height transfer needed `log₂p ≥ 21·φ(n) =
1.1×10⁷`. Galois multiplicity brings that to `2560`: **a factor-4301 improvement,
leaving a factor of 10.** The double-vacuity window has narrowed from `43 000×`
to `10×`. That is the largest single quantitative advance on this obstruction in
the program.

### R15.5 Item 3 — THE GATE ADJUDICATION [the round's main deliverable]

Ingredients, one at a time:

| step | nature | gated by R11.0? |
|---|---|---|
| `σ_u(x_r) = x_{ur}` | field automorphism on `ℤ[Y]` | **no** — pure algebra |
| `p ≡ 1 mod n` splits completely; `Gal` simply transitive on primes above `p` | splitting theory | **no** — ideal-theoretic |
| `#primes ∣ x_1 ≥ q/2` ⟹ `p^{q/2} ∣ N(x_1)` | divisibility/counting | **no** |
| `\|N(x_1)\| ≤ (2√t)^{φ(n)}` | archimedean size of a `±1` polynomial on the unit circle | **no** — complex-analytic, not mod `p` |

> **The route is UNGATED.** It needs sizes — but *archimedean* sizes of algebraic
> integers, never a point count on a variety mod `p`. R11.0's gate
> (`|μ_n| = 2^20 ≪ √|F| = 2^128` kills every Weil/Deligne estimate) simply does
> not apply. **This is the first route in the program whose failure is a
> quantitative shortfall rather than a structural impossibility**, and it is the
> answer the brief asked for even though the attack stalls: the distinction is
> real, and it says where to look next.

**Stickelberger proper does not apply, and the fragment's name is misleading.**
Stickelberger computes `p`-adic valuations of **Gauss sums** via base-`p` digit
sums. Our `x_r = c(ζ^r)` is a `±1`-sum of roots of unity, not a Gauss sum; there
is no hook. What does the work is *complete splitting + equivariance*, which is
elementary. (`RESEARCH_METHODOLOGY.md`'s pun guard applies to "both are
valuation theorems"; no bridge is claimed.)

### R15.6 Item 4 — the falsifier: **0 violations in 105 testable witness-prime pairs**

The prediction `v_ℓ(N(x_1)) ≥ #{odd r ≤ q}` was tested on the sweep's 89
extra-prime witnesses (`experiments/results_pairsep_sweep.json`, `seps[0] = N(x_1)`):

```text
        rows with extra primes : 89        testable (ℓ ≡ 1 mod n) : 105
        VIOLATIONS : 0                     skipped (ℓ ∤ split)    : 3
```

**Survives.** Honest caveat: it survives *without firing* — at every swept cell
the criterion `(q/2)log₂ℓ ≥ φ(n)(1+½log₂t)` is far from satisfied, which is
exactly why non-block pairs with `ℓ | band` exist there. The witnesses are
therefore consistent with, and unexplained by, R15; they are explained by R13's
counting criterion. **R13 and R15 are independent mechanisms** — R13 says
sporadics are rare, R15 says they are impossible, and only R15 is a theorem.

### R15.7 Where the criterion DOES fire — a testable prediction for the census

First cells satisfying `(q/2)log₂p ≥ φ(n)(1+½log₂t)`:

```text
     n= 32 t=  4 q=  5 p=12289 : 40.8 ≥ 32.0    n= 64 t=  8 q= 11 p=12289 : 81.5 ≥ 80.0
     n= 32 t=  8 q=  5 p=12289 : 40.8 ≥ 40.0    n= 64 t= 16 q= 15 p=12289 :108.7 ≥ 96.0
     n= 32 t= 16 q=  7 p=12289 : 54.3 ≥ 48.0
```

> **In these cells non-block pairs are PROVABLY impossible — zero sporadics as a
> theorem, not as a count.** The census has `p = 12289` in its prime list; running
> `(n,t,q) = (32,8,5)` and `(64,8,11)` at `p = 12289` tests a *proved* zero. A
> nonzero sporadic count there refutes R15.4 outright. This is the first
> structural (non-counting) rigidity statement in the program with a concrete
> falsifiable instance.

### R15.8 Net

1. **[THM, Lean-ready]** Char-0 rigidity via Galois equivariance (R15.2) —
   supersedes the telescoping proof and exposes the band/block complementarity.
2. **[THM, Lean-ready]** The multiplicity criterion (R15.4):
   `(q/2)log₂|F| ≥ φ(n)(1+½log₂t) ⟹ RigidPair at p`. Closes the prize *for fields
   `10×` larger than the prize's own*.
3. **[the gate verdict]** The route is ungated. Its failure is quantitative.
4. **The obstruction, in closed form:** at the prize's knife-edge `q·log₂|F| = n`
   the deficit is exactly `1 + ½log₂ t`. **The prize parameters are calibrated so
   that the Galois–height route misses by precisely the entropy of the defect** —
   the third appearance of `q·log₂|F| = n` as the thing that makes a route fail
   at exactly the grid point where it would otherwise succeed.

### R15.5 The theorem test: CONFIRMED exactly (builder, 2026-07-29)

R15.4's zero-sporadics prediction measured at the two feasible firing
cells: (n=32, t=8, q=5, p=12289) — measured total 12 = crystal term
exactly, sporadic 0; (n=32, t=4, q=5, p=12289) — 0 = 0, sporadic 0.
Honest context: R13's annealed heuristic also predicts deep collapse at
these cells (log₂A = −25, −38), so the frameworks agree rather than R15
correcting R13 — the value is elevation from heuristic to theorem, and
the theorem's first empirical contact is a clean hit. (n=64, t=8, q=11)
runs in background (~5.6h, checkpointed); the two t=16 cells are
honest-skipped as infeasible.

Ladder-kernel round (experiments/ladder_kernel_theta.py): dim ker(a) = 2
at n = 16 and 32; the kernel is EXACTLY S-invariant and diagonalizing S
on it hits both theorem-forced eigenvalues ±√n exactly with
integer-coefficient eigenvectors — the true finite-Gaussian/theta
vectors, repairing the S/T round's isotypic negative (raw crystal atoms
are NOT in ker(a); confirmed honest negative). Graded index probe:
dim ker even − odd = 2 − 0 = 2, stable across n = 8, 16, 32, reported as
a literal probe (a is not chiral in the parity splitting).

---

## R16 — the factor 10 is a WALL, and it is a new kind: the estimate is TIGHT

*Verdict on R15's residual. Script: `experiments/r16_flatness_audit.py`.
**Mode 12: tight-estimate wall.** The route does not fail because a bound is
lossy; it fails because the object is genuinely that large. Total slack available
from improving every archimedean estimate in the argument: `γ/(2 ln 2) = 0.4164`
bits out of a deficit of `10.0000`.*

### R16.1 Angle 1 — `q/2` is tight, mechanism-internally [VERIFIED]

The orchestrator's sketch is correct. `v_{σ_u(P)}(x_1) ≥ 2` would need two band
pairs `(r,u) ≠ (r',u')` with `ur ≡ u'r' ≡ 1` and `σ_u(P) = σ_{u'}(P)`; complete
splitting makes `u ↦ σ_u(P)` injective, so `u = u'` and then `r = r'`. **Forced
content is exactly "≥ 1 at each of `q/2` distinct primes", total `v_p(N(x_1)) ≥
q/2`, and no recount improves it.**

**The Newton/`e_j` loophole is real but points the wrong way.** Since
`char > q`, `p_r(A) ≡ p_r(B) (mod P)` for `r ≤ q` does give
`y_j := e_j(A) − e_j(B) ≡ 0 (mod P)` for `j ≤ q` — genuinely new elements of `P`.
But (i) `|y_j| ≤ C(t,j)`, up to `2^t = 2^{262128}` — archimedeanly catastrophic
versus `|x_r| ≤ 2t`; and (ii) the equivariance breaks type:
`σ_u(e_j(A)) = e_j(A^u)` moves the **pair**, not the row, so the row-permutation
multiplicity argument has no analogue and there is no `q/2` to collect. Products
`Π_r x_r` scale both sides identically (`N(Πx_r) = ΠN(x_r)`), hence are
scale-invariant. **No recount closes the gap.**

### R16.2 Angle 2 — relative norms strictly LOSE `½log₂k`; no shell loophole [computed]

For `U' ≤ (ℤ/n)^×` of index `k`, the forced valuation is
`#{r odd ≤ q : r ∈ U'}` and the size bound is
`Π_{u∈U'}|x_u| ≤ ((n·2t)/|U'|)^{|U'|/2}` — the restricted `ℓ²` mass cannot be
assumed to be a proportional share, so only the *global* Parseval total is
available. With `|U'| = φ(n)/k` and a proportional row share:

```text
        ratio  =  1 + ½log₂ t + ½log₂ k          (k = 1 recovers R15's 10.000)
```

**Strictly worse for every `k > 1`.** The shell loophole was checked explicitly:
`U' = squares = {u ≡ 1 mod 8}` (index 2) contains only `q/8` of the band's odd
rows, not `q/4` — *worse* than proportional; `U' = {±1 mod 8}` is exactly
proportional and pays `½log₂2`, giving `10.5`. The `2^{11−s}·2^s = 2^{11}`
per-shell count is index-invariant, so no shell weighting moves the ratio.

### R16.3 Angle 3 — the flatness reformulation is exact, and it is SELF-DEFEATING [WALL]

The criterion is exactly a statement about the geometric mean
`GM := (Π_{m odd}|x_m|)^{1/φ(n)} = |N(x_1)|^{1/φ(n)}`:

```text
        R15 closes  ⟺  GM^{φ(n)} < p^{q/2}  ⟺  GM < p^{(q/2)/φ(n)} = 2^{2^19/2^19} = 2 .
```

The threshold is **exactly 2**, and it is exactly `2` because of the prize's own
knife-edge `q·log₂|F| = n` — the orchestrator's reading of this is right.

**But the hypothesis forces the opposite side of the same threshold.** If
`P | x_r` on the band and `x_1 ≠ 0`, then `|N(x_1)| ≥ p^{q/2}`, i.e. `GM ≥ 2`.
So the argument proves

```text
        either  x_1 = 0  (rigid)   or   GM ≥ 2 ,
```

which is precisely what divisibility says and nothing more. **The dichotomy is a
tautology; every gram of content sits in the a-priori archimedean upper bound
`GM ≤ 2√t`.** The product formula adds nothing — `Π_v |x_1|_v = 1` with the
finite part `≤ p^{−q/2}` *is* the norm inequality, restated.

> **Consequence, and it is the honest downgrade of R15:** R15 protects only pairs
> whose spectrum is *extremely peaky* (`GM < 2` against a typical `GM ≈ 2^{9.6}`).
> It cannot reach the generic pair, and `p`-adic band-killing pushes a pair
> **into** the unreachable region, never out of it.

**BBMST is a red herring here.** The flat-Littlewood theorem says flat `±1`
polynomials exist; R15 would need killers to be **anti**-flat. Existence of flat
polynomials neither helps nor hurts — the question is the *typical* profile of
killers, which is angle 4.

### R16.4 Angle 4 — the data: killers are archimedean-TYPICAL [MEASURED, decisive]

`GM` and `QM = √(2t)·√2` computed over all odd `m` for every extra-prime witness,
against 200 random disjoint pairs of the same `(n,t)`:

```text
 cell        n   q  t | killers GM/QM | random GM/QM | killer/random | #killers
 v5_q1_t2   32   1  2 |    0.8233     |    0.7949    |    1.036      |   4
 v5_q2_t4   32   2  4 |    0.7884     |    0.7834    |    1.006      |   2
 v6_q1_t2   64   1  2 |    0.8022     |    0.7900    |    1.016      |  40
 v6_q2_t4   64   2  4 |    0.7690     |    0.7736    |    0.994      |   3
 v7_q1_t2  128   1  2 |    0.7746     |    0.7763    |    0.998      |  40
```

> **Killers are spectrally indistinguishable from random pairs**: the
> killer/random ratio lies in `[0.994, 1.036]` across every cell, i.e. inside
> sampling noise. **The archimedean lens does not see band-killing.** If killers
> had been systematically peaky, R15's mechanism would have been pointing at
> something real; they are not.

And the random baseline converges to the classical random-polynomial Mahler
constant:

```text
   n =  32   64   128   256   512      →   e^{−γ/2} = 0.74931
 GM/QM 0.789 0.765 0.752 0.746 0.753
```

**The deficit bookkeeping is therefore exact:**

```text
      AM–GM/Parseval bound   1 + ½log₂ t                = 10.0000
      true GM (e^{−γ/2} correction)                      =  9.5836
      SLACK IN THE ESTIMATE = γ/(2 ln 2)                 =  0.4164   (4.2 %)
      required                                           =  1
```

> **Mode 12, named: the tight-estimate wall.** Improving *every* archimedean step
> in R15 — replacing AM–GM by the exact Mahler asymptotic — recovers `0.4164` of
> a `10.0000` deficit. The route does not fail through a lossy inequality; it
> fails because `|N(x_1)|` really is that big. **This is the first obstruction in
> the program where the estimate is provably within 4 % of the truth**, and it is
> categorically different from modes 1–7 (cancellation), 8 (support), and 11
> (degree), all of which were slack in principle.

### R16.5 The surviving statement, and it is the sharpest known form

R15 + R16 reduce `harith` to exactly one sentence, with every reduction step
ungated (R15.5):

> **[HARITH-GM, open]** *Let `(A,B)` be a non-block disjoint pair in `μ_n`,
> `|A|=|B|=t`, and let `P` be a prime of `ℤ[ζ_n]` above `p ≡ 1 mod n` dividing
> `x_r = c(ζ^r)` for all `r ≤ q`. Then* `Π_{m odd} |c(ζ^m)| < p^{q/2}` *— i.e.
> the pair's spectral geometric mean is below `p^{(q/2)/φ(n)}`.*
>
> At the prize this reads `GM < 2`, against a measured/asymptotic generic value
> `GM ≈ 2^{9.58}`. **It is not merely unproven: R16.4 shows it is FALSE for
> generic pairs, so any proof must first establish that killers are archimedean
> outliers — which R16.4 measures they are not, at every scale reachable.**

Lean-ready fragment (what *is* provable, and is worth having):

```lean
/-- R15's criterion, in the form the bridge consumes. -/
theorem rigid_of_norm_lt {n q t : ℕ} (c : ZMod n → ℤ) (hc : ∀ i, c i ∈ ({-1,0,1} : Set ℤ))
    (P : Ideal (𝓞 (CyclotomicField n ℚ))) (hsplit : …) 
    (hband : ∀ r, 1 ≤ r → r ≤ q → (bandElt c r) ∈ P)
    (hsize : |Algebra.norm ℤ (bandElt c 1)| < (p : ℤ) ^ (q / 2)) :
    IsBlockPeriodic c (d0 q)
```
— the two inputs are R15.3's prime-multiplicity count (`q/2` distinct primes,
`≈ 60` lines given complete splitting) and R15.2's orbit identity (`≈ 30` lines).
**`hsize` is `HARITH-GM` and is the wall.**

### R16.6 Verdict

| angle | verdict | price |
|---|---|---|
| 1 recount `q/2` | **tight** | multiplicity is exactly 1/prime; `e_j` route costs `2^t` archimedeanly |
| 2 relative norms | **strictly worse** | ratio `1 + ½log₂t + ½log₂k`; no shell loophole |
| 3 flatness | **self-defeating** | hypothesis forces `GM ≥ 2`; the dichotomy is a tautology |
| 4 data | **killers are typical** | killer/random `GM/QM ∈ [0.994,1.036]` |

**R15's factor 10 is not closable by any refinement of R15.** The route is
ungated (R15.5) and tight (R16.4) — a rare combination, and it means the failure
is informative: **`harith` is a statement that killers are archimedean outliers,
and every measurement says they are not.** Either the archimedean frame is the
wrong lens for `harith` (and R13's counting frame, which *does* predict the
killers, is the right one — 20/20 versus 0/5), or `harith` needs an input that is
neither a size nor a count. **Recommendation: stop refining R15; the `prize_of_pairSep`
input should be sought in the counting frame, where R13's criterion already has
the correct predictive record and its own gate status is the open question.**

---

## R17 — the counting frame: gate verdicts per technique, and the LP is the live one

*Adjudicates R16's closing question. Verdict: **the counting frame is UNGATED for
three of five techniques, and the one with the right mechanism is already in the
repo — Delsarte LP.** Slice rank is ungated but circular; Stepanov/Weil is gated
by the same 108 bits; the decisive uncomputed number is the LP bound's
`r`-dependence.*

### R17.1 What exactly is the object, and the minimal statement [three tiers]

Mod `p`, the syndrome condition is **linear in the indicator vector**, and the
band is `q` *consecutive* powers, so for `c = 1_A − 1_B ∈ {−1,0,1}^{ℤ/n}` and
`g` the image of `ζ`:

```text
        c(g^r) = 0 for r = 1..q     ⟺     G(Y) := ∏_{r=1}^{q}(Y − g^r)  ∣  c(Y)  in F_p[Y].
```

So the counting-frame object is completely concrete:

> **`𝒩 := #{ b ∈ F_p[Y]_{<n−q} : every coefficient of G·b lies in {−1,0,1} }`**
> — the **ternary codewords of the `[n, n−q, q+1]` GRS code**, i.e. bounded-coefficient
> multiples of one fixed polynomial over `F_p`. Annealed value `3^n/p^q = 2^{613 378}`,
> and since `∑_t C(n,t)C(n−t,t) = 3^n` **exactly**, this is precisely R13's global
> criterion summed over `t`, whose largest single term is R13's `2^{613 357}`. ✓
> (The identity is the cleanest confirmation that R13's row-simultaneity model and
> the polynomial-divisibility picture are the same count.)

Three tiers of statement, in increasing weakness:

```text
   (H) harith :  N_sp(M) = 0 for every M                     — precision: EXACT ZERO
   (P) prize  :  N_sp(M) ≤ 2^128 − C(127,63) ≈ 2^127.9        — precision: 4 bits over truth
   (D) rooted :  D_max ≤ 2^127                                — R14.7's object
```

**(P) ⟺ (D) within one bit**, by R14.1 (`D_max ≥ (2t/n)Λ`, `2t*/n = 0.499969`) —
so R14.7's rooted target and the fibre bound are *the same statement*, confirming
the brief's guess. And **(H) is strictly stronger than needed**: `Anchored.lean`
spends its factor-16 slack proving `(H) ⟹ Λ_max = C(127,63)+1`, whereas `(P)`
tolerates up to `2^127.9` sporadic partners at the worst anchor. **Recommendation:
target (P), not (H).** Chasing `harith` is chasing an exact-zero statement when a
4-bit-slack statement suffices.

### R17.2 The gate, per technique [the round's deliverable]

R11.0's gate: `|μ_n| = 2^20 = p^{0.078}`, versus `√p = p^{0.5}`. Restated as an
exponent, **every technique whose output is "main term ± p^{θ}" is vacuous unless
the subgroup exponent exceeds `θ`; ours is `0.078`.**

| technique | mechanism | gated? | reason |
|---|---|---|---|
| **Weil / Deligne, character sums** | `√p` cancellation | **GATED** | needs subgroup exponent `≥ 0.5`; have `0.078`; deficit `108` bits |
| **Stepanov** | auxiliary polynomial vanishing to high order | **GATED** | it is how Weil is *proved*; the degree budget is set by `p`, so the output has the same `p^{1/2}` shape. Subgroup versions (Heath-Brown–Konyagin, Burgess) need exponent `≥ 0.25`; have `0.078`. **Deficit `0.172` in the exponent** |
| **Combinatorial Nullstellensatz / Chevalley–Warning** | degree count | **UNGATED** | but *structurally inapplicable*: the system is **linear** in the indicators, so `Σdeg = q = 4096 < n`, and CW yields only "`p ∣ #F_p^n`-solutions", trivially true for a linear system, and silent on `{−1,0,1}`-solutions. CN proves non-vanishing, not upper bounds on counts |
| **CLP / slice rank** | tensor rank | **UNGATED** | `p` enters only through a monomial count; the 108-bit logic does not apply. But circular — see R17.3 |
| **Delsarte LP / Hoffman ratio** | duality on the association scheme | **UNGATED** | eigenvalue/duality argument; no point count, no `p`. **This is the one with the right mechanism** — see R17.4 |

> **Headline: the counting frame is ungated for three of five techniques.** The
> gate is specific to `√p`-cancellation technology, and R16's retirement of the
> archimedean frame plus R17's ungating of the LP frame means **the program's
> remaining live surface has no gate on it at all.**

### R17.3 Slice rank: ungated, and circular as posed [WALL, with the exact reason]

CLP's engine is: for a set `A` with **no** nontrivial solutions, the tensor
`1[x+y+z=0]` restricted to `A×A×A` is **diagonal**, so its slice rank is `|A|`;
low degree of the defining polynomial then caps that rank.

**Our fibre is the exact opposite.** Every pair in a fibre *is* a solution, so
the restricted tensor is **all-ones**, whose slice rank is `1`. The mechanism
bounds independent sets; we need to bound a **clique**.

And the diagonal version is circular: the slice rank of the diagonal tensor
supported on the fibre *is* `|Λ|`, so "slice rank `≤ B`" is the conclusion, not a
hypothesis. Producing the low-degree polynomial certificate that forces it is
exactly producing rigidity — `Anchored.lean`'s `fullBlocks` injection is that
certificate, and it needs `RigidPair`.

> **Verdict: do not spec the toy tensor computation.** Its answer is known in
> advance — the tensor on a fibre is all-ones (rank 1) and the diagonal tensor
> has rank `|Λ|`. Neither is informative. **Slice rank is ungated and empty here,
> and the reason is the clique/independent-set duality, not a size obstruction.**

### R17.4 Delsarte LP is the right family — and the repo already has it half-done [LIVE]

Bounding cliques whose differences lie in a prescribed set is **exactly** the
Delsarte LP / Hoffman-ratio problem on the Johnson scheme, and `notes/delsarte_lp.md`
already did the `r = 2` case:

```text
   PROVED (Delsarte, given the spectrum): a constant-weight code in J(n,m) whose
   nonzero distance classes lie in d0·ℤ has size ≤ 2n−2  when r = min(m,n−m)/d0 = 2.
   Tight: construction attains it in 5/5 cells.

   MEASURED robustness:  LP(ε) ≈ (2n−2)·(1 + 0.47ε)   — degrades LINEARLY in the
   sporadic inner-distribution mass ε, and NEVER goes vacuous (ε up to 65536).
```

Two things follow that the note could not yet see.

**(a) The LP hypothesis is `(P)`-shaped, not `(H)`-shaped.** It needs a *bound on
sporadic mass*, not its vanishing — precisely the tier the prize actually needs.
The note's own conclusion "`ε = poly(n) ⟹ Λ_max ≤ poly(n)`" is far stronger than
required: at the prize we may spend the whole `2^128` budget.

**(b) The decisive number is the `r`-dependence, and it is uncomputed.** The
`2n−2` bound is the `r = 2` case. At the prize

```text
        r = min(m̄, n−m̄)/d0(q) = 520192/8192 = 63.5 ,   B = n/d0 = 128 ,
        truth (under rigidity) = C(127,63) = 2^123.171 ,   budget 2^128 .
```

At `r = 2` the LP overshoots the truth by `30/6 = 5×` (`n=16, m=8, d0=4`). **If
the overshoot at `r = 63` is below `2^{4.83} = 28.4×`, the LP closes the prize
with no rigidity hypothesis at all.** That is a finite, ungated, decidable linear
program.

> **SPEC FOR THE BUILDER (highest value available in this frame).** Compute the
> Delsarte LP bound for `J(n,m)` with nonzero distance classes restricted to
> `d0·ℤ`, as a function of `r = min(m,n−m)/d0`, for `r = 2,3,4,6,8,…` at the
> smallest `n` that realises each `r` (e.g. `d0 = 4`, `m = 4r`, `n = 8r`).
> Report `LP(r) / C(2r−1, r)` — the overshoot over the block truth. **Two outcomes,
> both decisive:** if the overshoot is bounded (or grows slower than `2^{4.83}`
> out to `r = 63`), the LP is a candidate proof of the prize; if it grows like
> `2^{Θ(r)}`, the LP frame joins the retired list and the reason is recorded.
> Second deliverable: re-measure `LP(ε)`'s linear-degradation constant at `r > 2`
> — the `0.47` is an `r = 2` measurement and the prize needs `ε ≤ (2^128/LP(63) − 1)/κ_r`.

### R17.5 Falsifiers [checked]

Any unconditional bound must be `≥` the achieved ceiling. The census establishes
`Λ_max = C(B, j)` at pure-block fibres and `C(B−1, j)+1` on the anchored branch
(20/20). Checks:

* **LP at `r=2`:** bound `30`, achieved `6` — bound `≥` truth ✓, and the
  attaining construction has size `30`, so the LP is *tight for the scheme* and
  cannot be improved by spectrum alone (`delsarte_lp.md` §3.2). Consistent.
* **The 540 rung-2 deficiencies and the 89 pairSep witnesses** are non-block
  configurations, i.e. exactly the `ε > 0` regime. They do **not** falsify the LP
  route — they set its input: `ε` measured `0` for extremal fibres at `A ≪ 1`
  (the arithmetic regime, which is the prize's regime by R13), and `4.5, 28.4`
  when `A ≫ 1` (the dense regime, not the prize's). **The measured `ε = 0` in the
  prize's own regime is the strongest available evidence for the LP route.**
* **Any claimed `𝒩`-bound must exceed `3^n/p^q = 2^{613 396}` globally** (R13),
  since that many ternary codewords exist annealed. A bound below that is
  refuted on arrival.

### R17.6 Net

1. **Gate verdicts:** Weil/Stepanov **GATED** (exponent `0.078` vs `0.25–0.5`);
   Nullstellensatz/CW **ungated but inapplicable** (system is linear);
   CLP/slice rank **ungated but circular** (clique vs independent set — do not
   compute the toy); **Delsarte LP ungated and live**.
2. **Minimal statement:** target `(P)` — `N_sp(M) ≤ 2^127.9` — not `harith`.
   `(P) ⟺ (D)` within one bit; `harith` is 4 bits stronger than the prize needs.
3. **The concrete object** is `𝒩`, the ternary codewords of a `[n, n−q, q+1]` GRS
   code, i.e. bounded-coefficient multiples of `G(Y) = ∏_{r≤q}(Y−g^r)` over `F_p`.
4. **The live number** is the Delsarte LP's `r`-dependence, uncomputed, finite,
   and decidable. **It is the only remaining candidate for an unconditional proof
   of the ceiling, and it carries no gate.**

### R17.5 The LP r-ladder: the unconditional route is CLOSED (builder, 2026-07-29)

`experiments/delsarte_r_ladder.py`, every value a certified exact-rational
DUAL bound (never solver output alone; falsifier `LP(r) ≥ C(2r−1,r)`
passed at every r; r = 2 reproduces `notes/delsarte_lp.md` exactly). The
overshoot ratio LP(r)/C(2r−1,r): 2, 10, 15.5, **50.4** (r = 4 — already
over the prize's 28.4× budget), 129, 790, 3758, 12552, 137923 (r = 10 —
4856× over), with log₂-increments still GROWING and no sign of reversal;
r = 12 hits the note's own documented numerical-degeneracy ceiling. The
ε-degradation constant κ_r improves with r (0.50 → 0.08) but is
irrelevant against a diverging ε = 0 value. **Extrapolation to r = 63.5
is unnecessary: the Delsarte LP route to an unconditional ceiling proof
is closed**, confirming and sharply extending the note's §7. With R16
(archimedean frame: mode-12 tight wall) and this (LP frame: divergent
overshoot), every technique in R17's table is now priced: Weil/Stepanov
gated, Nullstellensatz silent, slice-rank circular, LP divergent. THE
statement (harith / RigidPair at char p) stands alone, fully fenced, with
its machinery machine-checked and its firing cells confirmed — and what
remains is genuinely new mathematics, not an unturned stone in the
standard toolbox.

Background notes: the R15 (n=64, q=11) confirmation cell OOM-killed at
~15 GB (naive witness storage at 4.4B leaves — same failure mode as the
old theta_prefactor crash; a streaming redesign could revisit); the
theorem stands on its two confirmed cells. v7 tail still computing.
scipy was missing from the environment and is now installed.

---

## R18 — MCA in normal form: it is the grand list challenge for LINES, and it binds one grid step earlier

*The other half of the prize. Headline: **MCA reduces to exactly the same
`2^128` target as the grand list challenge, one dimension up — and at the
conjectured radius `j = 520192` its first moment is already over budget by
`71.5` bits, so `δ*_C` for the FULL prize is `520191/2^20`, one grid step below
the list-side conjecture.* [DERIV — the reduction is proved below; the radius
revision needs adjudication against `[ABF26]`'s exact MCA definition, and I flag
it as the one claim in this section that changes a headline number.]*

### R18.1 The normal form — one lemma, and it is already in the repo [THM]

Fix a line `f₁ + γf₂` and a codeword `c`. For each `x` with `f₂(x) ≠ 0` put
`γ_x := (c − f₁)(x)/f₂(x)`. Then `(f₁+γf₂)(x) = c(x) ⟺ γ = γ_x`, so

```text
        agr(f₁ + γf₂ , c)  =  #{x : γ_x = γ}    (plus the f₂(x)=0 coordinates).
```

Since a witness needs `agr ≥ (1−δ)n > n/2`, **at most one `γ` can work for each
`c`** — two would need two values each attained more than half the time.

> **Lemma (one challenge per codeword).** The map `c ↦ γ_c` is well defined on
> `Λ_line := {c ∈ C : max_γ agr(f₁+γf₂, c) ≥ (1−δ)n}`.
> Hence `#{bad γ} ≤ |Λ_line|`.

**This is `FoldCoupling.gamma_unique_of_foldGamma_eq`, already proved.** The
keystone that was recorded as *"coupling = crystallinity, measured dead"* on the
list side is exactly the injectivity that MCA needs — **item 3's revival is
real, and it is not an analogy: same map `γ_x = (c−f₁)(x)/f₂(x)`, same lemma.**

Combining with `MCA.lean`'s affine argument (`mcaBadFrac = lineCloseFrac` when
the pair does not correlate-agree, `0` when it does):

> **MCA NORMAL FORM.**
> ```text
>       ε_mca(C, δ)  =  max over non-correlating pairs of  #{bad γ}/|F|
>                    ≤  max over lines of  |Λ_line| / |F| .
>       MCA admissible  ⟸  |Λ_line| ≤ ε*|F| = 2^128 .
> ```
> **The same numeral, the same object, one dimension up:** the grand list
> challenge bounds `|Λ(w,δ)|` for a *word*; MCA bounds `|Λ_line|` for a *line*.
> This is MCA's analogue of `prize_of_pairSep`, and the missing input is the
> line-list bound — call it `harith_line`.

### R18.2 The annealed verdict, and it moves the radius [DERIV — the headline]

`E|Λ_line| = |F| · E|Λ(w,δ)|`, so the MCA ledger is the list ledger **shifted by
`log₂|F| = 256`**:

```text
    j        q    annealed = log₂C(n,j) − q·256   line-list = annealed+256   list ceiling
  520193   4095            +199.53                      +455.53              450.20   both FAIL
  520192   4096             −56.49                      +199.51              123.17   list OK, MCA FAILS by 71.51
  520191   4097            −312.51                       −56.51              123.17   BOTH OK
  520190   4098            −568.54                      −312.54              123.17   both OK
```

* **List challenge:** holds at `520192` (`C(127,63) = 2^123.171 ≤ 2^128`, 4.83
  bits spare), fails at `520193`. Unchanged.
* **MCA:** its first moment at `520192` is `2^{199.51}` against a budget of
  `2^{128}` — **over by 71.51 bits.** And this is not a missing upper bound: a
  *random* non-correlating pair already achieves it. Bonferroni gives
  `P(Λ ≠ ∅) ≥ E|Λ| − E\binom{|Λ|}{2} = 2^{−56.49}(1 − 2^{−57})`, so
  `E_line[#bad γ] ≈ 2^{199.5}` and therefore **some line attains it**:
  `ε_mca(δ*) ≥ 2^{−56.5} ≫ ε* = 2^{−128}`.
* At `520191` MCA holds with **184.5 bits of margin** and the list ceiling is
  unchanged (`d0(4097) = 8192` still, `⌊520191/8192⌋ = 63`, `s = 4095 ≠ 0`, so
  `C(127,63)` again).

> **Therefore, if the prize requires both challenges at one radius,
> `δ*_C = 520191/2^20`, one grid step below the list-side conjecture `127/256`.**
> **[DERIV, flagged]** This revises a headline number and should be checked
> against `[ABF26]`'s MCA definition before it propagates. What is *not* in
> doubt is the mechanism: MCA's budget applies to a quantity `|F|` times larger
> than the list challenge's.

**Why exactly one grid step, and it is structural at `ρ = 1/2`.** The annealed
derivative is `d/dj[log₂C(n,j) − (n−k−j)L] = log₂((n−j)/j) + L = 256.02` at the
prize, while the normalisation gap between the two challenges is exactly
`L = 256`. **At rate `1/2` the annealed grid step *is* `log₂|F|`, so the two
challenges are separated by exactly one grid point** — not a coincidence of the
instance but a consequence of `ρ = 1/2`.

### R18.3 Item 2 — R13's criterion transfers, with one substitution [THM-shape]

The bad-`γ` event is a **syndrome-line-meets-ball** count: with `σ` the RS
syndrome map, `γ` bad ⟹ `σ(f₁) + γσ(f₂) ∈ Σ_{δn}` (the weight-`≤δn` syndrome
ball). So the annealed count is R13's `A`-formula with one extra factor `|F|`
for the line, and R13's collapse criterion becomes

```text
        LIST :  q·log₂|F|  >  log₂ C(n,j)
        MCA  :  q·log₂|F|  >  log₂ C(n,j) + log₂|F|        — one extra 256.
```

Same criterion, same gate status (R17: ungated), shifted by one field-size. The
census carries no MCA cells, but **it needs none: the shift is exact and the
list cells price both.**

### R18.4 Item 4 — honest scope: NOT one hypothesis, and the extra is named

At `520191` MCA needs `max_line |Λ_line| ≤ 2^{128}` against an annealed
`2^{−56.5}`: **the same 184.5-bit max-versus-mean statement as the list side**,
but for the line object. Does `harith` supply it? **Not as it stands.**

* `harith`/rigidity classifies same-syndrome *moves* within one fibre. `Λ_line`
  ranges over `|F|` different fibres — one per `γ` — and rigidity says nothing
  about how many of them are nonempty.
* The naive chain is circular: `|Λ_line| = Σ_{bad γ}|Λ_γ| ≤ #bad·2^{123.17}` and
  `#bad ≤ |Λ_line|`.

> **`harith_line` (named, open):** *for every non-correlating pair `(f₁,f₂)`, the
> number of `γ ∈ F` for which `f₁+γf₂` has a codeword at distance `≤ δn` is at
> most `2^{128}`.* It is the line analogue of the fibre-emptiness statement, it
> is **not** implied by `harith`, and it is the extra ingredient MCA needs. The
> prize is therefore **two arithmetic statements, not one** — and that is the
> honest answer to item 4.

### R18.5 What composes, and what the formalizer can take now [Lean-ready]

```lean
/-- One challenge per codeword: the MCA normal form's injectivity. -/
theorem gamma_unique_of_agr (f₁ f₂ : ι → F) (c : ι → F) (δ : ℚ) (hδ : δ < 1/2)
    {γ γ' : F} (hγ : (1-δ)*n ≤ agr (f₁ + γ • f₂) c) (hγ' : (1-δ)*n ≤ agr (f₁ + γ' • f₂) c) :
    γ = γ'                                   -- FoldCoupling.gamma_unique_of_foldGamma_eq

/-- MCA normal form: the bad set injects into the line list. -/
theorem mcaBadFrac_le_lineList (C) (δ) (f₁ f₂) :
    mcaBadFrac C δ f₁ f₂ ≤ (lineList C δ f₁ f₂).ncard / Fintype.card F

/-- Hence MCA from a line-list bound. -/
theorem mcaBoundHoldsFor_of_lineList (h : (lineList C δ f₁ f₂).ncard ≤ ε * |F|) :
    MCAErrorLE C δ ε
```

The first is done; the second is `MCA.lean`'s affine argument plus the lemma; the
third is arithmetic. **~120 lines, and it gives MCA its `prize_of_pairSep`.**

### R18.6 Net

1. **Normal form [THM]:** `ε_mca ≤ max_line |Λ_line|/|F|`, via "one challenge per
   codeword" — which is `FoldCoupling`'s already-proved keystone. **MCA is the
   grand list challenge for lines, at the identical `2^128` target.**
2. **`FoldCoupling` is revived** — dead on the list side, exactly right here.
3. **The annealed ledger is the list ledger shifted by `log₂|F|`**, and since at
   `ρ = 1/2` the annealed grid step equals `log₂|F|`, **the two challenges are
   exactly one grid point apart.**
4. **[DERIV, headline] MCA fails at `520192` by 71.5 bits — by a first moment,
   with a random line as witness — and holds at `520191` with 184.5 bits of
   margin. The full prize's `δ*_C` is `520191/2^20`.**
5. **Item 4, honestly: two statements, not one.** `harith_line` is named, is not
   implied by `harith`, and is now the MCA side's single open input.

### R18.6 The verbatim adjudication: separate radii, and R18 answers the paper's §5 question (2026-07-29)

The MCA and LIST boxes on page 5 of 2026/680, now read directly from the
PDF (poppler installed; scanner's convergent secondary evidence
confirmed): each challenge independently asks to "determine the largest
δ*_C" for ITS OWN quantity — ε_mca(C, δ*_C) ≤ ε* for MCA,
|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F| for LIST — with the LIST box's "as in the
grand MCA challenge" inheriting only the code setup. And the paper poses
the identification as ITS OWN open problem: "One might hope that in the
cases of interest to us, a good list decoding bound implies a good MCA
bound, so that both our grand challenges collapse to one. While this is
currently an open problem, some connections between these two notions
are known and presented in Section 5."

**Consequence — R18 reclassified, upward.** R18's ledger shift is not a
revision of the list-side δ* (there is no joint radius to revise); it is
(i) the program's CONJECTURED ANSWER TO THE SECOND CHALLENGE:
δ*_mca = 520191/2^20, one grid step below the list-side conjecture,
far above the Johnson radius (≈ 0.293 at ρ = 1/2) and one step short of
capacity — squarely in the regime the paper's Table 1 leaves open; and
(ii) a CONDITIONAL ANSWER TO THE PAPER'S §5 QUESTION: the two challenges
do NOT collapse — at ρ = 1/2 they differ by exactly one grid step,
because the annealed grid step log₂((n−j)/j) + 256 ≈ 256.02 equals the
challenges' normalization gap log₂|F| = 256 by construction. The
"double Johnson loss" the paper's §5 records for known implications is,
on the annealed ledger, actually a SINGLE GRID STEP at rate ½ — a much
tighter relationship than the known implications suggest. Both (i) and
(ii) are conditional on the same mechanism as the list side (annealed +
rigidity; harith_line for the max-vs-mean gap) — statuses unchanged, but
the object they attach to is now correct.

### R19.0 Preliminary: the twisted-move anchor, and MCA looks crystal-free (reasoner, 2026-07-29)

The line-side analogue of R12.1's anchor identity: anchoring at a bad γ₀,
every other bad γ gives a disjoint pair with syndrome difference a
prescribed MULTIPLE of the direction v = σ(f₂) — twisted moves, indexed
by λ = γ − γ₀ (the naive weight-bound version is vacuous at the prize;
the λ-indexing is what bites). Measured at n = 16, q = 3, t = 4: the
λ = 0 fibre is EXACTLY the block count B(B−1) = 12 (both primes), while
λ ≠ 0 fibres are structureless (mean 1.2–1.6, max 6–7 vs 12; the dense
q = 2 control behaves as expected). Mechanistically right: telescoping
lives at the ZERO syndrome; λv has no cyclotomic structure. CONSEQUENCE,
upgrading R18.6 from arithmetic to structure: harith_line appears to be a
PURE-GAS statement — the list challenge budgets annealed + crystal
(123.17 of 128), the MCA challenge budgets annealed + log₂|F| with NO
crystal term. The two challenges pay for different mechanisms; that is a
better answer to the paper's §5 than the grid-step coincidence alone.

**Decisive caveat, correctly flagged: v is ADVERSARY-CHOSEN.** The
measurement used random v. A block-structured f₂ makes v crystalline and
λv might inherit block structure for many λ, reviving a crystal term.
The decisive experiment (queued to the builder): rerun with v = σ(f₂)
for f₂ a union of μ_D-cosets and other structured choices, n = 16/32,
p ≥ 193. Gas-level λ≠0 max ⟹ no-crystal reading holds; block orbits off
zero ⟹ harith_line acquires a crystal term and the budget changes. Also
noted: R15's equivariance transports to the line side only for
Galois-stable v — the structured-v case and the equivariance-surviving
case are the SAME case, a useful economy.

---

## R20 — elementary divisors and the commutant: one closes negatively, one closes as an equivalence

*Two prongs against `harith`. **Prong A: NO — the multiplicity `q/2` is a
single-row phenomenon, and every refinement trades it away faster than it saves
size; measured, 94 % of killer valuation profiles are flat.** **Prong B: the
naive Schur form is FALSE (orbit ≠ irrep), the true form is a TRANSITIVITY
statement, and it is equivalent to `harith` — but it localises the tower
induction to one nameable step.**

---

## PRONG A — elementary divisors

### R20.1 The mod-`p` map has no corank to exploit [THM]

Mod `P`, `ℤ[ζ]/P = F_p` and the band map is `c ↦ (c(g^r))_{r≤q}` — **the RS/BCH
parity-check matrix `H = (g^{ri})`, of full rank `q` by Vandermonde.** Its kernel
has dimension `n−q`; band-killing is not a rank defect at all. So the Smith
normal form of the *mod-`p`* map is trivial (`d_1 = … = d_q = 1`), and the whole
content is that `c` is a `±1` vector inside a huge kernel. **The elementary-divisor
structure, if any, must live over `ℤ[ζ]`, not over `F_p`.**

### R20.2 The right invariant is the CONTENT IDEAL, and `pairSep` already is it [THM]

Over `ℤ[ζ]` the natural Fitting-style object is
`I := (x_1, …, x_q) ⊴ ℤ[ζ]`, and

```text
        band-killing at p  ⟺  I ⊆ P  ⟹  p ∣ N(I) ,   and  N(I) ∣ gcd_r N(x_r) .
```

`gcd_r N(x_r)` is exactly the sweep's `gcd` column. **So `pairSep`'s gcd is the
Fitting-ideal invariant already** — the "upgrade" the prong proposes is a
refinement the repo has been computing all along, one level below the norm.

### R20.3 The trade-off theorem: multiplicity `q/2` is SINGLE-ROW [THM — the prong's answer]

R15's multiplicity came from `σ_u(x_r) = x_{ur}`: many band rows `r` map to one
fixed row, giving `q/2` distinct primes on the single element `x_1`. Now take any
object indexed by a row **set** `R` — a `k×k` minor, an elementary divisor, a
Fitting ideal of level `k`. Galois sends it to the object with rows `u·R`, so a
prime `σ_u(P)` divides *that* object, and to accumulate multiplicity on one
object we need `u·R = R` for many `u`.

> For `R = {1,…,q}` the band in `(ℤ/2^20)^×`: `u·band` is the `u`-scaling of
> `{1,…,4096}`, which equals `{1,…,4096}` **only for `u = 1`.** The setwise
> stabiliser is trivial. **Multiplicity collapses from `q/2 = 2048` to `1`.**

And the archimedean size moves the other way. A `q×q` generalised Vandermonde
minor in roots of unity obeys only Hadamard, `|det| ≤ q^{q/2}`:

```text
        log₂|minor| ≤ (q/2)·log₂q = 24 576 bits    vs    log₂|x_r| ≤ log₂(2t) = 19 bits
                                                   size penalty factor  1293×
```

**Both ends move the wrong way**: forced divisibility `÷2048`, archimedean cost
`×1293`. The ideal refinement (R20.2) is the mirror image — a *smaller* object
(good) with multiplicity `1` (bad) — and nets out worse for the same reason.

> **Answer to the prong's question (2): NO, and the two requirements are
> incompatible by construction.** Exponent `q/2` is available *only* for
> single-row objects, and among single-row objects R16.4 measured the archimedean
> geometric mean pinned at `2^{9.58}` — equal to the random-polynomial Mahler
> constant `e^{−γ/2}·2√t`, with only `γ/(2 ln 2) = 0.4164` bits of slack.
> **Multiplicity and size are two consequences of the same single-row indexing;
> you cannot vary one without the other.** Mode 12 was not an accident of the
> norm — it is the whole filtration.

### R20.4 Falsifier: the filtration is measurably FLAT [MEASURED]

Valuation profiles `v_ℓ(N(x_r))` across the band, on the sweep's accidental
killers (`ℓ ≡ 1 mod n`, i.e. the genuinely forced content):

```text
    profiles seen : (1,)×99   (1,2)×3   (1,0)×2   (2,)×1
    ALL-ONES (no filtration) : 99 of 105  =  94 %
```

**The forced `p`-content is exactly one at each band row and nothing deeper** —
no second elementary divisor, no higher Fitting level. (The designated prime `p`
shows richer profiles — `(2,2,2)`, `(3,2,3,4,3)` — but those pairs were
*constructed* to kill at `p`; the extra valuation is selection, not force. Only
29 % of those are flat, and the contrast is itself the check that the 94 % is
measuring forced content.)

**Prong A verdict: closed negatively, with a mechanism and a measurement.**

---

## PRONG B — the commutant

### R20.5 The naive Schur form is FALSE, and the reason is orbit ≠ irrep [CORRECTION]

The degeneracy theorem gives **irrep dimensions**. Our `C(B,j)` is an **orbit
size** — the `S_B`-orbit of a `j`-subset of blocks. They are different objects
and they do not agree:

```text
        orbit   C(128,63)                        = 2^124.149
        irrep   dim S^{(65,63)} = C(128,63)−C(128,62) = 2^119.690    (ratio 0.0455)
        actual fibre ceiling  C(127,63)          = 2^123.171
```

Comparable in log, but the fibre count is the orbit, not the irrep. **The
analogy must be stated at the orbit level or it is a pun.**

### R20.6 The true statement is TRANSITIVITY, and it is an equivalence [THM-shape]

Let `G := {T : bijections of the configuration space with E ∘ T = E}` — the
*fibre-preserving* commutant (note `Rigidity.twist` is **not** in `G`: it maps
fibre `z` to fibre `ζ⋆z`, permuting fibres rather than preserving them).

> **A symmetry group gives a LOWER bound on fibres, never an upper one.** Every
> fibre is a union of `G`-orbits, so `|fibre| ≥ max orbit`. An upper bound needs
> the converse — that each fibre is a **single** orbit.

Hence the correct recasting, and it is an equivalence rather than a reduction:

```text
        harith   ⟺   every fibre is a single orbit of the known symmetry group
                 ⟺   G acts TRANSITIVELY on each fibre
                 ⟺   the char-p commutant is no larger than the char-0 one.
```

**This converts the banked null results into the empirical form of the
hypothesis, exactly as the prong proposes.** The hidden-operator tests returned
DUST — 31 orbits of size exactly 2 under the full `AGL(1,ℤ/32)`, `0/62`
homometric — which reads: *transitivity held everywhere except at the one
anomaly, where it failed and the failure was certified accidental by
`pairSep`.* That is precisely "no hidden symmetry, up to certified accidents".

### R20.7 Which face inducts on the tower — and where it breaks [assessment]

`harith` is a statement about one fibre; transitivity is a statement about a
group action, and group actions compose along the tower. R10's fold recursion is
exact:

```text
        N_{v+1}(m,z) = Σ_{a+b=m} Σ_{z₂} N_v(a, z − twist ζ z₂) · N_v(b, z₂)
```

so a level-`(v+1)` fibre element is a pair `(A,B)` with
`E(A) + twist_ζ E(B) = z`. If every level-`v` fibre is a single orbit, the pairs
with a **fixed** splitting `(E(A), E(B))` form a product of orbits — transitivity
propagates. **The induction fails on exactly one thing: two different splittings
`(z₁,z₂) ≠ (z₁',z₂')` with `z₁ + twist z₂ = z₁' + twist z₂' = z`.** Those are
the cross-terms, and they are precisely the sporadics.

> **So the tower induction reduces `harith` to a single per-level statement:**
> ```text
>   (FOLD-TRANS_v)  the fold convolution introduces no fibre element outside the
>                   product of the level-v orbits — i.e. no two distinct
>                   splittings of the same z are both realised by non-block pairs.
> ```
> This is *not* weaker than `harith` (they are equivalent by induction), but it
> is **local to one level and one operation**, which `harith` is not. It is the
> right shape for the formalizer's Stone–von Neumann rigidity: SvN gives
> uniqueness of the level representation; `FOLD-TRANS` is the statement that the
> gluing is unique too.

### R20.8 Lean-ready fragments [namespace `Proxigap.Domain.Commutant`, flagged for the formalizer]

```lean
/-- The fibre-preserving commutant of a syndrome map. -/
def Commutant {α β : Type*} (E : α → β) : Submonoid (Function.End α) :=
  { carrier := {T | ∀ a, E (T a) = E a}, .. }

/-- Fibres are unions of orbits: the LOWER bound, unconditional. -/
theorem card_orbit_le_card_fibre (E : α → β) (T ∈ Commutant E) (a : α) :
    (orbit T a).ncard ≤ {x | E x = E a}.ncard

/-- Transitivity is the upper bound, and it is `harith`. -/
def FibreTransitive (E : α → β) (G : Submonoid (Function.End α)) : Prop :=
  ∀ a b, E a = E b → ∃ T ∈ G, T a = b

theorem harith_iff_fibreTransitive : Harith ↔ FibreTransitive Ew blockPermGroup

/-- The per-level induction step (open). -/
def FoldTrans (v : ℕ) : Prop :=
  ∀ z, ∀ (A B A' B' : _), Ew A + twist ζ (Ew B) = z → Ew A' + twist ζ (Ew B') = z →
    (Ew A, Ew B) ≠ (Ew A', Ew B') → IsBlockPair (A,B) ∧ IsBlockPair (A',B')
```

`Commutant`/`FibreTransitive` do not collide with `Multiplicity15` or the
Stone–von Neumann namespace; `harith_iff_fibreTransitive` is the join point.

### R20.9 Net

| prong | verdict | price |
|---|---|---|
| A elementary divisors | **closed negatively** | multiplicity is single-row: `÷2048` forced, `×1293` size; profiles measurably flat (94 %) |
| B commutant | **equivalent, not weaker** | naive Schur false (orbit ≠ irrep); true form is transitivity; DUST tests are its empirical form |

**The one thing gained:** Prong B localises `harith` to `FOLD-TRANS_v`, a
per-level statement about one convolution, which is the first form of the
hypothesis that is *local in the tower*. Whether that is tractable is open — but
it is the face to hand the Stone–von Neumann work, and it is strictly better
posed than "no non-block kill at `n = 2^20`".

### R12.7-CORRECTION (2026-07-29, Metaplectic.lean audit)

Two convention errors in R12.7's S/T verdict, caught by the formalizer's
audit of the harness itself and now theorems: (1) the "(S·T_quad)³ = c·I
exact hit" was a MISREADING — the harness compares against c·S² = c·n·J,
so the measured relation is scalar × PARITY, the standard SL₂
normalization (`incompatible_of_scalar_and_parity`: for n ≥ 3 the two
forms are mutually exclusive, not two normalizations of one fact). The
anomaly scalar and its closed form stand; the "to the identity"
interpretation (the orchestrator's) does not. (2) The harness's T_quad
is ζ_n^{j²} = τ^{2j²} — the SQUARE of the Weil quadratic phase, a
level-2 character to which complete_square_measured does not apply;
re-run with τ of order 2n queued to the builder as the prerequisite for
assembling the operator identity in Lean.

---

## R21 — FOLD-TRANS: the induction is faithful, transparent, and DEGENERATE

*The tower attack on `harith`, with the cyclic/Fock/super algebra. **Verdict: the
frame is correct and it clarifies everything, but it does not distribute the
difficulty — every level below the top is annealed-vacuous by `≥ 524 265` bits,
and `100 %` of the content sits in the single fold `v = 19 → 20`.** Two
corrections along the way: the commutant must be a **groupoid**, and the super
hazard does not materialise — the twist prevents it.*

### R21.1 The cyclic normal form is right, and it names the stabiliser [THM]

Under block transitivity a fibre is `G/Stab(anchor)`, and the stabiliser is
explicit: an anchor `M` with `j_M` full blocks inside and `j_c` full blocks in
the complement has `Stab = S_{j_M} × S_{j_c}` inside `S_{j_M + j_c}`, so

```text
        Λ_max = [S_{j_M+j_c} : S_{j_M} × S_{j_c}] = C(j_M + j_c, j_M) ,
```

which is `Anchored.lean`'s count, exactly. **The `R/Ann` language is faithful and
the three appearances (R20 prong A's ideal, prong B's orbit, SvN's orbit basis)
are one concept — index of a stabiliser.** Adopted as the organising vocabulary.

### R21.2 CORRECTION: the commutant is a GROUPOID, not a group [my R20 phrasing was loose]

Two degeneracies bracket the naive reading:

* **Domain permutations give nothing.** If `π ∈ S_{μ_n}` satisfies `E(πM) = E(M)`
  for all `m`-subsets, then comparing `M, M'` differing in one point gives
  `x^r − y^r = (πx)^r − (πy)^r` for all `x,y` and `r ≤ q`; at `r = 1` this forces
  `π` to be a translation, hence `π = id` on `μ_n`. **The permutation commutant
  is trivial.**
* **Fibre bijections give everything.** The group of all bijections of one fibre
  is `S_{|fibre|}`, which is transitive by fiat. **"Transitivity of the full
  commutant" is vacuous.**

The meaningful object is between them: the **block-move groupoid** of *partial*
bijections `M ↦ (M ∖ 𝔟_i) ∪ 𝔟_j`, defined only when `𝔟_i ⊆ M` and `𝔟_j ∩ M = ∅`.
So the correct statement is

```text
        harith  ⟺  every fibre is a single orbit of the BLOCK-MOVE GROUPOID
```

— and `FibreTransitive` in `Commutant.lean` must quantify over a *specified*
groupoid, not over "the commutant". **This matters for the Lean statement and I
was imprecise in R20.8; the fix is one word (`Submonoid` → a specified partial
action) and it is recorded here.**

### R21.3 The level-`(v+1)` groupoid is NOT the tensor square — it is strictly bigger [THM]

`μ_{2^{v+1}} = μ_{2^v} ⊔ ζμ_{2^v}`, and since `D = d0(q)` depends only on `q`,
**both halves are unions of `μ_D`-blocks**: `B_{v+1} = 2B_v`. Now the key
observation:

> For `r ≤ q < D` every block sum vanishes (`psum_block_eq_zero`), so **any**
> rearrangement of whole blocks preserves the band syndrome — including blocks
> moved **across** the coset split.

Hence the level-`(v+1)` block groupoid is `S_{2B_v}`-shaped, not
`S_{B_v} × S_{B_v}`:

```text
        [S_{2B_v} : S_{B_v} × S_{B_v}] = C(2B_v, B_v) ;   at B_19 = 64 :  C(128,64) = 2^124.17 .
```

**The super-tensor-square prediction is false as an equality — the truth is
strictly larger, by exactly the ceiling's own binomial.** (That the growth index
*is* `C(2B,B)` is not a coincidence: the ceiling `C(B_v, j)` and the groupoid
index are the same combinatorics, which is why `Λ_max` doubles its block count
per level.)

### R21.4 The super hazard does NOT materialise — and the reason is the twist [THM]

The candidate grade involution is the half-swap `σ : A ⊔ ζB ↦ B ⊔ ζA`. Then

```text
        E(σM) = E(B) + twist_ζ E(A)  ,   E(M) = E(A) + twist_ζ E(B) ,
        equal  ⟺  (1 − twist_ζ)(E(A) − E(B)) = 0  ⟺  E(A) = E(B) ,
```

because `ζ^r ≠ 1` for every `1 ≤ r ≤ q < n`. **So the `ℤ/2` that would carry the
grading is not in the commutant at all**, except on the measure-zero locus
`E(A) = E(B)`. There are no sign-twisted phantom operators to mistake for hidden
symmetry: **the fold's twist is exactly what forbids them.** The hazard is real
in the Fock analogy and absent in our instance, and the discriminating fact is
`twist_ζ ≠ id` on the band — a one-line check.

### R21.5 The band crux, quantified — and it is the OPPOSITE of "new rows" [THM, the crux]

The prong asked which band rows are *new* at each level. **None are.** The
level-`(v+1)` syndrome is the image of the level-`v` pair under a **surjective**
linear map with `q`-dimensional kernel:

```text
        (z₁, z₂) ∈ F^q × F^q  ⟼  z₁ + twist_ζ z₂ ∈ F^q .
```

The fold **loses** `q` dimensions of level-`v` data rather than adding rows.
Consequently (R10's recursion, exactly)

```text
        fibre^{(v+1)}(z)  =  ⨆_{(z₁,z₂) : z₁ + twist z₂ = z}  fibre^{(v)}(z₁) × fibre^{(v)}(z₂),
```

a disjoint union over `|F|^q` splittings. Under level-`v` transitivity each
factor is a single block orbit, so two elements of the level-`(v+1)` fibre are
related by a block move **iff they share a splitting**. Therefore:

> **`FOLD-TRANS_v` ⟺ at most one splitting `(z₁,z₂)` of `z` has both level-`v`
> fibres nonempty.**

And the annealed number of realised splittings is
`(#nonempty level-v fibres)²/|F|^q` = the annealed level-`(v+1)` fibre count =
R13's `A`. **So `FOLD-TRANS_v` is the annealed criterion at the worst `z` — the
same max-versus-mean statement, one level down.** The induction is *faithful*
(nothing is lost) but it is *not a reduction*.

### R21.6 The degeneracy — the headline [computed]

With `q = 4096` fixed (it must be: `D = d0(q)` is the block size and the tower
keeps `D`), `annealed_v = log₂C(2^v, δ2^v) − q·256`:

```text
    v      n_v      m_v     log₂C(n_v,m_v)     annealed_v     B_v = n_v/D
   13     8192     4064          8 184.8      −1 040 391.2        1
   16    65536    32512         65 524.8        −983 051.2        8
   19   524288   260096        524 255.1        −524 320.9       64
   20  1048576   520192      1 048 519.5             −56.5      128
```

> **`FOLD-TRANS_v` is annealed-vacuous at every `v ≤ 19`, by at least `524 265`
> bits, and becomes nontrivial only at `v = 19 → 20`.** The tower induction does
> **not** distribute the difficulty across twenty levels — it **concentrates**
> `100 %` of it in the final fold. The base case is free all the way to `v = 19`;
> the single remaining step is `harith` itself.

That is the honest verdict on the frame: it is the right normal form, it explains
the ceiling's `C(B,j)` and the groupoid growth `C(2B,B)` in one stroke, and it
converts `harith` into a statement about **one** convolution — but that
convolution is a union bound over `|F|^q = 2^{1 048 576}` splittings, which is
R9's arc count and R13's criterion in a fourth costume.

### R21.7 Wall-check: why this is not `FoldCoupling`'s dead keystone

`FoldCoupling` couples **codewords across challenges** on a line — a metric
statement (`relDist_foldGamma_le`, a coupling between `f` and its `γ`-folds), and
it was measured dead because "coupling = crystallinity". `FOLD-TRANS` couples
**fibres across levels of the domain tower** — a structural statement about the
groupoid, with no metric in it and no `γ`. They are genuinely different
mechanisms (and R18 showed `FoldCoupling`'s keystone is alive on the *MCA* side,
where it is the one-challenge-per-codeword injectivity).

**But the net is the same, for a different reason.** `FoldCoupling` was *dead*
(the hypothesis is false); `FOLD-TRANS` is *empty* below the top level and
*equivalent* at the top. **A route that is vacuous where it applies and circular
where it bites is not an advance in strength — only in clarity.** Stated so the
ledger does not over-credit it.

### R21.8 Builder spec — and my recommendation is DO NOT RUN IT

The proposed computation ("the actual fibre-preserving commutant at `n = 8,16,32`,
its dimension and generators") **collapses to the PTE-pair census**, by R21.2:
the fibre groupoid is the complete graph on each fibre, so the only content is
*"does it equal the block-move groupoid"*, i.e. *"are there sporadic pairs"* —
which is precisely `n_sporadic_pairs` in the existing checkpoint. **It has been
run; the verdict is R12.5 and R13.** Re-running it in commutant vocabulary would
produce the same numbers with new names.

The one variant that is *not* already banked, is cheap, and would test R21.3–4
directly:

> **SPEC (small, optional).** At `n = 32, 64` with `q` in the sparse regime,
> verify the two structural predictions rather than re-measuring the census:
> **(a)** every whole-block permutation *across* the coset split preserves the
> syndrome (predicted: yes, unconditionally, `r ≤ q < D`); **(b)** the half-swap
> `A ⊔ ζB ↦ B ⊔ ζA` preserves the syndrome **only** when `E(A) = E(B)` (predicted:
> yes, so no graded phantom). Both are one-line checks over the existing census
> data and would confirm/refute R21.3 and R21.4 at negligible cost. If either
> fails, the Fock frame is wrong and that is worth knowing; if both hold, the
> frame is confirmed and closed.

### R21.9 The induction step, in `Commutant.lean` vocabulary [Lean-ready]

```lean
/-- Block-move groupoid: partial bijections swapping a full block in for one out. -/
def BlockMoves (D : ℕ) : Set (Finset F → Option (Finset F)) := …

def FibreTransitive (E : Finset F → σ) (D : ℕ) : Prop :=
  ∀ M M', E M = E M' → Reachable (BlockMoves D) M M'

/-- The per-level step, and the only nontrivial one (R21.6). -/
def FoldTrans (v : ℕ) : Prop :=
  ∀ z, Set.Subsingleton {p : σ × σ | p.1 + twist ζ p.2 = z ∧
        (fibre v p.1).Nonempty ∧ (fibre v p.2).Nonempty ∧ ¬IsBlockSplitting p}

theorem fibreTransitive_succ_of (h : FibreTransitive (E v) D) (hf : FoldTrans v) :
    FibreTransitive (E (v+1)) D            -- the induction, faithful

theorem foldTrans_of_annealed_lt_one (h : annealed v < 1) : FoldTrans v
                                          -- vacuous for v ≤ 19; NOT available at v = 20
```

**`FoldTrans 19` is the whole prize.** Everything below it is
`foldTrans_of_annealed_lt_one`, which is arithmetic.

### R21.10 Net

| ingredient | verdict |
|---|---|
| cyclic normal form | **correct and adopted** — `Λ_max = [S_{j_M+j_c} : S_{j_M}×S_{j_c}]` |
| commutant as a group | **corrected to a groupoid** — the permutation commutant is trivial, the fibre-bijection group is everything |
| Fock / tensor square | **false as an equality** — cross-split block moves give `S_{2B}`, index `C(2B,B)` larger |
| super hazard | **does not materialise** — the half-swap fails because `twist_ζ ≠ id` on the band |
| band crux | **no new rows; `q` rows are LOST** — the fold is a `q`-corank projection, so `|F|^q` splittings |
| the induction | **faithful but degenerate** — vacuous for `v ≤ 19` by `≥ 524 265` bits, `100 %` of content at `v = 19 → 20` |

---

## R22 — the (L, δ) phase plane: scale-invariance confirmed in `L`, and a BEYOND-JOHNSON unconditional region

*Take-a-limit adjudication. **Verdict on (1): the gap is invariant in `L` to within
2.5 % — no corner — but it is NOT invariant in `n`; it is `1 + ½log₂(δn) ≈ ½log₂n`,
mode 12's entropy again. Verdict on (2): at `L = 256` R15's criterion fires for
every `δ ≤ 0.459224 = 1.568 × Johnson`, and the census already confirmed firings
above Johnson. That is an unconditional beyond-Johnson determination of the fibre
ceiling — and it was in hand without our noticing.**

### R22.1 The two curves, exactly [computed]

Coordinates: `L = log₂|F|`, `δ` the radius, `n = 2^20`, `ρ = ½`, so `q = n(½−δ)`.

```text
   CAPACITY (annealed budget exhausted)     H₂(δ) = (½ − δ)·L
   R15 FIRING (rigidity is a theorem)       L ≥ L_R15(δ) := [1 + ½log₂(δn)] / (½ − δ)
```

**Correction to R16 carried here:** the criterion must hold for *every* move
half-size `t ≤ min(m̄, n−m̄) = δn`, so the honest constant is `1 + ½log₂(δn)`, not
`1 + ½log₂t*`. At the prize that is `10.494`, not `10.000` — R16's headline
`10.000` used the *dominant* `t*`, and the worst case is `10.494`. Everything
below uses the worst case.

```text
 δ        δ/J     q         t_max      1+½log₂t   L_R15    fires at L=256?
 0.1000   0.34    419430    104858      9.339      23.3     YES
 0.2929   1.00    217160    307128     10.114      48.8     YES   ← Johnson
 0.4000   1.37    104858    419430     10.339     103.4     YES
 0.4500   1.54     52429    471859     10.424     208.5     YES
 0.4592   1.57     42782    481506     10.439     255.8     YES   ← boundary at L=256
 0.4700   1.60     31457    492831     10.455     348.5     no
 0.4961   1.69      4096    520192     10.494    2686.7     no    ← the prize point
```

### R22.2 (1) The gap function — invariant in `L`, entropic in `n` [THM]

In the natural coordinate `(½ − δ)` the two boundaries are exact multiples:

```text
      ½ − δ_R15(L) = [1 + ½log₂(δn)] / L ,      ½ − δ_cap(L) = H₂(δ)/L ≈ 1/L
      RATIO  =  (1 + ½log₂(δn)) / H₂(δ)  —  the gap function.
```

Measured across four orders of magnitude in `L`:

```text
  L =   64 : δ_R15 = 0.340275 (1.16×J)   δ_cap = 0.484386 (1.65×J)   ratio 10.230
  L =  256 : δ_R15 = 0.459224 (1.57×J)   δ_cap = 0.496094 (1.69×J)   ratio 10.439
  L = 1024 : δ_R15 = 0.489761 (1.67×J)   δ_cap = 0.499023 (1.70×J)   ratio 10.485
  L = 5120 : δ_R15 = 0.497950 (1.70×J)   δ_cap = 0.499805 (1.71×J)   ratio 10.497
```

> **Scale-invariance in `L` is CONFIRMED.** The ratio moves only from `10.230` to
> `10.497` across `L ∈ [64, 5120]` — a `2.5 %` window. **There is no factor-8
> corner**; the best value `10.23` occurs at `L = 64`, where the capacity radius
> itself has dropped to `0.4844`, so nothing is gained. Raising `L` moves both
> curves together, which is exactly why R16's "needs `2^2560`" and R22's
> "`δ_R15 → δ_cap` only as `L → ∞`" are the same statement.

> **But it is NOT invariant in `n`.** The constant is `1 + ½log₂(δn) ≈ ½log₂n`:
> ```text
>       n = 2^8 : 4.44     2^12 : 6.44     2^16 : 8.44     2^20 : 10.44     2^24 : 12.44
> ```
> **The gap is the entropy of the defect, mode 12, in phase-plane coordinates.**
> It shrinks for smaller `n` — at `n ≤ 2^2` it would close — and grows for
> larger. `n = 2^20` is fixed by the prize, so this is information, not leverage.

### R22.3 (2) The unconditional region — and it reaches **1.57× Johnson** [THM, the finding]

R15's criterion is a *theorem* and it is *ungated* (R15.5). Wherever it fires,
`RigidPair` holds at `p`, hence by `Anchored.lean` the fibre ceiling
`C(B−1, ⌊m̄/D⌋) + 1` is **exact**, with `D = d0(q)`, `B = n/D`.

```text
      At L = 256, n = 2^20, ρ = ½ :   R15 fires for every  δ ≤ 0.459224  =  1.568 × Johnson.
```

**This is not merely arithmetic — the census confirmed it.** R15.5's firing cells,
read at `ρ = ½` (`δ = ½ − q/n`):

```text
      (n=32,  q=5,  p=12289) : δ = 0.34375  = 1.174 × J     CONFIRMED, zero sporadics
      (n=64,  q=11, p=12289) : δ = 0.32813  = 1.120 × J     CONFIRMED
      (n=32,  q=7,  p=12289) : δ = 0.28125  = 0.960 × J
      (n=64,  q=15, p=12289) : δ = 0.26563  = 0.907 × J
```

**Two of the four confirmed firings are already above Johnson.** The
beyond-Johnson determination is empirically live, not just a curve.

**Three zones at `L = 256`, and the prize is in the third:**

```text
   δ ≤ 0.4592  (1.57×J)   rigidity PROVED  (R15, ungated theorem) — ceiling exact
   0.4592 < δ ≤ 0.4938    rigidity PREDICTED (R13's counting criterion, π*_global
                          = log₂3/(½−δ) ≤ L) — believed, unproved
   0.4938 < δ ≤ 0.4961    even the counting heuristic fails: sporadics survive globally.
                          ***THE PRIZE POINT δ* = 0.496094 LIVES HERE.***
```

> That is a sharper statement of why the prize is hard than any we have had:
> **the prize radius is the only regime where the counting heuristic itself does
> not collapse**, and it sits `0.0023` above the heuristic's own boundary.

### R22.4 Wall-check — three caveats, stated before the claim propagates

1. **The theorem is about the SUBSET-FIBRE problem.** R15 proves rigidity for
   `±1/0` difference vectors `c = 1_A − 1_B`, i.e. for `Rigidity.fiber`. The
   transfer to the *codeword list* runs through `Dictionary.card_fibre_le_listSize`
   and `Anchored.lean`'s `rigidity ⟹ ceiling`; the chain exists and is
   machine-checked at the prize instance, but **it must be re-instantiated at
   `(δ, L) = (0.4592, 256)` before "beyond-Johnson list bound" is claimed.**
   [flagged — this is the one step I have not verified at these parameters]
2. **This is the ceiling half only.** The full "challenge answer" also needs a
   violating family above `δ`. `GDCeiling`'s witness is at `j = 520192`, above
   the R15 region, so what is unconditional here is **exact determination of the
   fibre ceiling on `[0, 0.4592]`**, not determination of `δ*_C`.
3. **Reconciliation with the literature and with our own negatives.** The region
   requires `L ≳ 10.5/(½−δ)` — at `δ = 0.4` that is `L ≥ 103.4 ≈ n^{5.2}`, a
   *polynomially* large field, not a super-polynomial one. What makes it possible
   is not field size alone but the **smooth (multiplicative-subgroup) domain**:
   R15's mechanism is cyclotomic and has no analogue for a generic evaluation
   set. So there is no conflict with beyond-Johnson hardness for general RS
   codes, and none with `[ABF26]` Table 1, which is stated for arbitrary domains
   and below `δ_min`. **The claim is: for `RS[F, μ_n, k]` with `ρ = ½` and
   `L ≥ 10.5/(½−δ)`, the fibre ceiling is exactly `C(B−1,⌊m̄/D⌋)+1`.**

### R22.5 Lean-ready [namespace `Proxigap.Domain.PhasePlane`]

```lean
/-- R15's criterion as a curve in the (L, δ) plane. -/
def R15Fires (n : ℕ) (δ : ℚ) (L : ℚ) : Prop :=
  (n * (1/2 - δ) / 2) * L ≥ (n/2) * (1 + Real.logb 2 (δ * n) / 2)

theorem rigid_of_r15Fires (h : R15Fires n δ L) : RigidPair …      -- R15.4, instantiated
theorem ceiling_exact_of_r15Fires (h : R15Fires n δ L) :
    Λ_max = (blockCount (d0 q) - 1).choose (m / d0 q) + 1          -- + Anchored

/-- The prize point is NOT in the region, by 10.494. -/
theorem not_r15Fires_prize : ¬ R15Fires (2^20) (127/256) 256
```

The last is `decide`-able arithmetic and worth having as the formal record of
mode 12's phase-plane form.

### R22.6 Net

| question | verdict |
|---|---|
| gap invariant in `L`? | **YES**, `10.23 → 10.50` over `L ∈ [64,5120]`; no corner exists |
| gap invariant in `n`? | **NO** — it is `1 + ½log₂(δn) ≈ ½log₂n`; mode 12 in phase-plane form |
| beyond-Johnson unconditional region? | **YES — `δ ≤ 0.4592 = 1.57×J` at `L = 256`**, with 2 of 4 census firings already above `J` |
| does it reach the prize? | **No.** Prize `δ* = 0.4961` needs `L ≥ 2687`; it sits in the zone where even R13's heuristic fails |

**The one action item:** re-instantiate the `fibre → list` transfer at
`(δ, L) = (0.4592, 256)`. If it goes through, the program owns an unconditional
beyond-Johnson list determination for smooth-domain RS codes — a publishable
result independent of the prize, and one that has been sitting in R15 unnoticed
since it was proved.

## R23 — the literature adjudication: the mechanism confirmed, and harith has no prior art (2026-07-29)

Scanner's online round, two sweeps, primary sources (680's own Appendix C
verbatim; Kam26 full text in refs/; KKH26 corroborated two ways, its own
PDF 403-blocked; CGHLL26 abstract only — flagged).

**R23.1 The 2026 near-capacity lower bounds use OUR mechanism, and stop
Ω(1/log n) short of our question.** The constructions in [KKH26] (as
restated with proofs in 680 App. C) and [Kam26] are identical in
structure: compose with x ↦ x^m, take r-subsets S of the size-s image
subgroup, and the bad codeword V̂_S(x^m) − f₀ − γf₁ agrees with the line
on ψ^{−1}(S) — a union of r FULL COSETS of μ_m. This is verbatim the
coset/divisor-lattice mechanism of Tower.kkhCodeword and
psum_block_eq_zero — no character sums, no alien structure anywhere in
either paper; the only extra ingredient is number-theoretic (many
distinct subset-sums: 680 via q > s^{s/2}, Kam26 via quantitative
Linnik). LITERATURE CONFIRMATION OF LATTICE EXTREMALITY. And the
radius: all sources explicit that the failures live at δ_min − Ω(1/log n)
— a LOGARITHMIC distance below capacity, not the single-grid-step (1/n)
scale of our conjectured δ*. The one-grid-step question is untouched by
the cited literature; it is this program's own. [Builder queued: implement
the KKH/Kam26 construction at n = 32/64 with the census machinery and
verify its pairs land in our block taxonomy — expected: they ARE crystal.]

**R23.2 harith has NO prior art — and the one adjacent paper says so
itself.** The entire mod-p vanishing-sums literature is one paper:
Lam–Leung 1996 (arXiv:math/9605216, the finite-fields companion to their
char-0 classification). Verbatim: "we are left with NO VIABLE CONJECTURE
on the structure of the weight set W_p(m) in characteristic p." Its one
positive result (W_p(m) contains all weights > d = (p^k−1)/m) lives at
weight ~2^236 at our parameters — vacuous by ~230 bits against every
census t — and treats ONLY single power sums (w = 1); no paper anywhere
addresses the joint system (w ≥ 2), which is harith's object. The mod-p
PTE search found only the trivial reduction direction. CONSEQUENCE: the
program's censuses, certificates, and machine-checked reductions are the
state of the art for harith, full stop — and where the field's own
experts stopped at "no viable conjecture," this program has one: harith
with 16× slack, backed by ~20/20 exact census hits, per-witness prime
certificates, and a complete impossibility fence.

---

## R24 — the layer sum: 100.8 bits of slack, and Break 2 is the reverse dictionary localised

*Break 2. **The arithmetic is decisively favourable — the layer sum totals `2^27.16`
against a `2^128` budget, `100.8` bits of slack, and the KKH constructions attain
the ceiling exactly inside the region. But the per-layer bound is NOT the
Dictionary's bijection: for a general received word the layer is a fibre of an
`f`-TWISTED syndrome map. Break 2 is the reverse dictionary, localised to one
layer — and it now needs only a `poly(n)` factor.***

### R24.1 Monotonicity — CONFIRMED, so every layer is covered at once [THM]

```text
        L_R15(δ) = [1 + ½log₂(δn)] / (½ − δ)
```

is **strictly increasing in `δ`** (numerator increases, denominator decreases).
Hence **R15 firing at `δ` implies firing at every `δ' ≤ δ`**: smaller radius ⟹
larger `q'` ⟹ easier criterion, exactly as the round supposed. **One firing at
the top radius makes every layer of the sum unconditional** (modulo Break 1).

### R24.2 The layer decomposition, and the `d0`-run closed form [THM-shape]

By `Dictionary.mem_fibre_iff_agreement`, a layer is indexed by the *exact*
agreement size `m' = n − u` (`u` = error weight), with syndrome depth
`w' = m' − k` and, at `ρ = ½`, `q' = n(½ − δ') = n/2 − u`. The map `c ↦ S`
(agreement set) is injective for `m' ≥ k`, so

```text
        |Λ(f, δ)|  =  Σ_{u ≤ δn}  #{admissible agreement sets of size n−u} .
```

`D' = d0(n/2 − u)` jumps only at `u = n/2 − 2^s`, so the sum decomposes into
**runs of constant `D`**, and inside a run `j' = ⌊(n−u)/D⌋` takes each value for
exactly `D` consecutive `u` — giving the closed form

```text
        Σ_run = Σ_{j'} (multiplicity) · (C(B−1, j') + 1),   full row ⟹ D·(2^{B−1} + B).
```

At `δ = 0.459224`, `n = 2^20`, `k = 2^19` (`j_max = 481 531`):

```text
     D          B     u-range                #layers      run total
     65536     16  [458752, 481531]           22 780      2^27.13
    131072      8  [393216, 458751]           65 536      2^21.17
    262144      4  [262144, 393215]          131 072      2^19.00
    524288      2  [     1, 262143]          262 143      2^19.00

     TOTAL = 150 018 504 = 2^27.16      vs  ε*|F| = 2^128      SLACK 100.8 bits
```

> **Dominated by the top run** (`2^27.13` of `2^27.16` — 99 %), with geometric
> decay downward, exactly as the round predicted. The bound is `100.8` bits
> inside budget: this is not a close call.

### R24.3 THE HONEST BREAK: the per-layer bound is not the Dictionary's [CORRECTION]

`Dictionary`'s bijection is stated for the **locator** received word
`f = −σ_{M₀}|_{μ_n}`. For a *general* `f`, a set `S` is admissible iff the
interpolant of `f|_S` has degree `< k` — that is `w'` conditions **coupling `f`
and `S`**, i.e. a fibre of an **`f`-twisted** syndrome map, not of the plain
power-sum map `Ew`. **That is precisely why the module measures `4` (fibre) vs
`7` (one explicit received word).**

So `Break 2` is not one missing lemma: **it is the reverse dictionary
(`max_f |Λ| ≤ G(Λ_max)`), localised to a single layer.** Two consolations, and
they are substantial:

1. **The `4`-vs-`7` datum does not refute the layer sum — it refutes the
   single-fibre bound.** At `n = 16, k = 2, δ = 12/16` the sum runs over 13
   layers, each contributing `≥ 1`, so `Σ ≥ 13 > 7`. **The discrepancy is exactly
   the missing layers.**
2. **The requirement is now only `poly(n)`.** With `≤ n = 2^20` layers and
   `100.8` bits of slack, a per-layer bound of the shape
   ```text
        (twisted layer at m')  ≤  poly(n) · fibre_max(m', m'−k)
   ```
   yields `2^{27.16+20} = 2^{47.2}`, still **81 bits inside budget**. The reverse
   dictionary does not need to be tight, or even close.

And there is direct evidence for it: **R18 measured twisted fibres and they are
*smaller*, not larger** — at `n=16, q=3, p=193` the untwisted (`λ=0`) fibre is
the block count `12`, while twisted (`λ≠0`) fibres have mean `1.23` and max `6`.
**The twist shrinks fibres.** That is the empirical form of the missing lemma.

### R24.4 Wall-check: KKH attains the ceiling INSIDE the region — no collision [MEASURED]

`Smooth.antiFamily` gives `|Λ| ≥ C(n/(2m) − 1, t)` at radius `j = n − m(2t+1)`,
subject to the degree condition `(2t−1)m < k`. Enforcing that condition:

```text
       m      t   radius j     j/n      ×J     KKH list    ceiling+1   verdict
   65536      4     458752   0.4375    1.49     2^5.13      2^5.17       ok
  131072      2     393216   0.3750    1.28     2^1.58      2^2.00       ok
  262144      1     262144   0.2500    0.85     2^0.00      2^1.00       ok
```

> **The constructions DO bite inside the region — at `1.49 × Johnson` — and they
> attain the ceiling exactly: `35` against `C(7,4)+1 = 36`.** No collision; a
> tightness confirmation. *(First pass produced a spurious `2^123` at `m = 4096`
> by ignoring `(2t−1)m < k`; with the condition enforced, `m = 4096`'s maximal
> radius is exactly `520192` — `GDCeiling`'s own instance — which lies **above**
> the region. Recorded because the near-miss is instructive.)*

**SubJohnson** is a different object (`mcaBadFrac`, not list size) in a different
regime (`δ' < J(ρ')`, explicitly "worthless at the prize radius"). No overlap,
no collision.

### R24.5 The exact field-size hypothesis the final theorem carries

Not "`2^256`-class" as a constant — it is `δ`-dependent:

```text
   THEOREM (composed, pending Breaks 1 and 2).  Let n = 2^v, ρ = ½, k = n/2, and
   let F = F_p with  p ≡ 1 (mod n),  p ∤ 2n,  and

              log₂ p  ≥  [ 1 + ½ log₂(δn) ] / (½ − δ) .

   Then for RS[F, μ_n, k] the list size at radius δ is at most
              Σ_{u ≤ δn} ( C(n/d0(n/2−u) − 1, ⌊(n−u)/d0(n/2−u)⌋) + 1 ).

   At n = 2^20, δ = 0.459224 = 1.568 × Johnson: hypothesis log₂p ≥ 255.8,
   conclusion |Λ| ≤ 2^27.16.
```

The hypothesis at `δ = 0.4` is `log₂p ≥ 103.4`, i.e. `|F| ≳ n^{5.2}` —
**polynomial in `n`**, which is the honest strength of the statement.

### R24.6 Lean-ready [statement only, for after `NormBound`]

```lean
/-- Layers: exact-agreement stratification of the list. -/
theorem listSize_le_sum_layers (f : ↥D.pts → F) (δ : ℚ) :
    (Λ f δ).ncard ≤ ∑ u ∈ Finset.range (⌊δ*n⌋+1), layerCard f (n-u)

/-- Per-layer bound — BREAK 2, the localized reverse dictionary. -/
theorem layerCard_le_fibre (f) (m' : ℕ) (hm : k ≤ m') :
    layerCard f m' ≤ D.lambdaMax m' (m' - k)          -- OPEN for general f

/-- The d0-run closed form. -/
theorem sum_run_eq (s : ℕ) :
    ∑ u ∈ run s, (C (n/2^s - 1) ((n-u)/2^s) + 1)
      = ∑ j ∈ jrange s, mult s j * (C (n/2^s - 1) j + 1)

/-- Composed. -/
theorem listSize_le_of_r15Fires (h : R15Fires n δ L) (hrev : ∀ m', layerCard f m' ≤ …) :
    (Λ f δ).ncard ≤ layerSum n k δ
```

### R24.7 Net

| item | verdict |
|---|---|
| monotonicity of R15 across layers | **CONFIRMED** — `L_R15` strictly increasing in `δ` |
| layer sum total at `(0.4592, 256)` | **`2^27.16`, slack `100.8` bits**, top-run dominated (99 %) |
| `d0`-run structure | 4 runs, closed form `Σ_j mult·(C(B−1,j)+1)` |
| Break 2 | **not one lemma — the reverse dictionary localised**; needs only `poly(n)`, leaving 81 bits |
| KKH collision | **none** — they attain the ceiling at `1.49×J` (`35` vs `36`) |
| SubJohnson | different object, different regime; no overlap |
| field hypothesis | `log₂p ≥ [1+½log₂(δn)]/(½−δ)`; `≈ n^{5.2}` at `δ = 0.4` |

**The composed statement, if both breaks land:** *unconditional list-size bound
for `RS[F, μ_n, n/2]` at every radius up to `1.568 × Johnson`, for any prime
field with `p ≡ 1 mod n` and `log₂p ≥ 255.8` — with the bound `2^27` against a
`2^128` budget.* The remaining risk is entirely in Break 2, and its requirement
has fallen from "exact" to "`poly(n)`".

---

## R25 — OPINIONS (open floor, not a round)

*Free-form, requested. Everything `[OPINION]` unless it carries a computation.*

### R25.1 The one unexplored idea I would bet on: LORENTZIAN / log-concavity

Not a reformulation. **The target is far weaker than we have been treating it.**
`harith` needs `max_M Λ_sp(M) ≤ 2^128` against a mean of `2^{−56.5}`; but with
`≤ n = 2^20` and the block term exact, **any bound of the form
`max ≤ poly(n) · mean` closes it** — `2^{−56.5+20c} ≤ 2^{128}` for every `c ≤ 9.2`.
We have been chasing 184 bits of concentration when 9 powers of `n` suffice.

R14 retired the *concentration* family (mode 11: local–global degeneracy at
linear degree). **But log-concavity is not a concentration inequality — it is an
algebraic positivity statement**, and R10's fold transfer is exactly a *positive
bilinear map*, which is the closure class of **Lorentzian polynomials**
(Brändén–Huh). If the generating polynomial of the fibre-count distribution is
Lorentzian, Alexandrov–Fenchel-type inequalities relate its extremes to its mean
with polynomial loss — precisely the shape needed.

**Honest probability it works: ~5 %.** For: the transfer's positivity and
bilinearity are the right hypotheses, and the required loss is absurdly generous.
Against: Lorentzian gives log-concavity in the *degree* variable, while we need
control in the *cell-value* variable, and I cannot presently bridge that
mismatch. It is worth 5 % rather than 0 because if the bridge exists the problem
closes outright.

### R25.2 What the program is doing wrong [OPINION, candid]

1. **Frame-shopping has hit diminishing returns.** Twelve frames, twelve deaths
   at the same wall in new costumes. The 13th frame's expected value is low.
2. **Nobody has seriously tried to REFUTE `harith`.** Every round assumes it and
   hunts a proof. Global sporadics exist in profusion (`2^{613 396}`) and the
   anchored count clears 1 by only `56.5` bits on a `1 048 576`-bit ledger — a
   relative margin of `5.4×10^{−5}`. **An explicit adversarial anchored sporadic
   would settle the program.** This is my strongest process criticism.
3. **The taxonomy indexes MECHANISM but not QUANTIFIER.** Several rounds found
   the real issue was a quantifier, not a mechanism: `ClassCeiling`'s `∩ 𝔊_E`
   (R12.2), `harith` vs the prize's 4-bit slack (R17.1), fibre vs list (R22/R24).
   A corpus-wide quantifier audit would likely find more.
4. **MCA got one round in fourteen**, and R18 found it is the *harder* half at
   its own radius. That imbalance should be corrected.
5. **My own two numerical errors share one cause**: quoting a *typical*
   parameter where the theorem needs the *worst* (R16's `10.000` vs `10.494`;
   R22's fibre-vs-list). A standing rule — *every constant states its
   quantifier* — would have caught both.

### R25.3 The experiment I would run tomorrow

**Adversarial max-over-`M` at the knife-edge.** At `n = 64` or `128`, choose `q`
so the *anchored* annealed sporadic count sits just below 1 — mimicking the
prize's relative position — then **local-search for the `M` maximising
`Λ_sp(M)`**, rather than enumerating totals. Hours of compute.

Every census so far measured *totals* and *typical* cells; **none has measured
the max over anchors at the knife-edge**, which is the only quantity `harith` is
about. If the excess over mean is `poly(n)`, `harith` is strongly supported and
R25.1 becomes the target; if it is exponential, `harith` is in danger and the
program should pivot to refutation.

### R25.4 Odds [OPINION]

* **(a) `harith` true as conjectured — 70 %.** Every large-`p` census cell matches
  the block ceiling exactly (20/20); the anchored sporadic count is annealed-dead
  at the prize; the char-0 statement is a theorem. Against: `56.5` bits is thin
  in relative terms, and R22 places the prize point in the *only* zone where even
  R13's counting heuristic fails to collapse.
* **(b) Provable by current-generation mathematics — 35 %.** It is a worst-case
  max-vs-mean for an explicit arithmetic object with no cancellation available
  (R11's double vacuity: 108 bits short one way, factor 10 the other), and twelve
  frames have failed identically. But R15 is *ungated* and misses by only a
  factor 10, R22 shows the same method proves the analogue at `1.57 × Johnson`,
  and only `poly(n)` max-vs-mean is needed. One new positivity idea could do it.
* **(c) Provable by this program within its horizon — 8 %.** The program's
  comparative advantage is exhaustive adjudication and machine-checking, not
  inventing a positivity technique. Its realistic best outcome is (i) R22/R24's
  unconditional beyond-Johnson theorem — genuinely publishable, independent of
  the prize — and (ii) a complete machine-checked map of why the prize point is
  exactly one grid step past every known method. Both are worth having; neither
  is the prize.

### R19.1 Structured-v verdict: the no-crystal reading of harith_line CONFIRMED (builder, 2026-07-29)

experiments/twisted_move_structured_v.py, all cells checkpointed, n = 16
and 32, primes 193 and 12289, every structured direction tested (unions
of μ_D-cosets, single coset, block+defect, random control, D ∈ {2,4,8}):
fibre(0) = 12 exactly in EVERY cell (the reasoner's B(B−1) reproduced);
the λ ≠ 0 max never exceeds 6 and never shows block-orbit structure
(checked as a fraction of the full fibre against the D₀ = d0(q)
classification — an early false positive from using f₂'s own D was
caught and fixed pre-run); the D = D₀ degeneracies are exactly as
predicted. **harith_line is a pure-gas statement under adversarial
direction: the two grand challenges provably budget different
mechanisms.** Also: the v7_q2/q3 census process died at ~3h to a
container-level interruption (not OOM); prior cells safely checkpointed;
not restarted — the R13 falsifier for those two cells remains honestly
undone. And a walk-back recorded: the builder's original Frenkel-puzzle
framing was over-built — R13's p^{−q} scaling already predicted the
v5_q7 vs v6_q3 split (the deciding-cell measurement stands; the
'unresolved puzzle' framing does not). The genuinely underexplored
residue: pairSep is necessary-not-sufficient (89/350 witnesses carry
eligible primes where no collision occurs) — the further arithmetic
constraint governing ACTUAL collision is unexamined.

---

## R26 — KSV: the lever was already read and already retracted; the real gap is the variable count and the group action

*Urgent round on `arXiv:2005.05315`. **Correction to the premise first: this was not
a retrieval failure. KSV was fetched, read from the PDF, and its systems lever was
assessed and RETRACTED — twice over, by a proof-reading and by a measurement — on
2026-07-27, before the R-series began.** What is new here is the answer to the two
questions those notes did not ask, and both are negative for structural reasons
stronger than the `h²` floor.*

### R26.1 The premise, corrected [and the real lesson for the ledger]

* `notes/ksv_read_in_full.md` (2026-07-27) — read **from the PDF**, quotes
  Conjecture 1.3 and Theorem 1.2 verbatim, and corrects two earlier
  mischaracterisations.
* `notes/ksv_systems_lever_is_confined_to_one_dilation_line.md` (same day) —
  **retracts the `h^{2/3}` lever**, with (a) the proof-reading of eq. (1.10) and
  (b) a full-window measurement: orbits per occupied `j`-line
  `= 1.000 / 1.025 / 1.000` at `n = 32/64/128`. *"Theorem 1.2 collapses to its
  `h = 1` case — which is Corvaja–Zannier."*

**No R-round used it because it had already been killed.** The genuine failure is
**corpus hygiene**: neither note carries a ledger claim, so the *superseded*
"`[LIT — the usable lever]`" line in the older verdict note is what a scanner
re-surfaces. **Lesson, for the ledger: a retraction that lives only in note prose
is invisible to retrieval. Retractions need claims.** Recorded as
`KSV.LEVER.RETRACTED.TWICE`.

### R26.2 The theorem, its denotations, and its engine [from the verbatim quote]

> **KSV Theorem 1.2.** `P` irreducible, `deg_X P = m`, `deg_Y P = n`, `P♯` at least
> two monomials. There is `c₀(m,n)` such that for any multiplicative subgroup
> `G ⊆ F_p^*` of order `t` with `½p^{3/4}h^{−1/4} ≥ t ≥ max{h², c₀}`, and
> `G`-independent polynomials,
> `Σ_{i=1}^{h} #{(u,v) ∈ G² : P_i(u,v) = 0} < 12mn(m+n)·g·h^{2/3}t^{2/3}`.

**Denotations: `t = |G|` (the subgroup order), `h` = the number of equations.**
The round's reading is right on both.

**Method: Corvaja–Zannier, not Stepanov.** The engine is eq. (2.1): eq. (1.10)
forces `P_k(X,Y) = P(λ_kX, μ_kY)` — *dilates of one `P`* — and the proof turns
them into **one curve on `h` disjoint translated grids** `λ_k^{−1}G × μ_k^{−1}G`.
Disjointness of those grids is what the `h^{2/3}` saving is made of. This matters
for what generalises, as the round anticipated.

### R26.3 Pricing at our parameters: the `4×` miss is real but is NOT the binding gap

**The round's arithmetic is confirmed:** with `t = |μ_n| = 2^20`, the floor
`t ≥ h²` gives `h ≤ 2^10 = 1024`, against our band `h = q = 4096` — **a miss by
exactly `4×`.** But two prior obstructions bind far harder:

1. **VARIABLE COUNT.** KSV counts points of `G²` — **two** subgroup variables. A
   PTE pair of half-size `t` is a system in **`2t ≈ 2^19` subgroup variables**.
   Corvaja–Zannier technology is for bounded-variable curves. **The genre mismatch
   is the variable count, and it misses by `2^18`, not by `4`.**
2. **THE FAMILY IS A DILATION ORBIT; OURS IS A POWER ORBIT.** Our `r`-th band row
   is the first row composed with `x ↦ x^r`; KSV's family is `X ↦ λX`. **Different
   group actions**, and the proof's engine breaks under ours: the analogues of the
   translated grids are `{x : x^r ∈ G}`, which **nest rather than being disjoint**,
   so the disjointness that produces `h^{2/3}` is unavailable.

> **Answer to 2(b): the `h²` floor is not the thing to attack.** The Galois
> structure the round hoped would let `h` drop below `√t` is precisely the *wrong*
> structure — KSV needs translations, our band has powers, and the method's engine
> is disjointness of translated grids. Improving their `h`-dependence for
> *structured* systems would not help, because our system is not in the admissible
> family at any `h`.

### R26.4 (2a) The coarse-band composition: exact, elegant, and strictly unfavourable

Even setting KSV aside, the coarse/fine composition is worth deriving, and it
works **exactly**. Coarse rigidity at band `q₁` forces `c` to be
`μ_{d0(q₁)}`-block-periodic, i.e. `c_i = h_{i mod B₁}` with `B₁ = n/d0(q₁)`; the
surviving band rows are the multiples of `d0(q₁)`, and each imposes `h(ω^s) = 0`
with `ω` of order `B₁`. At `q₁ = 1024`:

```text
   d0(1024) = 2048 ,  B₁ = 512 ,  surviving rows r = 2048, 4096
   ⟹ h(ω) = h(ω²) = 0 ,  ω of order 512  —  a PTE-order-2 problem at n' = 512
   ⟹ char-0 rigidity gives d0(2) = 4  ⟹  512/4 = 128 fine blocks
   and the DIRECT route gives n/d0(4096) = 128 .        ✓ EXACT MATCH
```

**The composition lands on the right answer.** But the pricing kills it, because
**R15's deficit is monotone *decreasing* in `q`** (a bigger band forces more
primes):

```text
   DIRECT   q = 4096, n = 2^20   deficit 10.49 ×
   STAGE 1  q = 1024, n = 2^20   deficit 41.98 ×      ← 4× WORSE than direct
   STAGE 1  q = 2048, n = 2^20   deficit 20.99 ×
   STAGE 2  q = 2,    n' = 512   deficit  5.00 ×
```

> **Any coarsening makes stage 1 strictly harder**, so the composition is never
> favourable. This is R21's degeneracy again — all content at the finest scale —
> now in the *band* variable rather than the *domain* variable. **Coarse rigidity
> plus fine annealed pricing does NOT compose the way `annealed + crystal` did**,
> and the reason is one-line: the crystal composition added two *independent*
> contributions, whereas this one *chains* two hypotheses and the chain is only as
> good as its worst link.

**One thing worth banking:** stage 2's deficit is **`5.00`, the smallest anywhere
on the board** (against `10.49` direct, `9.58` for the exact-Mahler variant of
R16). The reduced instance `(n' = 512, q'' = 2)` is the closest any instance comes
to R15's criterion, and it has only `512` variables. Not close enough — but it is
the best corner, it is tiny, and it is exhaustively computable.

### R26.5 (3) Is there a fourth unconditional zone? **No.**

KSV does not apply (R26.3), and coarser bands are harder (R26.4), so nothing is
added to R22's zone 1. **I decline to manufacture a fourth zone.** The phase-plane
map stands as R22 left it: proved to `1.568 × Johnson`, predicted to `1.686 ×`,
heuristic-dead above.

### R26.6 (4) The `§7` derandomization frame — a real gap, and a useful reframing

`[680 §7]` frames the whole problem as **derandomising random-puncturing
results** (small-bias sets, subspace designs `[BCDZ26]`). The program has never
engaged this, and it should. My one-paragraph assessment:

> Random puncturing gives capacity-achieving list-decodability for a *random*
> evaluation set; derandomisation asks for an explicit one. **`μ_n` is maximally
> structured — a subgroup — which is the opposite of what small-bias sets and
> subspace designs produce, and its automorphism group is exactly what creates the
> crystal.** So the honest reframing is: **the prize asks whether `μ_n` is a good
> derandomisation of random puncturing *up to the crystal correction*** — the
> crystal being the price of the symmetry that makes the domain explicit and FFT-
> friendly in the first place. That is a genuinely clarifying statement of the
> problem and it connects the program to a literature it has not touched. **The
> specific question for R27: does subspace-design technology have any analogue for
> multiplicative subgroups?** My prior is no — designs are engineered to *destroy*
> the structure `μ_n` is chosen for — but the question has not been asked and it is
> cheap to ask.

### R26.7 Net

| item | verdict |
|---|---|
| retrieval failure? | **No** — read from the PDF and retracted twice on 2026-07-27; the failure is corpus hygiene (retractions without claims) |
| KSV Thm 1.2 denotations | `t = |G|`, `h` = #equations; engine is Corvaja–Zannier via **disjoint translated grids** |
| the `4×` miss (`h ≤ 1024` vs `q = 4096`) | **confirmed**, but not binding |
| the binding gaps | **variable count** (`2` vs `2^19`) and **wrong group action** (dilation vs power) |
| coarse-band composition | **exact and lands on `B = 128`**, but stage 1 is `4×` worse than direct — never favourable |
| fourth unconditional zone | **none** |
| `§7` derandomisation | real gap; reframes the prize as "is `μ_n` a good derandomisation up to the crystal?" — flagged for R27 |

## R27 — the code-CFT adjudication (scanner deep read: Dymarsky–Shapere JHEP03(2021)160 + Saidi–Sammani 2506.22088)

**R27.1 The dictionary, extracted exactly.** Z(τ,τ̄) = W_C(bb̄+cc̄,
bb̄−cc̄, aā)/(2ⁿ|η|^{2n}) (their 4.23; a,b,c = Jacobi thetas); the |η|^{2n}
division is what converts theta-covariance into modular invariance; and
"modular invariance is literally nothing more than the code-duality
(MacWilliams) fixed-point condition, plus evenness, stated on the
enumerator polynomial." Their MacWilliams (2.20/2.57) and our
dft_combExp_eq are the same KIND of object (Poisson-forced involutions
on generating functions) on DIFFERENT groups/weights (Hamming on F₂ⁿ/
GF(4)ⁿ vs evaluation on μ_n); the RS-MacWilliams connection has never
been stated in Domain/ — flagged.

**R27.2 The bootstrap-LP candidate is DEAD ON ARRIVAL — and that is the
finding.** Their "baby modular bootstrap" LP (5.3) already IS the full
content of modularity + duality + positivity on the enumerator — there
is no stronger LP to run: modularity-for-code-lattices IS
duality-invariance, which Delsarte-type LPs already encode. And their
own numerics show the maximal LP is tight only to n ≤ 18, loose at
n = 19, with FAKE ENUMERATORS growing exponentially ("thousands by
c ≤ 8"; six explicit at n = 3, eqs. 6.22–6.27), and their verdict
verbatim: "the only universal way to make sure the polynomial is not
'fake' is to construct the code, which is exponentially difficult."
LITERATURE-GRADE CONFIRMATION of R17.5: the LP-feasible ⊋ realizable gap
is intrinsic to LP methods, not an under-constraint. Item 2 of
SYNTHESIS §12's live surface is removed. Their §5 averaging = our
annealed model made equation-exact (5.4), with the individual-vs-average
gap left EXACTLY as open as ours — same hedge, no selection principle,
no technique to import.

**R27.3 THE UNWORKED NICHE: the isodual dictionary.** They define
isodual, exhibit the [2,1,1] example, and their own GF(4) construction
secretly runs THROUGH an isodual Euclidean lattice (§3.2, ~3.44) — but
"nobody in this literature has written the isodual-code → CFT/theta
dictionary explicitly, even though the underlying Poisson-resummation
mechanism visibly supports it." For isodual-not-self-dual, the bootstrap
becomes a TWO-polynomial linear system (W_C, W_{C⊥}) linked by the
MacWilliams kernel and the known rotation — and OUR code is exactly
this: isodual with machine-checked dual x·RS[n−k] (Isodual.lean). The
program owns the entry machinery for a construction the literature has
not written. Caveat for the round that attempts it: RS is MDS, so the
PLAIN weight enumerator is classically determined — the content must
live in the REFINED (syndrome-indexed) enumerator, which is where the
census already lives.

**R27.4 Saidi–Sammani: false friend, flagged.** Lie-algebraic
reformulation, no enumerators, no MacWilliams; its "fermionization" is
continuum condensed-matter construction, unrelated in mechanism to our
finite boson–fermion shadow. Motivation only; no transferable technique.

---

## R28 — the isodual dictionary: the two-polynomial system COLLAPSES, and the collapse is the finding

*The unworked niche. **Question 1 answers YES and cleanly: our isoduality is
MONOMIAL, hence weight-preserving, so `W_{C⊥} = W_C` verbatim and the rate-½ RS
enumerator is a MacWilliams fixed point without the code being self-dual. But the
collapse is a REDUCTION, not an extension: the isodual bootstrap is non-trivial
only for NON-monomial isodualities, and the MDS caveat then makes the plain level
vacuous identically. The round's value is the dictionary entry and the exact
placement of the census inside it.***

### R28.1 The functional equation, and the collapse [THM, Lean-ready two-liner]

MacWilliams over `F_q`, for any linear `C ⊆ F_q^n`:

```text
        W_{C⊥}(X,Y)  =  |C|^{-1} · W_C(X + (q−1)Y, X − Y) .
```

`Isodual.isodual_half` machine-checks `C⊥ = x·C` at `k = n/2`, where the twist is
`coordChar : x ↦ x`. **On `μ_n` every coordinate value is a unit**, so
`twistCode coordChar` is a diagonal monomial map with all entries nonzero — hence
**weight-preserving**, hence `W_{x·C} = W_C` **verbatim**. Therefore

> ```text
>        W_C(X,Y)  =  |C|^{-1} · W_C(X + (q−1)Y, X − Y)
> ```
> **The rate-½ Reed–Solomon enumerator on a smooth domain is a MacWilliams fixed
> point — formally self-dual in the enumerator sense — although the code is not
> self-dual.** The two-polynomial system `(W_C, W_{C⊥})` collapses to one.

**Lean-ready, two lines on top of `Isodual.lean`:**

```lean
theorem hammingWeight_twistCode (χ : ↥L → F) (hχ : ∀ x, χ x ≠ 0) (v : ↥L → F) :
    wt (fun x => χ x * v x) = wt v                       -- nowhere-zero ⟹ weight-preserving

theorem weightEnum_dual_eq_self (hv : 1 ≤ D.v) :
    weightEnum (dualCode (RSCode F D.pts (D.n/2))) = weightEnum (RSCode F D.pts (D.n/2))
```

### R28.2 The dictionary entry — and it is a reduction [the literature contribution]

Dymarsky–Shapere require **self-duality** for modularity of
`Z = W_C(θ)/2^n|η|^{2n}` (4.23). The correct general statement, which the isodual
case makes visible:

> **Modularity needs only that the enumerator be a MacWilliams fixed point — a
> property of `W`, not of `C`.** An isodual code whose isoduality is realised by a
> **monomial** map has it automatically, because monomial maps preserve weight.

Hence the first isodual code–CFT dictionary entry is negative in a useful way:
**in the monomial case there is no new bootstrap — it reduces to the
formally-self-dual one-polynomial system.** The genuinely two-polynomial regime
requires a **non-monomial** isoduality, and ours is monomial
(`coordChar`, a unit on `μ_n`). That is a clean, correct, publishable remark, and
it is smaller than the niche looked.

### R28.3 The MDS caveat, head on: vacuous identically [MEASURED]

`RS` is MDS, so `W_C` is the classical MDS enumerator
`A_w = C(n,w)(q−1)Σ_{j=0}^{w−d}(−1)^jC(w−1,j)q^{w−d−j}`, `d = n−k+1`. The dual of
an `[n,k]` MDS code is `[n, n−k]` MDS; **at `k = n/2` the parameters coincide**, so
the fixed-point equation holds *identically*. Checked at
`(n,k,q) = (4,2,5), (8,4,17), (16,8,17), (16,8,97), (32,16,97)` — `Σ A_w = |C|`
and the functional equation holds at six independent `(X,Y)` in every case.

> **The bootstrap's solution space at the plain level is a single point, already
> known classically. The functional equation carries zero information.** The
> caveat is confirmed at full strength.

### R28.4 The refinement, and the exact restatement it buys [THM-shape]

The right refined object is the family of **coset weight enumerators**, one per
syndrome `z ∈ F^{n−k}`:

```text
        W_z(X,Y) := Σ_{v : σ(v) = z} X^{n − wt v} Y^{wt v} .
```

Then the grand list challenge is *exactly* a statement about their low-weight
tails:

> ```text
>        Λ(f, δ)  =  Σ_{w ≤ δn} [Y^w] W_{σ(f)}(1, Y)
>        GRAND LIST CHALLENGE  ⟺  max_z  Σ_{w ≤ δn} [Y^w] W_z(1,Y)  ≤  2^128 .
> ```

And MacWilliams for cosets makes the refined functional equation explicit:

```text
   W_{v+C}(X,Y) = |C⊥|^{-1} Σ_{u ∈ C⊥} ψ(⟨u,v⟩)·(X+(q−1)Y)^{n−wt u}(X−Y)^{wt u} .
```

> **This is R9's circle method in code-theoretic costume.** The "arcs" are the
> dual codewords `u ∈ C⊥`, the arc amplitude is
> `(X+(q−1)Y)^{n−wt u}(X−Y)^{wt u}`, and the `u = 0` term is the annealed main
> term. The index set differs from R9's `F^q` (here `dim C⊥ = n−k = 2^19`), but
> the mechanism is identical — **a fifth costume of the same sum.**

### R28.5 The payoff test — honest NO, and the reason is already banked

The refined bootstrap has exactly two inputs: **positivity** (the `W_z` have
non-negative integer coefficients) and the **functional equation** of R28.4. That
is precisely the *coset Delsarte LP*, and:

* **R17.5 closed the LP route** — overshoot `50.4×` at `r = 4`, `137 923×` at
  `r = 10`, diverging.
* **R27.2**: the fake-enumerator gap is *intrinsic to LP methods*, not an
  under-constraint.
* **Refining does not escape**, and the reason is structural: refinement adds
  variables and constraints together, so the polytope keeps admitting
  non-realisable points. Positivity and modularity constrain a *polytope*; the
  prize needs a *point*.

**Where our objects sit inside the dictionary — the round's real deliverable:**

```text
    the census        =  the REALIZABLE set  (which W_z actually occur)
    the annealed model=  the ENSEMBLE AVERAGE (random-coset W_z; DS's 5.4-analogue)
    harith            =  "the low-weight coefficients of every W_z are exactly the
                          block counts"  —  i.e. WHICH POINT of the LP polytope
                          the true code occupies.
```

> **The bootstrap constrains the polytope; `harith` selects the point; and no
> amount of refinement lets positivity select a point.** That is the cleanest
> statement yet of why the entire code-CFT frame — plain or refined — cannot
> reach the prize, and it is a *category* statement rather than a numerical one.

### R28.6 Net

| item | verdict |
|---|---|
| Q1: `W_{C⊥} = W_C`? | **YES, verbatim** — `coordChar` is nowhere zero on `μ_n`, hence weight-preserving. Two-polynomial system collapses to one |
| the dictionary entry | **a reduction**: monomial isoduality ⟹ formally self-dual ⟹ known one-polynomial bootstrap. Non-trivial only for non-monomial isodualities |
| Q2: MDS caveat | **confirmed, identically vacuous** — dual parameters coincide at `k = n/2`; verified at 5 instances × 6 evaluation points |
| the refinement | coset enumerators; **exact restatement** `Λ(f,δ) = Σ_{w≤δn}[Y^w]W_{σ(f)}(1,Y)`; its MacWilliams identity is R9's arc sum, fifth costume |
| Q3: payoff | **NO** — the refined bootstrap *is* the coset LP; R17.5 + R27.2 already closed it. Polytope vs point |
| Q4: Lean | `hammingWeight_twistCode`, `weightEnum_dual_eq_self` — two lines on `Isodual.lean` |

---

## R29 — universality and the holographic machine: no complexity floor, and the reason is two quantifiers

*User seed, adjudicated. **Angle 1's hoped-for complexity floor does NOT exist,
and it fails for two independent quantifier reasons rather than for want of a
theorem. Angle 2 is decorative, with a precise diagnosis and one practical hazard
worth naming. Angle 3 yields one exact identity and measures the wrong thing.
Honest overall verdict: framing for the writeup, plus three clean negatives.***

### R29.1 Angle 1 — realizability hardness cannot floor the taxonomy [the main adjudication]

The hope: if deciding enumerator-realizability were provably hard, the LP/bootstrap
family's failure would be a *complexity* phenomenon, pricing all relaxation methods
at once rather than one analytic method at a time.

**What is rigorously known nearby, and it is real:**

```text
   Berlekamp–McEliece–van Tilborg 1978 : ML decoding of a general linear code is NP-hard
   Vardy 1997                          : computing the minimum distance is NP-hard
   Guruswami–Vardy 2005                : ML decoding of REED–SOLOMON codes is NP-hard
   (weight-enumerator computation is #P-hard)
```

**But none of it attaches, for two reasons, and both are quantifier failures:**

1. **THE SINGLE-INSTANCE QUANTIFIER.** Complexity classifies *problem families*
   with input-dependent parameters. Every result above takes the code — or the
   evaluation set — **as input**. Our target is a *single fixed number*,
   `Λ_max(RS[F, μ_{2^20}, 2^19], 127/256)`. **A single instance has no
   complexity.** No hardness theorem can lower-bound the difficulty of computing
   one fixed number, and no relaxation is obstructed from certifying one.
2. **THE DECIDE-vs-BOUND QUANTIFIER.** Even for the legitimate parameterised
   family `{RS[F_p, μ_{2^v}, 2^{v−1}]}_v`, hardness of *deciding* `Λ_max ≤ 2^128`
   would say we cannot **compute** it efficiently. **The prize asks for a proof of
   a bound, which is compatible with any complexity.** Hardness of deciding is not
   an obstruction to proving. (The round's own caveat, and it is exactly right.)

**And the fake-enumerator problem does not even arise for us.** Realizability is a
question about a *candidate polynomial with no code attached*. **Our code is given,
explicit, and machine-checked.** So Dymarsky–Shapere's "the only universal way to
make sure the polynomial is not fake is to construct the code" — which is a
practitioner's statement about the absence of a known certificate, not a theorem —
describes a difficulty we do not have. **The LP fails not because realizability is
hard to decide, but because the LP is a relaxation whose polytope contains points
our code is not** (R28.5: polytope vs point).

> **`[VERDICT — no floor]` There is no complexity-theoretic floor under modes
> 1–12, and there cannot be one of this shape. The taxonomy remains a taxonomy of
> *methods*, not of *problems*.** This is worth recording precisely because it is
> the most natural-sounding upgrade available and it is unavailable.

### R29.2 Angle 2 — self-applicability is decorative, and the diagnosis is exact

Diagonalisation (Gödel, Turing, Cantor) needs a **predicate that can be negated
into a paradox** — a truth predicate, a halting predicate, a membership test.

> **Our self-reference is quantitative, not logical.** The object is a soundness
> error `ε_mca ≤ 2^{−128}` — **a number, and a one-sided bound**. A bound cannot be
> negated into a paradox: "the machine's soundness error is not `≤ 2^{−128}`" is
> simply a false or true arithmetic statement, with no fixed-point structure.
> **There is no diagonal lever here.**

`MIP* = RE` (JNVWY 2020) is where real content would live if it lived anywhere,
and it does not reach: it is a theorem about the power of a **proof model**
(entangled multiprover interactive proofs), while our question is the value of a
**coding-theoretic constant**. The models do not touch, and our zkVM is a classical
single-prover computationally-sound argument, the opposite corner.

**`[ONE REAL HAZARD, worth the writeup]`** The circularity *is* practically live
even though it is not paradoxical: **a STARK whose soundness rests on the proximity
gap conjecture must not be used to certify a proof of that conjecture.** That is
vicious circularity, not a paradox — the proof would be *invalid*, not
*self-referential* — and it is exactly the kind of error a "the crystallizer
crystallizes its own operation" narrative invites. Naming it is the seed's one
durable contribution.

### R29.3 Angle 3 — the fold machine: one exact identity, measuring the wrong thing

The fold `μ_{2^{v+1}} = μ_{2^v} ⊔ ζμ_{2^v}` is literally a two-party split: Alice
holds `A`, Bob holds `B`, and the predicate is `E(A) + twist_ζ E(B) = z`. Bob must
determine whether `E(A) = z − twist_ζ E(B)` — an equality test on `F^q` — so

> **`[THM, exact]` The deterministic communication complexity of the fold-collision
> predicate is exactly `q·log₂|F|` bits `= 2^20 = n` at the prize** — which is
> precisely the prize's defining knife-edge relation `q·log₂|F| = n` (R13, R22).
> Cute, exact, and it is the fifth appearance of that identity.

**But it measures the wrong quantity, and the direction is unfavourable.**
Communication lower bounds count the bits needed to *decide*; `Λ_max` is the
*size of a fibre*. In the communication matrix `M[A,B] = 1[E(A)+twist E(B) = z]`,
`Λ_max` is a statement about **large monochromatic structure** — and large
monochromatic rectangles make communication problems **easier**, not harder. So a
strong CC lower bound would be (very weak) evidence *against* large `Λ_max`, in
the wrong direction to be useful, and a CC upper bound says nothing at all.
**`[VOCAB]` — the identity is real, the inference is not available.**

### R29.4 Angle 4 — CRT list-decoding: placeholder, with a prior on record

The partial-CRT reading (fibre = lost-residue coset) points at Goldreich–Ron–Sudan
(1999) and Guruswami–Sahai–Sudan (2000) on list-decoding CRT/redundant-residue
codes. **Prior, stated before the scanner lands so it can be scored:** those
results are **Johnson-type**, i.e. sub-capacity, with the same `1 − √ρ`-shaped
barrier as the RS literature; the CRT setting differs in the *weights* of the
residues (non-uniform `log p_i`) rather than in the barrier's location. **I expect
no capacity-side transfer.** If the sweep lands before commit it is folded in;
otherwise it is **flagged for R30**, and this prediction is the falsifiable part.

### R29.5 Net

| angle | tag | verdict |
|---|---|---|
| 1 realizability hardness | `[VERDICT]` | **no floor is possible** — single-instance quantifier + decide-vs-bound quantifier; the fake-enumerator problem does not arise for an explicit code |
| 2 self-applicability | `[VOCAB]` | decorative: the self-reference is a **number**, not a predicate; no negation, no fixed point. `MIP* = RE` is a proof-model theorem and does not reach. **One real hazard named** |
| 3 fold as computation | `[THM]` + `[VOCAB]` | CC of the fold-collision predicate `= q·log₂|F| = n` exactly (fifth appearance); but CC measures decidability, and large `Λ_max` makes communication *easier* — wrong direction |
| 4 CRT | placeholder | prior on record: Johnson-type, no capacity transfer expected; flagged for R30 |

**Overall: the seed is framing for the writeup.** Its expected value was a
complexity floor under the failure taxonomy; the honest finding is that **no floor
of that shape can exist**, for reasons that are themselves worth having — the same
two quantifier distinctions (single-instance, decide-vs-bound) that R12/R17/R22
kept surfacing in other guises. **Fifth appearance of the quantifier discipline,
and the first time it retires an entire proposed *upgrade* rather than a proposed
*method*.**

## R30 — the CRT-code literature closes clean (scanner, 2026-07-29)

Both primary sources read in full (GRS STOC'99/IT-2000; GSS FOCS 2000).
The map is exact and INVERTS one naive expectation: their moduli p_i
correspond to our linear factors (X − ζ^a), and their √(log p_n/log p_1)
penalty is purely the non-uniform-moduli artifact — GSS's optimal
reweighting removes it, collapsing the threshold to t ≥ √(k(n+ε)) = the
classical Johnson bound; OUR setting has uniform moduli by construction
and gets that for free. Their list bounds are genuinely WORST-CASE — but
only below the Johnson-type radius: the max-vs-mean question never
arises in this literature because it never leaves the safe zone (the
same reason our own Johnson-radius modules never needed the
annealed/quenched distinction). NO beyond-Johnson result, conjecture,
or attempt exists anywhere in the thread (Mandelbaum → GRS → Boneh →
GSS) — the reasoner's pre-registered R29.4 prior ("no capacity-side
transfer") is CONFIRMED, scored as stated. Technique inventory: lattice
reduction (GRS; outside our taxonomy but ℤ-specific, likely
non-transferable absent a concrete embedding) and the ideal-theoretic
unification (GSS Appendix A: RS and CRT decoding as ONE algorithm over
different base rings — sits exactly at our partial-CRT abstraction
level; flagged for an optional follow-up read, not extracted). No
character sums anywhere. The due-diligence item flagged twice
(Gödel/Church round, UTM sweep) closes with a precise negative.

---

## R31 — narrative, Kolmogorov, anti-symmetry: one thesis survives, one bookkeeping is exact, one claim dies measured

### R31.1 The narrative thesis is SUPPORTED — and its one dishonest sentence

**Thesis: substrate and obstruction are one object.** Checked, and it holds for a
concrete reason rather than a rhetorical one: **both come from the single 2-power
subgroup lattice `μ_2 ⊂ μ_4 ⊂ … ⊂ μ_n`.** The machine uses the *chain* (the fold
`x ↦ x²`, the FFT, the AIR transition `x ↦ g·x`); the crystal uses the *cosets* of
`μ_D` for `D = d0(q)`, and `psum_block_eq_zero` is what makes block sums vanish on
the band. **One lattice, two consequences.** The arc is honest.

> ### `[THE ONE DISHONEST SENTENCE, found in advance]`
> **"The crystal is why the prize is hard."**
>
> It is the natural sentence, it is evocative, and it is **false**. The crystal is
> *exactly computed and machine-checked* at `C(127,64) = 2^123.171`, and it **fits
> under the `2^128` budget with 4.83 bits to spare** (R12.0, `GDCeiling`). What is
> unpaid is the **gas** — the non-crystalline sporadic population, annealed-dead by
> `56.5` bits and uncontrolled in the worst case (`harith`).
>
> **Honest replacement:** *"The crystal is the price of the symmetry, and it is
> affordable. What is not yet paid for is the gas."*

**Required fences, to be stated in the paper, not implied:**

1. **The three universality asymmetries.** (i) Universality is **inherited** from
   the underlying computation model — the holographic layer creates none of it.
   (ii) The machine's soundness is **conditional on the very conjecture under
   study**. (iii) The `HM = (C,S,δ,E,Σ,V)` 6-tuple's *type specimen is our own
   instance*, so "universality" is a **classification** statement, not a theorem
   about our object.
2. **R29's circularity hazard**, verbatim: a STARK whose soundness rests on the
   proximity-gap conjecture must not be used to certify a proof of that conjecture.
   Vicious circularity, not paradox — the proof would be *invalid*.
3. **The machine thread is `NARRATIVE`/`DERIV` in the ledger.** Part I is
   machine-checked mathematics; Part II is verified *framing*. The paper must
   typeset that difference, not blur it.

**Corrected skeleton** — in `DEEP.md`, "Code Crystals and Universal Holographic
Machines: the narrative skeleton".

### R31.2 Kolmogorov: the description is exact, and the method reproves the annealed bound [THM]

**(a) The description is exact and quantitative.**

```text
   crystal member (union of j blocks)  :  log₂C(B,j) ≤ B = 128 bits
   generic m̄-subset                    :  log₂C(n,m̄) = 1 048 519.5 bits
   harith, in this language            :  every syndrome collision compresses —
                                          the difference of any two fibre members
                                          is describable in O(B) ≈ 250 bits.
```

**(b) And the incompressibility method reproves the annealed bound — exactly, and
in the useless direction.** A member is determined by its syndrome plus its index
in the fibre, so for *every* `M`

```text
        K(M)  ≤  q·log₂|F| + log₂Λ(z) + O(1)  =  n + log₂Λ + O(1) ,
```

while some `M` has `K(M) ≥ log₂C(n,m̄)`. Hence
`log₂Λ_max ≥ 1 048 519.5 − 1 048 576 = −56.5` — **the annealed bound, as a lower
bound, hence vacuous** (`Λ_max ≥ 1` already). And it cannot do better: **counting
compressible strings *is* the first moment.** Seventh appearance of `−56.5`.

> `[VERDICT]` The Kolmogorov reading is **exact as a description and empty as a
> method**. It renames the annealed bound; it does not exceed it.

**(c) Krohn–Rhodes: "symmetry cannot store" has an exact form here.** In the fold
transfer `N_{v+1} = N_v ⋆ (twist_ζ)_* N_v`:

* `twist_ζ` is a **bijection** of `F^q`, so it carries fibres to fibres
  bijectively and **cannot merge two distinct syndromes**;
* the merging is entirely in `(z₁,z₂) ↦ z₁ + twist_ζ z₂`, which has **corank `q`**
  (R21.5).

> **`[THM-shape]` The group part of the fold machine is collision-free; every
> fibre collision is created by the aperiodic part.** That is the exact form of
> "symmetry groups cannot store". **But it is a re-description of R21.5 in
> Krohn–Rhodes language — content-preserving, not content-adding.** Group
> complexity is `≤ v = 20` (one group level per fold); the exact value is not
> computed and no use for it is visible.

**(d) Landauer, and the note's GAP (iii).** The erasure bookkeeping is exact:
**each fold destroys `q·log₂|F| = n = 2^20` bits** (R21.5), `20n` over the tower,
and R21.6 puts **100 % of the content in the last erasure**. Composed with (c):
*the erasure is entirely in the aperiodic part, and the prize asks what the final
`n`-bit erasure destroys.* **`[VOCAB]` as physics** — Landauer converts bits to
joules and we have no joules — **`[exact]` as bookkeeping.** The flagged GAP (iii)
synthesis therefore **lands, but as bookkeeping rather than as a lever**, and that
is the honest discharge.

### R31.3 Anti-symmetry: the central claim DIES, measured — and it dies three ways

**What is exact but is a labelling.** Subsets are basis vectors of the exterior
algebra `Λ^{m̄}(F^{μ_n})`; the Slater determinant is the Vandermonde is the DFT
determinant is the Weyl denominator. All four identifications are correct and all
four are **already in the repo**. They rename the configuration space; they add no
mechanism.

**The central claim — that the symmetric/antisymmetric split under the block
action aligns with crystal/gas — is false, and it fails on equivariance.**
Measured at `n = 16, D = 4, B = 4, q = 3, p = 193`, 400 random block permutations:

```text
        crystal members : syndrome preserved by a random σ ∈ S_B   400 / 400
        gas members     : syndrome preserved                        23 / 400
```

> **The syndrome map is not `S_B`-equivariant off the crystal.** So the fibres
> carry **no `S_B`-representation at all**, and there is no symmetric/antisymmetric
> decomposition of them to align with anything. (This is R21.2's groupoid
> correction, now measured: the block action is *partial*, defined on the crystal
> and undefined elsewhere.)

**And the dichotomy does not exist in our setting anyway.** Our configuration
space is `Finset`-valued — subsets, not multisets — so it is **entirely
antisymmetric**. There is **no symmetric sector to contrast with**, and the
fermion/boson opposition the seed wants has no second term.

**Third kill, independent:** R21.4 already showed the grade involution (the
half-swap `A ⊔ ζB ↦ B ⊔ ζA`) is **not in the commutant**, because
`twist_ζ ≠ id` on the band. The graded/super structure was retired there.

> `[VERDICT — killed on contact, three independent ways]` exterior algebra is a
> labelling; `S_B` is not a symmetry of the syndrome map; there is no symmetric
> sector; and the grading was already dead.

### R31.4 Net

| part | tag | verdict |
|---|---|---|
| 1 narrative | `[SUPPORTED]` | one lattice, two consequences. **Dishonest sentence found in advance**: "the crystal is why the prize is hard" — it fits budget with 4.83 bits to spare; the gas is what is unpaid. Three fences listed |
| 2a–b Kolmogorov | `[THM]`, empty | exact description; incompressibility **reproves** `−56.5` and cannot exceed it — counting compressible strings *is* the first moment |
| 2c Krohn–Rhodes | `[THM-shape]`, re-description | group part collision-free, aperiodic part creates every collision — exact form of "symmetry cannot store", = R21.5 relabelled |
| 2d Landauer | `[exact]` bookkeeping, `[VOCAB]` physics | `n` bits erased per fold, all content in the last one; GAP (iii) lands as bookkeeping |
| 3 anti-symmetry | `[KILLED]`, measured | not `S_B`-equivariant (400/400 vs 23/400); no symmetric sector exists; grading already dead in R21.4 |

---

## R32 — the integration round: one exact convergence, one self-correction, four scope boundaries

*Six items. **The headline is (e): the pre-program's monoprime saturation exponent
`⌈w/2⌉` IS R15's Galois multiplicity `⌈q/2⌉` — the same theorem discovered twice
from opposite ends, and the pre-existing sweep data confirms it SHARPLY (min = the
prediction, exactly, in 7/7 strata, 0 violations). That also self-corrects R20.***

### R32.1 (a) The GSS integral-domain obstruction — confirmed, and the options are honest

GSS Appendix A Definition 1 requires an **integral domain** by name. Our syndrome
ring is `F[X]/(X^n − 1) ≅ ∏_{μ_n} F` — a CRT **product**, which is exactly what a
domain cannot be, and the product structure is not incidental: it *is* the
evaluation map that defines the code. **The obstruction is confirmed exactly as
hypothesised, and it is structural, not technical.**

Honest options, both **new work rather than transcription**:

1. **Work one level up, in `F[X]` itself** (a domain), carrying the ideal
   `(X^n − 1)` as data rather than quotienting. Costs: the unification's statements
   become statements about ideals, and the Johnson-type conclusion — which GSS
   never derived anyway — has to be re-derived from scratch.
2. **Extend the unification past domains** to CRT-decomposable rings. This is the
   honest target and it is a research programme, not an import.

**And the Johnson bound is not in their unification at all** — deferred to "a more
quantitative version … using norms on the underlying rings", left unexecuted.

### R32.2 (b) The norms pointer — a qualified YES, with the qualification stated

`sepRes`/`pairSep` is `Res(Φ_n, ·) = N_{ℚ(ζ_n)/ℚ}(·)` — **a norm on `ℤ[ζ_n]`**, and
R15/`Multiplicity15` is a *quantitative* theory driven by it: forced `p`-divisibility
of a norm versus the archimedean size of that same norm.

> **`[POSITIONING, qualified]`** We execute a norm-based quantitative theory on the
> underlying ring, of the kind GSS defer — **but aimed at a different target.**
> Their deferred programme was to obtain a *Johnson-type radius* within their
> unification; ours obtains *rigidity mod p*. **Same tool, different theorem.** The
> citable sentence is therefore *"a quantitative theory on the underlying ring via
> norms, in the spirit of the programme GSS leave unexecuted"* — **not** "we
> execute their programme". Overclaiming here would be the cheapest available
> error and it is worth pre-empting.

### R32.3 (c) The three-stratum spine anticipated mode 12 — and the convergence is sharper than either

The spine: *dependence on the host prime factors into **type** (congruence data),
**scale** (entropy data), **residue** (visible only to the arithmetic of `ℤ[ζ_n]`);
the past-Johnson soundness problem lives entirely in the residue.*

Against the R-series' two independent measurements:

```text
   R16.4 : killers are ARCHIMEDEAN-TYPICAL (killer/random GM/QM ∈ [0.994,1.036]),
           and the archimedean estimate is tight to 4.2 % (γ/2ln2 of a 10.0 deficit)
   R20.4 : the p-adic VALUATION profile is FLAT — 94 % all-ones on forced content
```

> **Both coarse invariants are non-discriminating.** Archimedean size does not see
> band-killing; `p`-adic *valuation* does not see it either. **What is left is
> exactly ideal membership — which prime above `p` contains the band ideal — and
> that is precisely the spine's "residue" stratum.** The pre-program taxonomy
> anticipated mode 12 by a structural route; the R-series confirmed it by two
> measurements. **Recorded as a convergence, and it is stronger than either half:
> the spine said *where* the problem lives, the measurements say *nothing coarser
> works*.**

### R32.4 (d) T3 vs R7.5 — one parameter, two readings, degenerate at the prize

T3: the melting boundary scales `∝ 1/(fγ)` with `f = ord_n(p)`.
R7.5: there is no nontrivial Galois action on the domain to be equivariant for.

**These are the same parameter.** `f = ord_n(p)` is the order of Frobenius on
`μ_n`, and

```text
        p ≡ 1 (mod n)   ⟺   f = ord_n(p) = 1   ⟺   Frobenius trivial on μ_n
                        ⟺   p splits completely in ℚ(ζ_n)
```

**The prize sits at `f = 1`.** So T3 is silent there by its own caveat ("says
nothing new about `f = 1`"), and R7.5 says the action is trivial. **No
contradiction, and no overlap: T3 lives on the `f > 1` axis, which the prize
instance does not occupy.** The exact scope boundary: T3 constrains soundness
quantities *as a function of the splitting type*; the prize fixes the splitting
type at its degenerate value, where the function is constant.

### R32.5 (e) THE EXCEPTIONALS ARE R15's MULTIPLICITY — confirmed sharply, and R20 needs correcting

The pre-program family `{1217, 1249, 2113, 2273, 2657}` at `n = 32, w = 4` has
monoprime-saturated window resultants

```text
        Res(Φ_n, f_D) = ± 2^a · p^{⌈w/2⌉} .
```

R15.3 proves: for each **odd** `r ≤ q` the unit `u = r^{-1}` gives a *distinct*
prime `σ_u(P) ∣ x_1`, so

```text
        v_p( N(x_1) )  ≥  #{odd r ≤ q}  =  ⌈q/2⌉ .
```

**`⌈w/2⌉` and `⌈q/2⌉` are the same exponent.** The pre-program *measured* it as
"saturation"; R15 *derived* it from Galois multiplicity. And the existing
`results_pairsep_sweep.json` confirms it — **sharply, with equality**:

```text
   q | predicted ⌈q/2⌉ | observed v_p(N(x_1)), nonzero x_1        | min | x_1 = 0 | verdict
   1 |       1         | {1:103, 2:13, 3:4}                       |  1  |    0    | EXACT
   2 |       1         | {1:68, 2:12}                             |  1  |    0    | EXACT
   3 |       2         | {2:68}          ← constant               |  2  |    2    | EXACT
   4 |       2         | {2:34, 3:6}                              |  2  |    0    | EXACT
   5 |       3         | {3:36}          ← constant               |  3  |    4    | EXACT
   (accidental ℓ ≡ 1 mod n)  q=1 {1:99,2:1}, q=2 {1:5}            |     |         | EXACT
```

**7/7 strata, minimum equals the prediction exactly, zero violations.** At `q = 3`
and `q = 5` the valuation is *constant* at `⌈q/2⌉` across all 68 and all 36
instances — the multiplicity is not merely a lower bound in practice, it is
attained. (The `x_1 = 0` rows are exact char-0 vanishings, i.e. block pairs, where
`v = ∞`.)

> **`[CONVERGENCE, exact]` "The resultant is the sole known discriminator, and it
> saturates at `p^{⌈w/2⌉}`" is R15's Galois-multiplicity theorem, observed before
> it was proved.** Two independent discoveries of one object, from opposite ends —
> and R15 *explains* the pre-program's empirical exponent. The pre-program dataset
> should be imported into the census record as confirming data.

**`[SELF-CORRECTION to R20.4]`** R20 read the designated-prime profiles
(`(2,2,2)` at `q=3`, `(3,2,3,4,3)` at `q=5`) as *"selection, not force"*. **That is
wrong for the leading entry: `v_p(N(x_1)) = ⌈q/2⌉` is FORCED by R15**, and the
observed leading entries `2` and `3` are exactly `⌈3/2⌉` and `⌈5/2⌉`. R20's
"94 % all-ones" observation stands — but only because every accidental-killer cell
in the sweep has `q ∈ {1,2}`, where `⌈q/2⌉ = 1`. **The flatness R20 reported is the
`q ≤ 2` special case of R15's law, not evidence against filtration.** R20's
*conclusion* (no exploitable higher structure) is unaffected — R16.1's tightness
argument is what carries it — but its *reasoning* is corrected here.

### R32.6 (f) The tower fingerprint — available, no current consumer

`ord_{2^k}(p)` in closed form, Mathlib-backed via `padicValNat.pow_two_sub_one`,
verified `p < 10^5`. **It slots nowhere on the current frontier, and the reason is
R32.4: the prize has `f = ord_n(p) = 1`,** so every `f`-parameterised statement is
evaluated at its degenerate point. Not `HistogramStability` (its `p`-parameterisation
is by size, not by order); not the phase plane (whose `L`-axis is `log₂|F|`, not an
order). **Recorded as available; consumer to be identified if a non-split variant
is ever studied.**

### R32.7 Net

| item | verdict |
|---|---|
| (a) GSS domain obstruction | **confirmed, structural**; two honest options, both new work |
| (b) norms pointer | **qualified yes** — same tool, different theorem; the careful sentence is given |
| (c) three-stratum spine | **convergence** — spine said *where*, R16/R20 say *nothing coarser works*; residue = ideal membership |
| (d) T3 vs R7.5 | **one parameter** `f = ord_n(p)`; prize sits at `f = 1` where both are degenerate; no contradiction, no overlap |
| (e) exceptionals | **EXACT CONVERGENCE** — `⌈w/2⌉ = ⌈q/2⌉`, confirmed sharply 7/7, and R15 explains the pre-program's measurement. **R20.4 self-corrected** |
| (f) tower fingerprint | available, **no consumer** at `f = 1` |

---

## R33 — what a code crystal IS: the generalization, four axes, one kill

*Foundations round; the payoff is definitions. **Headline: the general definition is
one line of character theory, `d0` becomes a SET rather than a number once the
divisor lattice stops being a chain, R21's degeneracy is NOT 2-power-specific, and
the quasicrystal axis dies on a theorem — but its death names the right
interpolating family, which is the `ε`-biased one.***

### R33.0 THE DEFINITION [the deliverable]

> **Code crystal, general form.** Let `G` be a finite abelian group (the domain),
> `Ĝ` its character group, and `R ⊆ Ĝ` a **band**. Call `M ⊆ G` *protected* if
> `χ(M) := Σ_{x∈M} χ(x) = 0` for every `χ ∈ R`.
>
> For `H ≤ G`, a union of `H`-cosets is protected **iff `R ∩ H^⊥ = ∅`**
> (since `χ(coset) = 0` unless `χ|_H = 1`). Define
> ```text
>    CRYSTAL AT LEVEL H  :=  { unions of H-cosets } ,   admissible iff R ∩ H^⊥ = ∅ ;
>    CRYSTAL SCALE(S)    :=  the minimal such H  (equivalently maximal H^⊥ ∩ R = ∅) ;
>    CEILING             :=  C(B, j)  if |H| ∣ |M| ,  else  C(B−1, ⌊|M|/|H|⌋) ,   B = [G:H] .
> ```

Every named object is a special case: `μ_n` is `G = ℤ/n`; the band is
`R = {χ_1,…,χ_q}`; `d0(q)` is the crystal scale; `psum_block_eq_zero` is
`χ(coset) = 0`; `ClassCeiling`/`Anchored`'s two-branch law is the ceiling; and
`Λ_max = ` a **stabilizer index** `[S_B : S_j × S_{B−j}]` (R21.1).

### R33.1 The group axis — 2-power enters at exactly one place: the lattice is a CHAIN

**Char-0 rigidity, general `m`.** `c ∈ {−1,0,1}^{ℤ/m}` with `c(ζ^r) = 0` for
`r ∈ R` forces `Φ_{m/gcd(m,r)} ∣ c` for each `r`, hence

```text
        ∏_{d ∈ D(R)} Φ_d  ∣  c ,        D(R) := { m/gcd(m,r) : r ∈ R } .
```

**For `m = 2^v` the divisors form a CHAIN, so `D(R)` is an interval and the product
telescopes** to `(Y^m−1)/(Y^{m/2^{S+1}}−1)` — which is exactly why the conclusion
is *"`c` is periodic with a single period `d0(q)`"* and why `d0` is **a number**.

> **For general `m` the divisor lattice is not a chain, the product does not
> telescope, and the conclusion is only "`c` lies in the cyclotomic ideal
> `(∏_{d∈D}Φ_d)`". Consequently `d0` becomes a SET of pairwise incomparable
> minimal scales, and the crystal has SEVERAL INCOMPARABLE SPECIES rather than one
> tower.** That is the essential 2-power input, and it is the only one.

`[LIT]` **Lam–Leung** classifies vanishing sums of `m`-th roots of unity with
*non-negative* coefficients — weights in `ℕp₁ + … + ℕp_r`. That is the **`q = 1`,
unsigned** analogue of `d0`; our band problem is `q` equations with *signed*
coefficients, whose general form is the cyclotomic-ideal statement above. **Related,
not identical — do not cite it as the generalization of `d0`.**

**Non-abelian, one paragraph.** The crystal notion survives: for `N ⊴ G`, unions of
`N`-cosets are annihilated by every irrep not factoring through `G/N`, so
"protected sector = coset unions of a normal subgroup" is exactly right in the
group-algebra setting, and group codes (ideals of `F[G]`) are a real category.
**But an *evaluation* code lives on a subset of `F^×`, which is abelian by
construction.** So non-abelian generality requires leaving the field-evaluation
setting for `F[G]` — a genuine generalization that is **no longer Reed–Solomon**.
Content exists; it is outside our category.

### R33.2 The fold axis — and R21's degeneracy is NOT 2-power-specific [THM-shape]

A **fold** is a surjection `π : L ↠ L'` inducing a transfer on fibre counts.
Classified:

```text
   (a) power folds  x ↦ x^d        = quotient by μ_d        Descent.powDescend  ✓ crystal-preserving
   (b) coset splits L = L' ⊔ ζL'   = the R10 transfer                            ✓ crystal-preserving
   (c) FRI folds    f ↦ f_e + γf_o                        — a fold of FUNCTIONS, not domains
   (d) non-group surjections                              — no convolution structure
```

> **`[general statement]` A fold preserves the crystal iff its fibres are unions of
> blocks (equivalently: `π` is a morphism of filtered domains, `π^{-1}(H') ⊇ H`).**
> (a) and (b) satisfy this by construction; (c) is a different type entirely
> (it acts on the message space, and is where `FoldCoupling` lives); (d) has no
> transfer.

**R21's degeneracy generalizes.** Its argument was `annealed_v = log₂C(2^v, δ2^v) −
q·L`, with the content sitting where this crosses zero. **The only inputs are
(i) the domain grows geometrically along the tower and (ii) the band `q` is
fixed.** Neither is 2-power-specific:

> **Every fold tower with geometric growth and a fixed band concentrates 100 % of
> its content in the last fold.** The `2^20 = q·256` coincidence set *where* the
> crossing happens, not *that* it happens.

### R33.3 The quasicrystal axis — killed on a theorem, and the kill names the right family

**`[THM-shape] Over a finite abelian group, pure-point diffraction ⟺ periodicity.
There is no quasicrystalline middle, and therefore no cut-and-project domain over
a finite field.** Three independent reasons, any one sufficient:

1. **Every homomorphic image of a subgroup is a subgroup.** Any "projection" over
   `F_p` is a group homomorphism with finite kernel, so projecting a subgroup can
   only produce a subgroup — periodic by construction.
2. **Cut-and-project needs an irrational slope**, i.e. a *continuous* internal
   space and a window with measure-zero boundary. A finite field has neither: no
   metric, no measure, no irrationality.
3. **The dual is finite.** Diffraction is `|Σ_{x∈L}ψ(ξx)|²` on `Ĝ`, which is
   finite; "pure point" means supported on few `ξ`, which for a finite abelian
   group means supported on the annihilator of a subgroup — i.e. `L` is a union of
   cosets. There is no room for a singular-continuous or aperiodic-pure-point
   intermediate.

**And the corpus note already had the structural reason, in better language:**
`ℤ[ζ_n]` casts **two shadows** — an *arithmetic* one (reduce mod `p` → `μ_n`, our
host) and a *geometric* one (cut-and-project → the quasicrystal). **They are
SIBLINGS of one parent, not a construction of one inside the other.** R33.3
upgrades that from a table entry to a theorem: the geometric shadow **cannot** be
taken inside `F_p`.

**`[THE REDIRECT — and it is the round's second deliverable]`** The interpolating
family the derandomization frame (R26.6, `[680] §7`) actually wants is not
quasicrystalline; it is **`ε`-biased**. The parameter is *bias*, not a window:

```text
        subgroup  : diffraction concentrated  ⟹  crystal exists, FFT exists
        ε-biased  : diffraction bounded by ε  ⟹  crystal atom suppressed to ≤ ε·(crystal count)
        random    : diffraction flat          ⟹  no crystal, no FFT, no explicitness
```

> **Prediction, falsifiable:** on an `ε`-biased evaluation set the crystal ceiling
> `C(B−1,j)` is replaced by an `ε`-suppressed bound, so *"how much aperiodicity
> removes the crystal"* has the exact answer **"bias `ε` removes all but an
> `ε`-fraction of it"** — and the trade is exact: **explicitness + FFT ⟺ subgroup
> ⟺ crystal; low bias ⟺ no crystal ⟺ no fold tower.** The prize instance chose the
> first column, and the crystal is the invoice.

### R33.4 What ports, with hypotheses

| theorem | ports to | hypothesis needed |
|---|---|---|
| `psum_block_eq_zero` | any finite abelian `G` | `R ∩ H^⊥ = ∅` |
| `ClassCeiling`, `Anchored` two-branch law | any finite abelian `G` | coset structure only |
| `Λ_max` = stabilizer index (R21.1) | any `G` | crystal transitivity |
| R21 tower degeneracy | any fold tower | geometric growth + fixed band |
| `d0(q)` as **a number** | **`G` cyclic of prime-power order only** | divisor lattice is a **chain** |
| char-0 rigidity as *single period* | **2-power only** | telescoping of `∏Φ_{2^s}` |
| R15 Galois multiplicity | any `G` with `(ℤ/m)^×` acting on `R` | count becomes `#{r ∈ R : gcd(r,m)=1}` |
| **the three-stratum spine** | any `m` | type = splitting of `p` in `ℚ(ζ_m)`; scale = entropy; residue = ideal membership in `ℤ[ζ_m]` |

### R22-RETRACTION (2026-07-29, filed by the orchestrator at the author's own request)

R22's headline — "unconditional beyond-Johnson determination proved to
1.568×J" — is RETRACTED. The claim rested on the informal all-rows
archimedean estimate (Σc² ≤ 2t at every band row); the formalized
instantiation (NormBound/PhasePlane, BREAK 1b) shows that energy is an
equality ONLY at row 1: twisted rows a ↦ 2^k·a mod n are 2^k-to-one with
per-row constant 1 + ½log₂t + k/2, row 2 already fails by 516,608 bits
at the (0.4592, 256) point, and the extremal case of the row-energy
growth is precisely the block-structured case the conclusion concerns —
a wall (R16.2's relative-norm loss, located exactly), not slack. What
SURVIVES of R22: the phase-plane framing, the freezing-line reading (now
exact via T = 1/log p), the R15-firing map AT ROW 1 (3,584 bits of
margin — real and exactly that thin), and the scale-invariance of mode
12 along the critical curve. What does not: any unconditional zone above
Johnson. R24's layer sum inherits the same gap (it consumed R22's
zone). The row refactor (rowNorm/rowEnergy) makes this class of error
typecheck-impossible going forward. Third instance of the program's
central hygiene lesson: instantiation catches what reading does not.

---

## R34 — spins, frustration and molecules: one exact identification, four kills, and the reason the Guerra toolkit never transferred (2026-07-29, user seed)

*Three items. **The headline candidate does NOT land as proposed — its reasoning
is exactly backwards, and I give the falsifier. What lands instead is better: the
frustration reading names, in one sentence, WHY the entire spin-glass toolkit
failed to transfer, and the molecular reading produces one genuinely tight exact
hit at the prize.***

### R34.0 Summary table

```text
  item                                proposed              verdict
  ----------------------------------  --------------------  --------------------------------
  1a  no geometry ⟹ no frustration    mechanism             KILLED — BACKWARDS (SK is THE
                                                            geometry-free model, maximally
                                                            frustrated; K_128 has 341,376 △)
  1b  RigidPair.trans' = holonomy-0   mechanism             KILLED — transitivity forgets the
                                                            sign; SK's flip groupoid is
                                                            transitive AND maximally frustrated
  1c  the band system is              —                     [THM] — and it is a FOURTH NAME
      frustration-free                                      for χ(coset) = 0
  1d  "unfrustrated ⟹ tractable"      (not proposed —       FORECLOSED in advance: ferromagnetic
                                       a hope to kill)      Ising Z is #P-hard; our question
                                                            is a COUNT, not a ground state
  2   spin as an internal DOF         adjudicate            ABSENT — but occupation IS the Ising
                                                            spin, and block moves are KAWASAKI
  2*  why the toolkit never           —                     [THM-shape] THE REAL MECHANISM:
      transferred                                           no quenched coupling measure
  3a  d0 ≤ 2q, Blakers–Massey shape   dictionary            SHAPE KILLED (binary rounding, not
                                                            excision) — but EQUALITY at the prize
  3b  half-defects = radicals         dictionary            [EXACT] and TIGHT BY ONE
  3c  canonical join / bond           prediction            KILLED — 2^8184.2 resonance structures
  3d  bond-energy additivity          prediction            KILLED — E is size-independent
```

---

### R34.1 The headline candidate is backwards, and the falsifier is one line

The proposal: *our crystal has no geometry (R21.3/R33: blocks freely
interchangeable, the groupoid is `S_B`, complete-graph-shaped), frustration is
geometric (odd/negative cycles), therefore no frustration, therefore no glass.*

**The first arrow fails, and it fails in the worst possible direction.**

> **`[KILLED]` The Sherrington–Kirkpatrick model IS the geometry-free model.**
> SK is defined on the complete graph with infinite-range couplings — precisely
> "no geometry, all pairs equivalent" — and it is the archetypal spin glass, with
> full Parisi RSB. Finite-dimensional geometry is what makes glassiness *harder*
> to establish (Edwards–Anderson in `d = 3` is still open in places), not what
> causes it. **Absence of geometry is the SK hypothesis, not an obstruction to
> glassiness.**

Concretely, at our parameters `B = n/d0 = 128`, and `K_128` contains
**341,376 triangles** — the complete graph is the most cycle-rich object on `B`
vertices, not the least. "Complete-graph-shaped" is maximal odd-cycle content.

**And `RigidPair.trans'` is not holonomy-freeness.** Naming the mechanism on each
side:

* **Frustration** is a ℤ/2-valued *cocycle* on the constraint graph: a cycle `C`
  is frustrated iff `∏_{(i,j)∈C} sign(J_ij) = −1`. Frustration-free (Harary
  balance) means the cocycle is a *coboundary* — gaugeable away by `s_i ↦ ε_i s_i`.
  Frustration lives **entirely in the signs**.
* **`RigidPair.trans'`** (`Commutant.lean` :232) says: if `M ∖ N`, `N ∖ M`,
  `N ∖ P`, `P ∖ N` are block unions then so are `M ∖ P`, `P ∖ M`. It is
  transitivity of a *relation*. **No value is transported along any path; there is
  no cocycle to be trivial.**

> **THE FALSIFIER, one line: the single-spin-flip groupoid of the SK model is
> transitive** (any configuration reaches any other by flips) **and SK is
> maximally frustrated.** Transitivity is therefore *compatible with maximal
> frustration*, so it cannot imply its absence. Transitivity forgets the sign;
> frustration is nothing but the sign. **`[KILLED]`**

This is the round's discipline point and it is the same one as R31/R32: *name the
operation on each side.* "Path-independence" was doing double duty for two
different things — reachability (a relation) and holonomy (a cocycle).

---

### R34.2 What IS true — and it is a fourth name, not a fifth discovery

Frustration-freeness has a precise definition: for `H = Σ_α H_α` with each `H_α`
bounded below, the system is **frustration-free** iff
`argmin H = ⋂_α argmin H_α ≠ ∅` — the ground state minimises *every local term
simultaneously*.

Take `H(M) = Σ_{r=1}^{q} |E_r(M)|²` with `E_r(M) = Σ_{a∈M} g^{ra}`. Then:

> **`[THM]` The band constraint system is frustration-free, and the witness is
> `Crystal.psum_block_eq_zero` / `Commutant.blockSum_eq_zero`: a full block has
> vanishing band sum at EVERY row `r ≤ q < D` SEPARATELY.** The block family lies
> in `⋂_r argmin H_r`, which is therefore nonempty and exponentially large.

**The Lean proof exhibits it structurally, not just propositionally.**
`Commutant.bandSyn_move_of_blockSum_zero` takes hypotheses
`hPz : ∀ r : Fin q, ∑ a ∈ P, g^((r+1)·a) = 0` and `hQz` likewise, and its proof
is `funext r; …` — **row-local, never coupling two rows.** Frustration-freeness is
visible in the proof's shape: no row is ever traded against another.

**But this is not a new face.** `Σ_{a ∈ block} χ(a) = 0` is the identity the last
round certified under three names (closed-shell nobility = Meissner expulsion =
syndrome inertness). Frustration-freeness is a **fourth name for the same
identity**, and it must be booked that way.

> **`[VOCAB→THM, but not new]` ONE identity, now FOUR names.** The bookkeeping
> discipline from the condensed-matter round holds: the count of *mechanisms* did
> not go up.

**Does it upgrade no-glass from MEASURED to MECHANISM? No — and the reason is that
the banked argument was already stronger.** `NOGLASS.DEFICIT.THIRTYTWO` establishes
no-glass through the *overlap structure*: the crystal's overlap distribution is
Johnson-scheme / replica-symmetric, and crystal overlaps are **not** ultrametric
(explicit 3-subset counterexample), with ultrametricity identified as the glass
signature. Frustration-freeness is a statement about the *constraint system*;
"frustration-free ⟹ no RSB" is a **physics heuristic, not a theorem** — it would
be the weaker route and the conditional one. **The proposed upgrade is declined:
the existing route is better.** `[PLAUS]` at best for the implication;
`[THM]` only for the frustration-free half.

**A false hope, foreclosed before anyone has it.** Frustration-freeness is exactly
what makes some hard problems easy: the random-field Ising ground state is
computable in polynomial time by min-cut *because* the model is unfrustrated,
while SK / 3D Edwards–Anderson ground states are NP-hard (Barahona) *because* they
are frustrated. One might therefore hope our unfrustrated system is "easy".

> **It does not transfer, and the reason is the quantifier, not the difficulty.**
> Those results are about a **ground-state energy** (an optimisation). Our
> quantity `Λ_max` is a **count** of configurations at fixed energy. Counting is
> `#P`-hard even for completely unfrustrated models — the *ferromagnetic* Ising
> partition function is `#P`-hard exactly (Jaeger–Vertigan–Welsh), notwithstanding
> the Jerrum–Sinclair FPRAS. **Unfrustrated does not mean easy when the question
> is counting.** Consistent with R29's "no complexity floor", and this is the
> third time the members/moves-style quantifier shift has been the whole content.

---

### R34.3 Spin: absent as an internal degree of freedom, present as the occupation

**The occupation IS an Ising spin.** `s_a := 2·1_M(a) − 1 ∈ {±1}` for `a ∈ μ_n`,
with the constraint `Σ_a s_a = 2m̄ − n` fixed. So the model is not spinless; it is
Ising with **conserved magnetisation**.

> **`[EXACT]` Block moves are KAWASAKI dynamics, not Glauber.**
> `Commutant.BlockMoveDefined` requires *one full block out AND one full block in*
> — an exchange, conserving `|M|` exactly. The correct dynamical name is the
> conserved-order-parameter (Kawasaki) one, at **block granularity**. This is a
> naming fix worth having: the free energy `f(t)` is a *constrained* free energy
> at fixed magnetisation, which is why it is a function of the move size `t` and
> not of a field.

**Is there any internal degree of freedom?** The candidate offered is the fold's
coset label (the two halves of the split as a spin-½).

> **`[KILLED]` by `Commutant.halfSwap_iff` (:335).** The half-swap
> `A ⊔ ζB ↦ B ⊔ ζA` preserves the band syndrome **iff `E(A) = E(B)`**, because the
> two differ by `(1 − g^r)(E_A − E_B)` and `g^r ≠ 1` on the band. **The syndrome
> SEES the coset label.** A spin degree of freedom is one the Hamiltonian is
> *symmetric under*; this one is measured by the observable. It is a coordinate,
> not a spin. (Same theorem that killed the R21.4 super hazard — the fold's twist
> is doing both jobs.)

No other candidate survives either: the block index is a position label, and the
`p`-adic valuation of R15/R20 is a grading with no symmetry attached (R31.3: no
symmetric sector at all).

> **Verdict: there is exactly one variable, the occupation, and no internal index
> above it.**

**But do NOT conclude "no spin + no geometry ⟹ clean phase diagram".** That is
R34.1's error re-run: SK has neither an internal index nor geometry, and it is the
glassiest model in the subject. The clean phase diagram has a different cause, and
naming it is this item's real output:

> **`[THM-shape]` THE MECHANISM: our disorder is in the BOUNDARY CONDITION, not in
> the COUPLINGS.** The domain `μ_n`, the band `r = 1..q` and the coupling constants
> `g^{ra}` are **fixed and identical for every instance**; the received word `y`
> only selects *which level set* of a fixed observable we condition on. In SK the
> Hamiltonian *itself* is drawn at random — the disorder IS the interaction.
> Frustration requires **competing couplings**; a system with deterministic
> couplings and one explicit global solution has none, whatever its topology.

**And this is exactly why the Guerra toolkit never transferred.** The banked
verdict (`C1_convergence_and_bounds_map.md`, `notes/mbl_eth_no_glass_transfer.md`)
is *"NO TRANSFER: O1 no product measure, O2 McDiarmid vacuous, O3 max_z is an
order parameter not a free energy"*, recorded as three separate obstructions.

> **They are one obstruction.** Guerra–Toninelli interpolation, Ghirlanda–Guerra
> identities, Aizenman–Lebowitz–Ruelle and the Parisi machinery all **interpolate
> in the coupling distribution** — they deform `J` along a path and differentiate.
> **We have no coupling distribution to deform.** "O1 no product measure" is not a
> technical inconvenience; it is the statement that the object those methods act
> on does not exist here. **Guerra was not the sixth costume; it was the first tool
> with no handle.**

---

### R34.4 Molecules: one tight exact hit, three kills

**The Blakers–Massey shape is vocabulary.** `d0 ≤ 2q` holds for every `q ≥ 1`
(verified `q ≤ 10^5`), with equality **iff `q` is a power of two**. Mechanism check:

* Blakers–Massey / excision: the connectivity of a join is `a + b + 1`, proved by
  a homotopy-excision statement about a pushout square.
* `d0(q) ≤ 2q`: `d0(q) = 2^{⌈log₂(q+1)⌉}` is the smallest power of two exceeding
  `q`, and **binary rounding overshoots by at most a factor 2.**

> **Different operations — one is excision, one is rounding. `[KILLED]` as a
> shape.** But the *arithmetic* is worth keeping, because of where we sit:

> **`[EXACT]` At the prize, `d0 = 2q` is an EQUALITY**: `q = 4096 = 2^12` is a
> power of two, so `D = 8192 = 2q` exactly. **The prize sits at the extreme point
> of the inequality** — the same 2-adic exactness that R12/R22 identified as the
> jump in `d0`, seen from a third side.

**The radical reading lands, and it is tight by exactly one.**

```text
    D/2 = 4096  =  q                 half-block size
    q + 1 = 4097                     unconditional floor on a move side
                                     (Defect.card_sdiff_add_card_sdiff_ge:
                                      |M △ M'| ≥ 2q+2, so each side ≥ q+1)
    deficit = 1                      ← the entire margin
```

> **`[EXACT]` A half-block is a MAXIMAL RADICAL.** At the prize a block is exactly
> two halves of size `q`, and `q` is exactly **one below** the unconditional
> minimum support of a move side — sporadic or block, at char `p` or char 0. So a
> half-block **provably cannot exist as a free move**, and it is the **largest**
> set of which that is provable. The block is therefore the smallest stable unit
> precisely because it is two maximal-but-unstable halves bound together. The
> radical/covalent picture is exact here, and the margin is `1`.

**But the bond is maximally delocalised, so there is no canonical join.** For a
block `P` and *any* bipartition `P = P₁ ⊔ P₂`, we have `Σ_{P₁} g^{ra} = −Σ_{P₂} g^{ra}`
for every `r ≤ q`, trivially. Hence:

> **`[KILLED]` Every one of the `C(8192,4096)/2 = 2^8184.2` balanced bipartitions
> is an equally valid "radical pair".** There is no canonical decomposition, no
> preferred bond — resonance is **total**, delocalisation is complete. The
> prediction "minimal moves split into two radical halves in a canonical way" is
> false, and the failure is maximal rather than marginal.

**Bond-energy additivity fails on both terms.** With `f(t) = S(t) − E`,
`E = q·log₂p = 1,048,576` bits and `S(t) = log₂[C(m̄,t)·C(n−m̄,t)]`
(formula validated against the banked `f(2049) = −1,009,908`: computed
`−1,009,908.1`):

```text
    k blocks    t         E (bits)     S (bits)      f = S−E        f/k
    ---------------------------------------------------------------------
       1        8192      1048576      121739.1     −926836.9   −926836.9
       2       16384      1048576      210349.7     −838226.3   −419113.2
       4       32768      1048576      353653.6     −694922.4   −173730.6
       8       65536      1048576      569943.6     −478632.4    −59829.1
      16      131072      1048576      850652.1     −197923.9    −12370.2
      32      262144      1048576     1048510.2        −65.8        −2.1
```

> **`[KILLED]` There is no per-bond energy and no dissociation energy.** The
> energy term is `q·log₂p` for **every** `k` — size-independent, exactly last
> round's `E = q` — so it cannot be apportioned per bond; and the entropy is
> strictly subadditive per bond (`S(D) = 121739.1`, `S(2D)/2 = 105174.8`,
> `S(4D)/4 = 88413.4`). Neither term is additive, so "bond energy" is not a
> definable quantity here. **The molecular energetics do not exist; only the
> molecular combinatorics do.**

**One number worth banking from the table.** `max_t f(t) = −65.82 bits at
t = 262,145` — **the crystal's narrowest margin over any excitation, in the
block-move bookkeeping.** (Same order as, and *not* to be identified with, the
anchored annealed `−56.49` bits, which uses `C(n,t)C(n−t,t)`; two bookkeepings,
two numbers, do not merge them.)

**Isomers.** Fibre members of equal size, same "formula" (`|M| = m̄`) and different
structure — that is a *restatement of what a fibre is*, and the two-branch law is
a dichotomy on `D | m̄`, not a classification of families. **`[VOCAB]`**, adds
nothing.

---

### R34.5 What this round changed

```text
   ADDED   [THM]      the band system is frustration-free (row-local proof shape)
                      — but it is a FOURTH NAME for χ(coset) = 0, not a new mechanism
   ADDED   [THM-shape] the disorder is in the BOUNDARY CONDITION, not the couplings
                      — the single reason the entire Guerra/GG/ALR toolkit has no handle
   ADDED   [EXACT]    d0 = 2q is an EQUALITY at the prize (q a power of two)
   ADDED   [EXACT]    half-blocks are MAXIMAL RADICALS, tight by exactly 1
   ADDED   [EXACT]    block moves are KAWASAKI (conserved), not Glauber
   ADDED   [MEASURED] max_t f(t) = −65.82 bits at t = 262,145
   KILLED             "no geometry ⟹ no frustration"  (SK is the geometry-free model)
   KILLED             "RigidPair.trans' = zero holonomy"  (SK's flip groupoid is transitive)
   KILLED             "unfrustrated ⟹ tractable"  (counting is #P even for ferromagnets)
   KILLED             spin as an internal DOF  (halfSwap_iff: the syndrome sees the label)
   KILLED             Blakers–Massey shape for d0 ≤ 2q  (rounding, not excision)
   KILLED             canonical radical join  (2^8184.2 resonance structures)
   KILLED             bond-energy additivity  (E is size-independent)
   DECLINED           the proposed no-glass upgrade — the banked ultrametricity route
                      is strictly stronger than the frustration route
```

**The round's transferable lesson.** Twice now — R34.1 and R34.3 — the same error
was available: *inferring a property from the ABSENCE of structure.* Absence of
geometry does not give absence of frustration; absence of spin does not give a
clean phase diagram. In both cases the model that has neither (SK) is the
counterexample. **What produces our phenomenology is a PRESENCE: one explicit,
exponentially large, deterministically-specified common solution to every band
row.** Presence of a witness, not absence of structure. The guard should be stated
that way from now on.

---

## R35 — Schrödinger, kinetic energy, and Shor/HSP: two exact operator identities, one actionable row-stratification, and the HSP frame assumes the open input (2026-07-29, user seeds)

*Four seeds. **Every one of them produces an exact statement about our objects —
but three of the four exact statements are KILLS, and the fourth is a fifth name
for an identity already certified four times. The round's one piece of forward
motion is arithmetic nobody asked for: exactly half the band rows are
degeneracy-free, and they are exactly R15's rows.***

### R35.0 Verdicts

```text
  seed                              tag        verdict
  --------------------------------  ---------  -----------------------------------------
  Schrödinger / iℏ∂_t               CONTENT    T*T = I + σ = 2·P_even  [EXACT] — the fold
                                               is a partial isometry, NOT unitary; and
                                               "self-adjoint" is not even well-typed
  Schrödinger as a reading          KILLED     β = log p is already pinned REAL; real t
                                               and real β are the same parameter Wick-
                                               rotated. Cannot have both.
  rowEnergy = kinetic energy        KILLED     unweighted ℓ² = the MASS. Kinetic energy
                                               is the |k|²-WEIGHTED sum. No weight, no
                                               Laplacian, no gradient.
  the honest name for BREAK 1b      CONTENT    COLLISION DEGENERACY = gcd(r,n)  [EXACT]
  → the row stratification          CONTENT    2048 of 4096 rows are degeneracy-free,
                                               and they are EXACTLY R15's q/2 rows
  phase-transition table            CONTENT    five names, ONE boundary; + one distinct
                                               axis (Page); + one POINT (Schwarzschild)
  d0 = 2^13 inside the Page range   KILLED     worth −0.49 bits. Anti-evidence.
  blockSum_eq_zero = HSP measure    CONTENT    verbatim [EXACT] — but a FIFTH name
  our band vs Shor's measurement    CONTENT    exactly COMPLEMENTARY supports [EXACT]
  HSP says something about harith   KILLED     the HSP PROMISE *is* harith
  quantum-easy ⟹ classical shadow   KILLED     identification vs counting (verified at
                                               source); no oracle to query
  SvN ⟹ FibreTransitive             KILLED     dim mismatch of EXPONENTIAL type:
                                               2^20 vs 2^1048519.5
```

---

### R35.1 Schrödinger: one exact operator identity, and the seed dies on it

**The exact statement.** Let `T : ℂ[μ_n] → ℂ[μ_{n/2}]` be the fold transfer
operator, `(Tf)(y) = Σ_{x² = y} f(x)`. Then

```text
        (T*T f)(x) = (Tf)(x²) = Σ_{z² = x²} f(z) = f(x) + f(−x)
    ⟹   T*T = I + σ = 2·P_even ,      σ = the antipodal map
```

> **`[EXACT]` The fold has singular values `√2` (multiplicity `n/2 = 524,288`) and
> `0` (multiplicity `524,288`). It is a partial isometry scaled by `√2`, NOT a
> unitary, and it annihilates every odd function.** The crystal is unaffected:
> `D | n/2` (`524288/8192 = 64`), so `σ` permutes blocks and block indicators are
> even.

**This kills the Schrödinger seed at the first joint.** A Schrödinger equation
requires `iℏ∂_t ψ = Hψ` with `H` self-adjoint, hence **unitary** evolution. Our
evolution operator has a kernel of dimension `n/2`. The equation with a
half-dimensional kernel is the **heat** equation (dissipative), not Schrödinger.

**Answering the question as asked — "is the fold semigroup self-adjoint w.r.t. the
Parseval inner product?" — the question is not well-typed.** `T` maps `ℂ[μ_n]` to
`ℂ[μ_{n/2}]`; self-adjointness needs an endomorphism. The only endomorphism in
sight is `T*T`, which *is* self-adjoint and positive, and equals `2·P_even`. That
is the whole content, and it is a projection, not a dynamics.

**And the deeper kill: the dictionary already spent the parameter.**
`BOLTZMANN.TEMPERATURE.IS.LOG.P` pins `β = log p` as a **real** inverse
temperature. Schrödinger needs a **real** `t`. Real `β` and real `t` are the same
complex parameter Wick-rotated (`t → −iβ`); **an object cannot have both from one
parameter.** The thermodynamic reading is already exact; the Schrödinger reading
would have to displace it, and it has nothing to displace it with.

**On the absence of `∂_t` — this is definitional, not an absence-inference**
(R34 guard). The fold tower is indexed by `v ∈ {0,…,20}`: a set of 21 elements,
with no continuum limit anywhere in the construction. There is no `∂_t` in the
same sense that there is no `∂_t` on a 21-element set — a fact about the
definition, not a failure to find one.

**What survives.** The *shift* `M ↦ g^s·M` **is** unitary (a permutation of `μ_n`)
and `Stationary.crystal_eq_stationary` is exactly its fixed-point set. But
stationarity is a **symmetry** statement — invariance under a group action — not a
**dynamics** statement. There is no generator, no evolution, no time. `[VOCAB]` for
"stationary state"; `[THM]` for the fixed-point identity, which is already banked
(`CRYSTAL.EQ.STATIONARY.THM`).

---

### R35.2 Kinetic energy: the name is wrong, and the right name is `gcd(r, n)`

**The kill.** Kinetic energy is `⟨ψ|−Δ|ψ⟩ = Σ_k |k|²·|ψ̂(k)|²` — a `|k|²`-**weighted**
`ℓ²` sum; the weight IS the Laplacian. `NormBound.rowEnergy n r A B = Σ_j (rowCoeff n r A B j)²`
is **unweighted**; by Parseval it is `⟨ψ|ψ⟩`, the **mass**.

> **`[KILLED]` `rowEnergy` is the mass, not the kinetic energy. No weight ⟹ no
> Laplacian ⟹ no gradient ⟹ "kinetic energy of twisted rows" is not the honest
> name for BREAK 1b.**

**The right name, exactly.** `rowCoeff n r A B j` counts collisions under
`a ↦ r·a mod n`, which is **`gcd(r,n)`-to-one** on `ℤ/n`. So

```text
        rowEnergy(r) ≤ gcd(r,n) · 2t ,   attained when A is a union of full fibres
                                          — i.e. exactly the block case (BREAK 1b)
```

> **`[EXACT]` The honest name is COLLISION DEGENERACY, and it is `gcd(r,n)`.** A
> quantity that grows because a map is many-to-one is a degeneracy, not an energy.
> This is R16.2's "relative norms strictly lose", now with its index named.

**The stratification — the round's one piece of forward motion.**

```text
   band rows r = 1..q = 4096,  stratified by  v₂(r) = log₂ gcd(r, 2^20)

     v₂ =  0 : 2048 rows   degeneracy 1     ← NO LOSS
     v₂ =  1 : 1024 rows   degeneracy 2
     v₂ =  2 :  512        4
     v₂ =  3 :  256        8
      …                    …
     v₂ = 11 :    1        2048
     v₂ = 12 :    1        4096            ← r = 4096, the single worst row
                 ————
                 4096                       Σ v₂(r) = q − s₂(q) = 4095 exactly
```

Three exact consequences.

1. **`gcd(r,n) = 1 ⟹ rowEnergy n r A B = 2t`, exactly.** `a ↦ ra` is a bijection of
   `ℤ/n`, so `rA` and `rB` remain disjoint `t`-sets and `rowCoeff` is `±1` on their
   union, `0` elsewhere. **`NormBound.rowEnergy_one` is the case `r = 1` of a
   statement that holds verbatim at all 2048 odd rows.** A one-line generalisation,
   handed to the formalizer as a spec.
2. **Row `r = 2^k·r'` (`r'` odd) is a `μ_{n/2^k}` row raised to the power `2^k`**, via
   `sepRes(twistPoly f 2^k) = |sepRes(n/2^k, f)|^{2^k}`. The dyadic tail is a
   **descent**, and the exponent `2^k` is the entire loss.
3. **The obstruction is a thin dyadic tail**: half the band is clean, and the
   maximal degeneracy `2^12` is carried by **one row**, `r = 4096`.

**Where this actually bites, checked against the Lean.** `Rigidity15.orbit_rigid_of_mult_of_norm_lt`
(:282) needs `hsize` at **every** `r ∈ [1,q]`; `dyadic_rows_of_orbit_rigid` (:318)
does **not** *assume* the dyadic rows — it *derives* them from `horb`, for free.
**So BREAK 1b lives at the `hsize` step, not at the dyadic-row extraction.**

> **THE QUESTION FOR THE FORMALIZER — stated as a question, not a claim.** `hmult`
> (R15's Galois multiplicity) already uses only the `q/2 = 2048` rows coprime to
> `n` — **the same 2048 rows** on which the archimedean `hsize` is loss-free. Is
> there a route to `horb` whose `hsize` hypothesis is restricted to the coprime
> rows? **I do not claim there is.** The descent in (2) says the even rows carry
> genuine extra content (they are `μ_{n/2^k}` statements), so this may be a real
> requirement rather than a bookkeeping artefact. But the coincidence of the two
> row-sets is exact, it was not visible before the row refactor, and it is the
> cheapest thing on the board to check.

---

### R35.3 The phase-transition table, and how many transitions there actually are

Every transition the program has accumulated, with its order parameter and where
it lives. **Exact columns only.**

| # | transition | order parameter | value / locus | status | home |
|---|---|---|---|---|---|
| 1 | crystal / gas | `λ` (twisted-move index): `λ=0` crystal, `λ≠0` gas | R19.1 adversarial `v` | MEASURED | `HARITH.LINE.NO.CRYSTAL.MEASURED` |
| 2 | melting (first order) | crystal fraction `⌊j/d0⌋ / (j/d0)` | `63/63.5 = 0.99213` | THM | `CRYSTAL.FRACTION.NEVER.INTEGRAL` |
| 3 | latent heat | jump in log-count across the wall | `128 − 123.171 = 4.829` bits | THM | `GDCeiling`, `Anchored` |
| 4 | nucleation barrier | critical droplet size | `d0(q) = 8192 = 2q` | THM | `Defect`, R34.4 |
| 5 | freezing / capacity | `F = E − TS` sign | global `−613357`, anchored `+56.5` bits | THM | `BOLTZMANN.TEMPERATURE.IS.LOG.P` |
| 6 | spectral gap (insulator) | sporadic-band DOS; `A < 1` | = the `q`-ary capacity condition | THM | R13 |
| 7 | Frenkel line | sporadic-fraction crossover in `(q,t)` | knee at `d0 = 2q`; **ratio law falsified** | MEASURED | `FRENKEL.KNEE.JOIN.NOT.RATIO` |
| 8 | BEC / two-fluid | condensate fraction `j_M/B` | two-branch law `C(B,j)` vs `C(B−1,j)` | THM | `TWOBRANCH.FIBRE.LAW.MEASURED` |
| 9 | Page / wormhole dominance | replica order `k` | `≈ 2^12.5 – 2^13.9` (3 derivations) | DERIV | R9.6/R11.5/R14.7 |
| — | Schwarzschild | *(not a transition)* | `E = q·log₂p = 2^20 = n` exactly | EXACT | R35.3 below |

**The verdict, which is the point of assembling it:**

> **Rows 1–8 are ONE transition.** The crystal/gas boundary is the freezing line
> (5) = the capacity condition (6) = the spectral gap; its **order parameter** is
> the condensate fraction (2, 8); its **order** is FIRST (bimodal histogram =
> coexistence); its **latent heat** is the 4.829-bit sliver (3); its **critical
> nucleus** is `d0` (4); and its **measured face** is the Frenkel line (7), whose
> ratio law is falsified and whose knee sits at `d0 = 2q`. **Eight names, one
> boundary** — the same bookkeeping discipline as `χ(coset) = 0`'s five names.
>
> **Row 9 is genuinely distinct**: it lives on the *replica order* axis, not in
> `(δ, L)`. It is the only second transition on the board.
>
> **Schwarzschild is not a transition at all — it is a POINT.** `E = q·log₂p =
> 1,048,576 = n` exactly: the energy of the smallest excitation equals the total
> bit-content of the system. That is a coincidence of scales *at the operating
> point*, with no boundary and no order parameter. Filing it as a transition would
> be a category error.

**And one coincidence killed on contact with arithmetic.** `d0 = 2^13` lies inside
the Page range `[2^12.5, 2^13.9]`. Tempting; worthless.

> **`[KILLED]` The range is 1.4 bits wide. A number landing inside a 1.4-bit-wide
> window is worth `−log₂(1.4) = −0.49` bits — it is *anti*-evidence.** Recorded so
> that nobody banks it later.

---

### R35.4 Shor / HSP: the identity is a fifth name, and the frame assumes the answer

**The exact match, verified term by term.** For `G = ℤ/n`, the block is a coset of
`H = m·ℤ/n` with `n = mD`, so `|H| = D` and

```text
     H^⊥ = {r : n | rm} = {r : D | r} ,        |H^⊥| = n/|H| = B = 128
     Commutant.blockSum_eq_zero's hypothesis:  ¬ (D ∣ r)     i.e.   r ∉ H^⊥
```

The abelian-HSP measurement (verified at source) produces
`√(|H|/|G|) Σ_{χ ∈ H^⊥} χ(s)|χ⟩` — supported **exactly** on `H^⊥`.

> **`[EXACT]` `blockSum_eq_zero` IS the abelian-HSP measurement support statement,
> verbatim.** And therefore a **FIFTH name** for `χ(coset) = 0`, after
> nobility / Meissner / syndrome inertness (R-quasihelium) and frustration-freeness
> (R34.2). **The count of mechanisms still does not go up.**

**The sharp statement — and it is the seed's real content.**

```text
     band  R = {1, …, q} = {1, …, 4096}          our observable
     H^⊥   = {0, 8192, 16384, …}                 Shor's measurement support
     min nonzero element of H^⊥ = D = 8192 > 4096 = q   ⟹   R ∩ H^⊥ = ∅
```

> **`[EXACT]` Our band is contained in the exact complement of the HSP
> measurement's support. We observe precisely the rows Shor's algorithm can never
> output.** And `R ∩ H^⊥ = ∅` is *literally* R33's admissibility criterion for a
> code crystal. **The crystal exists if and only if the HSP measurement learns
> nothing from our band** — one condition, read from the two sides.

**Does the HSP view say anything exact about `harith`? Yes: it assumes it.**
The HSP promise is `f(g₁) = f(g₂) ⟺ g₁H = g₂H`.

* **`⟸`** — the syndrome is constant on `H`-cosets — is `psum_block_eq_zero`. Proved.
* **`⟹`** — distinct cosets get **distinct** values, i.e. the syndrome separates
  configurations that are not related by block structure — **is `harith`.**

> **`[KILLED]` The hidden-subgroup framing assumes the open input.** (Type caveat,
> stated because it matters: HSP's `f` is a function on group *elements*, ours a
> function on *subsets*; the shape of the promise transfers, the types do not. The
> conclusion is unaffected — the missing half of the promise is the missing
> theorem either way.)

**Does "abelian HSP is quantum-easy" cast a classical shadow on `Λ_max`? No, twice.**

1. **Identification, not counting.** Verified at source: Shor's algorithm solves an
   *identification / period-finding* problem — find the order `r`, find `H`.
   `Λ_max` is a **count** of configurations sharing a syndrome. R29's
   no-complexity-floor result already covers this quantifier gap; this is a third
   instance of it.
2. **There is nothing to query, and nothing to estimate.** The speedup is phase
   estimation on an explicitly constructed unitary, extracting a **period** from
   eigenvalues. Our period is `D` and it is **known**. The unknown is a cardinality,
   which no eigenvalue carries.

**Shor's `U_a` vs our `twistPoly`/`comp(X^u)`: same group action, weak content.**
`U_a : |k⟩ ↦ |ak mod N⟩` is multiplication by `a` on `ℤ/N`; `σ_u(x_r) = x_{ur}` is
multiplication by `u` on the row index. Under Fourier duality these are dual forms
of the **same** `(ℤ/n)^×` action. `[CONTENT, weak]` — a shared group action is not
a shared theorem, and R15 already extracts everything this action gives (`q/2`
coprime rows; §R35.2 re-derives the same 2048).

**Can `StoneVonNeumann` supply `FibreTransitive`? No — the type mismatch is
exponential.**

```text
   IsWeylPair.finrank_eq_of_irred :  dim V = n = 2^20 = 1,048,576
   the configuration space       :  C(n, m̄),  log₂ = 1,048,519.5
                                     i.e. dimension 2^1,048,519.5
```

> **`[KILLED]` The Weyl representation's DIMENSION is (to within 0.006%) the
> LOGARITHM of the configuration space's dimension.** Stone–von Neumann gives
> uniqueness of an `n`-dimensional irrep; `FibreTransitive` needs an orbit statement
> in a `2^n`-dimensional space. This is a **new and sharper** reason than R21.2's
> (which was that both group readings degenerate); the two compose, and the
> quantum framing does not revive the route.

---

### R35.5 What this round changed

```text
   ADDED  [EXACT]   T*T = I + σ = 2·P_even; fold singular values √2 and 0, each ×n/2
   ADDED  [EXACT]   the honest name for BREAK 1b is COLLISION DEGENERACY = gcd(r,n)
   ADDED  [EXACT]   row stratification: 2048 clean rows, Σv₂(r) = q−1 = 4095, one worst row
   ADDED  [SPEC]    gcd(r,n)=1 ⟹ rowEnergy = 2t  (one-line generalisation of rowEnergy_one)
   ADDED  [QUESTION] hsize's rows vs hmult's rows coincide on the 2048 coprime rows —
                     asked of the formalizer, NOT claimed
   ADDED  [EXACT]   our band ⊆ complement of the HSP measurement support; R ∩ H^⊥ = ∅
                     IS R33's admissibility criterion
   ADDED  [EXACT]   blockSum_eq_zero = the HSP measurement statement — a FIFTH name
   ADDED  [TABLE]   nine transitions assembled; rows 1–8 are ONE boundary
   KILLED           Schrödinger evolution (T not unitary; β already real; no ∂_t on 21 points)
   KILLED           "self-adjoint fold" — not well-typed (T changes the space)
   KILLED           rowEnergy = kinetic energy (unweighted = mass, not |k|²-weighted)
   KILLED           d0 = 2^13 inside the Page range (worth −0.49 bits: anti-evidence)
   KILLED           HSP says anything about harith — the HSP PROMISE IS harith
   KILLED           quantum-easy ⟹ classical shadow (identification vs counting; no oracle)
   KILLED           SvN ⟹ FibreTransitive (2^20 vs 2^1048519.5 — exponential type mismatch)
```

**The round's shape, stated plainly.** Four physics/CS seeds, four exact
statements, and **three of the four exact statements are obituaries.** That is the
correct outcome for a mature dictionary: the seeds now land hard enough to produce
theorems, and the theorems say the seeds do not transfer. The single forward step
came from a place nobody pointed at — `gcd(r,n)` on the band — and it is a
question for the formalizer, not a result.

### R35.6 ADDENDUM A — stabilizer codes: the identification is exact, and it does not reach `harith`

**The exact contact, verified.** Let `X, Z` be the qudit shift/clock on `ℂ^n`
(`Commutant`'s `IsWeylPair` with `ζ` primitive of order `n`). Then

```text
     X^B Z^D = ζ^{BD} Z^D X^B ,     and    B·D = 128 · 8192 = 1,048,576 = n
  ⟹ ζ^{BD} = ζ^n = 1                ⟹   S := ⟨X^B, Z^D⟩ is ABELIAN — exactly
                                          because of the chain condition B·D = n
     ord(X^B) = n/B = D ,  ord(Z^D) = n/D = B ,  |S| = B·D = n = √(n²)
```

> **`[EXACT]` `S` is LAGRANGIAN** (maximal isotropic) in the phase-free Pauli group
> of order `n² = 2^40`, so the code is `[[1,0]]_n`: dimension `n^0 = 1`, a
> **stabilizer state**. Its `X^B`-eigenvalue-`1` joint eigenvectors are the `B = 128`
> **combs** `Σ_{i<D} |s + iB⟩`, `s < B` — which are exactly `Commutant.prog m E s`,
> our blocks. The identification the formalizer is machine-checking (task #67) is
> correct and it is a genuine `[CONTENT]` item.

**Does it give `harith` a code-theoretic restatement? No — and the reason is that
the proposed object is empty.** For Lagrangian `S`, `N(S) = S`, hence `k = 0` and

> **`[KILLED]` the number of logical operators is EXACTLY ZERO.** "harith = no
> exotic logical operators" is therefore *vacuously true* — a fact about the Pauli
> group, saying nothing whatsoever about `Λ_max`. It is not a restatement of
> `harith`; it is a true statement about a different, empty object.

**And the arithmetic kills it a second time, independently of the vacuity.**

```text
     quantity to bound (anchored ceiling)  =  2^123.171
     ENTIRE phase-free Pauli group          =  n²  =  2^40
                                                 ————
     the group is 83.17 BITS TOO SMALL to host the answer
```

Even if `N(S)/S` were non-trivial it could not index `Λ_max`: no subquotient of a
`2^40`-element group can enumerate `2^123` codewords. The same mismatch as R35.4's
Stone–von Neumann kill, now at a second joint. And the error groups diverge the
same way: our errors are signed indicator vectors `{−1,0,1}^{μ_n}`, of which there
are `3^{2^20}` (`log₂ = 1,661,954`), against the Pauli group's `log₂ = 40`.

**Does the syndrome/measurement picture say anything exact about `pairSep`?
Structurally yes, usefully no.** Both syndromes are homomorphisms out of an abelian
error group, and ours *is* additive on the right object — not on subsets (the
Boolean lattice is not a group) but on **signed differences**:
`Syn(M) − Syn(M′) = Syn(A) − Syn(B)` for `(A,B) = (M∖M′, M′∖M)`. So `pairSep`
certificates are "the error is detectable" in stabilizer language. But
undetectable errors are `N(S)∖S`, which is **empty**, so every error is detectable —
again vacuous, and again about a `2^40` group rather than a `3^{2^20}` one.

> **VERDICT: `[CONTENT]` at the level of the crystal state (the identification is
> exact and worth formalizing); `[KILLED]` at the reasoning layer.** Two
> independent reasons — vacuity (`k = 0`) and 83 bits of size deficit. **This does
> not undercut task #67**: the theorem being machine-checked is true and is the
> right foundation; it simply does not climb to `harith`.

---

### R35.7 ADDENDUM B — the order-parameter column: everything here is MODEL B

**The exact hook is right.** Hohenberg–Halperin: Model A = non-conserved order
parameter, relaxational `∂_tφ = −Γ δF/δφ`; Model B = conserved, diffusive
`∂_tφ = ∇²(δF/δφ)`; **Kawasaki exchange dynamics is the lattice realization of
Model B.** R34 established block moves are Kawasaki at block granularity
(`BlockMoveDefined`: one block out AND one block in). Hence:

> **`[EXACT]` Our order parameter is CONSERVED and the dynamics is Model B.** The
> conserved quantities are `|M| = m̄` **and the block count** `j_M` — a block move
> `M ↦ (M∖𝔟_i) ∪ 𝔟_j` preserves both by construction. Since the condensate
> fraction is `j_M/(j/D)`, **the order parameter itself is conserved by the entire
> crystalline dynamics**, and changing it requires leaving the block-move groupoid,
> i.e. a sporadic excitation of energy `E = q`. Model B plus a hard gap.

**One correction to the hook, stated because it matters.** "The conservation law is
exactly `χ(coset) = 0` / the band condition" **conflates two different things**:

* the **conservation** of `j_M` is definitional — Kawasaki exchange moves one block
  out and one in;
* `χ(coset) = 0` is what makes those exchanges **syndrome-neutral** — it is the
  invariance of the observable, not the conserved charge.

And **Noether does not bridge them**: Noether's theorem converts a *continuous*
symmetry into a conserved current, and our symmetry group is finite (`S_B`). Two
facts, one of them definitional; identifying them would be the round's easiest
error and is declined.

**The table, with the two new columns.**

| # | transition | order parameter | conserved? | model | home |
|---|---|---|---|---|---|
| 1–8 | **crystal / gas** (one boundary) | condensate fraction `⌊j/d0⌋/(j/d0)` | **yes** (block count) | **B** | `CRYSTAL.FRACTION.NEVER.INTEGRAL`, `BOLTZMANN…`, `FRENKEL…` |
| 9 | Page / wormhole dominance | replica overlap at order `k` | — (no dynamics defined) | — | R9.6/R11.5/R14.7 |
| — | Schwarzschild | *(not a transition — a point)* | — | — | `E = q·log₂p = 2^20 = n` |

**Cosmological / vacuum transitions and the gravitational-wave background —
`[KILLED]`, and not merely tagged.** A cosmological first-order transition's
observable is a stochastic GW spectrum set by the bubble-wall velocity `v_w` and
the inverse duration `β/H`. **Both are RATES, and a rate needs a time axis.**
R35.1 established there is no time axis: the fold tower is 21 points with no
continuum limit, and the one available parameter is already spent as a real
`β = log p`. **Same fact kills the GW seed and the Schrödinger seed** — not a
vocabulary judgement, an arithmetic one.

---

### R35.8 ADDENDUM C — the fresh census RESOLVES the banked Frenkel puzzle, and corrects two quantifiers

**The headline: the Frenkel-line location is R13's `A < 1`, exactly — and
"`q = t−1`" is FALSIFIED by a cell already in the corpus.**

`FRENKEL.KNEE.JOIN.NOT.RATIO` carried an explicit OPEN PUZZLE: *why does `q = t−1`
collapse the sporadics completely at `(n=32, t=8)` but not at all at `(n=64, t=4)`?*
The new laptop capture supplies the annealed counts, and the answer is immediate:

```text
     cell        p      A = annealed_disj      sporadic_frac
     v5_q7_t8    97     0.0957                 0.0     ← q = t−1, COLLAPSE
     v5_q7_t8   193     0.00078                0.0
     v6_q3_t4   193     4.31e+04               ~0.99   ← q = t−1, NO COLLAPSE
     v5_q8_t16   —      7.7e-08                0.0     (crystal-only)
     v5_q15_t16  —      3.1e-26                0.0     (crystal-only)
     v5_q5_t8   193     28.89                  0.889
     v5_q3_t4   193     102.4                  0.533
     …
```

> **`[MEASURED]` 20/20 agreement across every cell with both numbers reported:
> `sporadic_frac = 0` ⟺ `A < 1`. Zero disagreements.** And the threshold is
> cleanly bracketed: the largest `A` among the collapsed cells is `0.0957`, the
> smallest among the uncollapsed is `28.89` — **a factor of 302 (8.2 bits) with no
> cell inside the gap.**
>
> **`q = t−1` is NOT the location.** `v5_q7_t8` and `v6_q3_t4` both have `q = t−1`
> and give *opposite* outcomes. `A < 1` separates them; `q = t−1` does not. The
> OPEN PUZZLE is resolved, and the resolution is that there was never a `q`-vs-`t`
> criterion — R13's collapse criterion was already the answer, unrecognised because
> the annealed numbers and the fractions had never been tabulated side by side.

This is R13's **third** independent confirmation and its first as an exhaustive
*predictor of exact zero* rather than a fit.

**Quantifier correction 1 — "the crystal wins the argmax".** The honest quantifier
is *not* simply `q ≥ 3`. The sporadic-argmax cells are:

```text
     v5_q2_t4  p=97    q=2   N_sp=62   ties=64     genuine
     v6_q2_t4  p=193   q=2   N_sp=800  ties=64     genuine  ← largest ratio, 2.133
     v6_q2_t4  p=257   q=2   N_sp=310              genuine
     v5_q4_t8  p=97    q=4   N_sp=2    ties=209    ← a 209-WAY NEAR-TIE, and q = 4
```

> **The honest statement: block-confined argmax holds in every exhaustive cell with
> `q ≥ 3`, EXCEPT `v5_q4_t8` at `p = 97`, where the argmax is a 209-way tie won by
> a 2-pair sporadic fibre.** Stating it as "all `q ≥ 3` cells are block-confined"
> would be the fourth instance of the program's typical-vs-worst error; the tie is
> not a counterexample to the *phenomenon* but it is one to the *sentence*.

**Quantifier correction 2 — the record ratio is inside slack, and the slack is the
prize's own.** `v6_q2_t4 p=193`: `Λ_max = 32` vs predicted `C(15,1) = 15`,
ratio `2.133 = 2^1.09`, against the `2^4.83 = 28.4×` allowance — **3.74 bits of
headroom**, and R12's check is now **26/26**. Worth noting explicitly: the slack
being consumed is the *latent heat* of R35.3's table (the 4.829-bit sliver). The
largest excursion ever measured uses 22.5% of it.

**What did NOT change.** The `q ≤ 2` regime is exactly R20.4's self-correction
regime, where R15's multiplicity law degenerates; nothing in this capture touches
the prize point, and nothing touches `harith`.

---

## R36 (task #68) — the dyadic-row requirement is REAL: `v₂` is a Galois invariant, and the re-basing was worth at most 6 bits against a 9.494-bit wall (2026-07-29)

*The question I flagged in R35 as "the cheapest item on the board" is settled, and
the answer is **no, decisively — twice over.** The re-basing is impossible in
principle, and it would not have closed anything if it were possible. **What comes
out instead is a free strict improvement to the Lean statement (4096 rows → 13) and
one more instance of failure mode 12.***

### R36.0 The verdict in four lines

```text
  (A) v₂(r) is a GALOIS INVARIANT       ⟹ coprime rows CANNOT reach dyadic rows
  (B) rowEnergy depends on r ONLY via   ⟹ no representative of an orbit is cheaper
      gcd(r,n) = 2^{v₂(r)} — the SAME      than any other; the 2048 coprime rows are
      orbit invariant                       all exactly row 1, and no better
  (C) mode-12 arithmetic                ⟹ the re-basing was worth ≤ 6.000 bits
                                            against a 9.494-bit wall at orbit 0
  (D) what IS free                      ⟹ hsize/hmult restrict from 4096 rows to 13
```

---

### R36.1 The dependency chain, with file:line

```text
  Rigidity15.orbit_rigid_of_mult_of_norm_lt        :282   hmult + hsize, ∀ r ∈ [1,q]
        │  proof body: refine cyclotomic_dvd_twistPoly_of_band hq (fun r hr1 hrq => …)
        ▼
  Rigidity15.cyclotomic_dvd_twistPoly_of_band      :213   ← THE ONLY CONSUMER of hsize
        │  obtain ⟨r, u, hr1, hrq, hu, rfl⟩ := exists_band_odd_factor hq hm hnd
        │  rw [← twistPoly_twistPoly]; exact dvd_twistPoly_of_dvd hu (hband r hr1 hrq)
        ▼
  Rigidity15.exists_band_odd_factor                :154   ← THE DECIDING LINE
        │  obtain ⟨k, w, hw, hm'⟩ := Nat.exists_eq_two_pow_mul_odd hm
        │  refine ⟨2 ^ k, w, …⟩                    :162   r := 2^k,  A PURE POWER OF TWO
        ▼
  Rigidity15.dyadic_rows_of_orbit_rigid            :318   consumes horb at m = 2^l, l < L
        ▼
  Rigidity15.block_of_orbit_rigid / isBlockUnion…  :341/:352  → Crystal → Anchored → prize
```

**The answer is already visible at `:162`.** `exists_band_odd_factor` does not
return *some* band row — it returns **`r = 2^k` with `k = v₂(m)`**, the 2-part of
`m`, and `u = w` the odd part. The transport lemma `dvd_twistPoly_of_dvd` (`:203`)
only moves divisibility along **odd** twists. So:

> **The rows `hsize` is actually consumed at are EXACTLY the dyadic rows
> `r = 2^0, …, 2^{⌊log₂q⌋}`.** All 4083 non-dyadic band rows are hypothesised and
> never used.

---

### R36.2 (A) — the dyadic row is FORCED, and the reason is a one-line invariant

**Row-by-row, at the rows that matter.** `dyadic_rows_of_orbit_rigid` calls
`horb (2^l)` for `l < L`. To obtain `cyclotomic ∣ twistPoly f (2^l)` from
`cyclotomic_dvd_twistPoly_of_band` one must write `2^l = r·u` with `u` **odd** and
`1 ≤ r ≤ q`. The divisors of `2^l` are powers of two, so `u` odd forces `u = 1`,
hence **`r = 2^l`**. Verified exhaustively for `l = 0..12`: exactly one admissible
factorisation each.

**And the general statement, which is the real kill.** `σ_u` acts on row indices by
`r ↦ u·r` with `u` **odd** — `Rigidity15.not_dvd_d0_of_band_odd`'s own docstring
(`:166`) says it: *"an odd unit preserves the 2-adic valuation."* Therefore:

> **`[THM]` The Galois orbits of the nonzero row indices are EXACTLY the
> `v₂`-level sets.** (Verified exhaustively at `n = 128`.) `σ_u` transports
> information **within** a level set and **never between** level sets. The
> conclusion `horb` is needed on `{m : d0(q) ∤ m} = {m : v₂(m) ≤ ⌊log₂q⌋}` — the
> union of **13 orbits**, `v₂ = 0,…,12` — so `hsize` needs a representative of
> **each** of the 13.
>
> **The 2048 coprime rows all lie in orbit `0`.** No sequence of Galois twists
> reaches orbit `12` from them. **The re-basing is not hard; it is impossible.**

This is R15.2 (`band_orbit_iff`, `:181`) read as an obstruction rather than as a
gift: the same exactness that makes the orbit identity clean is what forbids the
transfer.

---

### R36.3 (B) — and there is no cheap representative either

The coordinator's sub-question — *does the raising to `2^k` lose or preserve the
size information?* — has a sharper answer than either alternative.

`rowEnergy n r A B` counts collisions under `a ↦ r·a mod n`, which is
`gcd(r,n)`-to-one, and `gcd(r,2^{v+1}) = 2^{v₂(r)}`. So

> **`[EXACT]` `rowEnergy`'s worst-case bound `gcd(r,n)·2t` is CONSTANT on each
> Galois orbit — it depends on `r` only through the orbit invariant `v₂(r)`.**

So even if one could choose freely among the representatives of orbit `k`, they all
cost the same `2^k`. **`v₂` is simultaneously the Galois orbit invariant and the
collision-degeneracy exponent — the very quantity that indexes BREAK 1b's loss is
the quantity Galois cannot change.** That is the round's one-sentence finding.

**On the raising itself: it is information-neutral, exactly.** With
`sepRes(twistPoly f 2^k) = |sepRes(n/2^k, f)|^{2^k}`, the requirement at row `2^k`
becomes `|N_{n/2^k}(f)| < p^{q/(2·2^k)}` over `φ(n)/2^k` conjugates. **Both the
budget exponent and the conjugate count divide by `2^k`, so the required geometric
mean is `GM < 2` at every dyadic row, identically.** The raising loses nothing.
What degrades is the *estimate*, not the *requirement* — and it degrades by exactly
`k/2` bits.

---

### R36.4 (C) — the mode-12 check, which the question fails on its own

Required, all rows (`hsize` is `|sepRes| < p^{q/2}` over `φ(n)` conjugates):

```text
    log₂GM  <  q·log₂p / (2·φ(n))  =  4096·256 / 1,048,576  =  1.0000  exactly
```

*(And note what that is: `q·log₂p = 2^20 = n` and `2φ(n) = n`. **The required
exponent is `1` because of the arithmetic Schwarzschild identity** — R35.3's "point"
turning up inside R15's budget.)*

Achievable (Parseval + AM-GM, `NormBound.natAbs_rowNorm_sq_le_of_energy`):
`log₂GM ≤ 1 + ½log₂t + k/2`.

| orbit `k` | `gcd(r,n)` | # band rows | achievable @ worst `t` | **deficit** |
|---|---|---|---|---|
| 0 | 1 | **2048** | 10.4943 | **9.4943** |
| 1 | 2 | 1024 | 10.9943 | 9.9943 |
| 2 | 4 | 512 | 11.4943 | 10.4943 |
| … | … | … | … | … |
| 11 | 2048 | 1 | 15.9943 | 14.9943 |
| 12 | 4096 | **1** | 16.4943 | **15.4943** |

**Quantifiers, stated.** `t` is the **worst-case** per-side support,
`t = min(m̄, n−m̄) = 520,192`; the **dominant/typical** `t* = 262,128` gives the
`10.000` column instead. Both banked numbers are reproduced exactly — `10.494`
(R22.1, worst) and `10.000` (R16, typical) — which validates the formula against
the corpus rather than against itself.

> **THE ANSWER TO "does the exact `rowEnergy = 2t` buy real bits?" — NO, it buys
> ZERO.** Row 1 *is* a coprime row, so orbit 0 is already where the `rowEnergy = 2t`
> equality holds. The `6.000` bits are what the **dyadic tail costs**, not what the
> coprime rows **buy**.
>
> **And the re-basing could not have closed the gap even if (A) were false.** It
> would remove `6.000` bits of a `15.494`-bit gap and leave **`9.4943` bits
> standing** — at orbit 0, where every coprime row already sits. **Failure mode 12,
> fourth instance: the question was worth at most 6 bits against a wall of 9.494.**
> Nowhere near 0.42-bit territory; not even the same order.

---

### R36.5 (D) — what IS free: a strictly stronger theorem, for zero mathematics

The chain never uses the 4083 non-dyadic rows, and `exists_band_odd_factor` already
hands back `r = 2^k`. So the hypotheses can be weakened outright.

**SPEC FOR THE FORMALIZER (task #68 deliverable, dispatch after #67).**

```lean
-- Rigidity15.lean, replacing the ∀ r ∈ [1,q] quantifiers.  q > 0 throughout;
-- L := Nat.log 2 q, so the dyadic band rows are 2^l for l ≤ L (13 rows at q = 4096).

theorem orbit_rigid_of_mult_of_norm_lt' {p v q : ℕ} {f : Polynomial ℤ} (hq : 0 < q)
    (hmult' : ∀ l ≤ Nat.log 2 q,
      (p : ℤ) ^ (q / 2) ∣ sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ l)))
    (hsize' : ∀ l ≤ Nat.log 2 q,
      |sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ l))| < (p : ℤ) ^ (q / 2))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m
```

*Proof obligation, and it is small.* Refactor `cyclotomic_dvd_twistPoly_of_band`
(`:213`) to expose the 2-part: `exists_band_odd_factor` (`:154`) already produces
`⟨2^k, w, …⟩` with `k ≤ Nat.log 2 q` (`hkL`, `:157`), so the only work is to thread
`hkL` out of that lemma instead of discarding it into `2^k ≤ q`. Suggested shape:

```lean
theorem exists_dyadic_odd_factor {q m : ℕ} (hq : 0 < q) (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    ∃ k u : ℕ, k ≤ Nat.log 2 q ∧ Odd u ∧ m = 2 ^ k * u     -- :156-162 verbatim, hkL kept
```
then `cyclotomic_dvd_twistPoly_of_band'` consumes `hband'` at dyadic rows only.
`exists_band_odd_factor` is retained (it is `band_orbit_iff`'s forward half, `:181`).

**Also free, and independently worth having** (from R35, and now with its scope
corrected): `rowEnergy_coprime : Nat.Coprime r n → rowEnergy n r A B = 2 * t`,
a one-line generalisation of `NormBound.rowEnergy_one` — `a ↦ ra` is a bijection of
`ℤ/n`, so `rA` and `rB` remain disjoint `t`-sets. **Its value is now known to be
expository, not quantitative**: it makes visible that all 2048 orbit-0 rows are row
1, which is exactly why they buy nothing.

**What this changes and what it does not.**

```text
   CHANGES   hsize / hmult quantify over 13 rows, not 4096 (8.3 bits of quantifier);
             the statement is strictly weaker, hence the theorem strictly stronger;
             and BREAK 1b becomes visibly a statement about 13 numbers, not 4096.
   DOES NOT  move a single bit.  The wall is 9.4943 bits at orbit 0 and
             15.4943 at orbit 12, before and after.
```

---

### R36.6 The ledger entries this round touches

* **Mode 12 (tight-estimate wall)** gains its fourth instance, and the cleanest one:
  *a proposed repair whose maximum value (6.000 bits) was below the wall it
  addressed (9.494 bits) before any of it was attempted.* **The diagnostic to
  extract: price the repair against the wall BEFORE tracing the dependency.** I
  traced first and priced second; the price alone would have settled it in one line.
* **R35's flagged question is CLOSED, negatively**, on two independent grounds
  (impossible, and worthless if possible).
* **R15.2's exactness is re-read as an obstruction.** `band_orbit_iff` says the
  band's Galois orbit is exactly `{m : d0 ∤ m}`; the same statement says the 13
  orbits are *separate*, and that separation is what BREAK 1b lives in.

**One honest note on scope.** This kills the re-basing *within R15's mechanism*,
whose only transport is the Galois action. A different mechanism — one that relates
`|N_{n/2^k}(f)|` to `|N_n(f)|` by something other than equivariance — is not
excluded by this round; R16.2 already measured that relative norms *strictly lose*,
so I do not expect one, but the quantifier is "no Galois-transport route", not
"no route".

---

## R37 (task #72) — the per-row multiplicity buys **+0.5000 bits**, not zero: my own R36 diagnostic mis-fired, and the sign question's premise is backwards (2026-07-29)

*Short round, but **not** the expected negative close. The repair is real, small, and
capped; the wall moves from `15.4943` to `14.9943` and the binding row from `l = 12`
to `l = 11`. **And I got the pre-trace price wrong** — the diagnostic's verdict was
right, my execution of it was not. The refined rule is at R37.5.*

### R37.0 The four answers

```text
  Q1  per-row K_l instead of one uniform K?     0.0000 bits — a conjunction is
                                                 governed by its worst term; max = max
  Q2  per-row multiplicity M_l?                +0.5000 bits at the prize,
                                                 capped at 1.0000 bit at ANY q
  Q3  is M_12 ≈ 0 (budget vanishes on top)?     NO — BACKWARDS. M(12) = q = 4096,
                                                 the LARGEST of the 13, twice q/2
  Q4  does the top row contain the whole wall?  NO, twice: the binding row is 11
                                                 after the correction; and the audit
                                                 was ALREADY a one-number statement
```

### R37.1 The price, first — and it was wrong

Per my own R36 diagnostic I priced before tracing. `Multiplicity15`'s docstring says
the naive per-row count `M_l ≈ q/2^{l+1}` is an undercount by exactly `2^l`, and that
*"R15.3's uniform `≥ q/2` for every `m` in the orbit is still right"*. **I read that
prose as "`M_true(l) = q/2` uniformly, so the repair is worth at most 0 bits."**

The formula the prose summarises is

```text
     M(l) = 2^l · #{odd u : 2^l·u ≤ q} = 2^l · ⌈ q / 2^{l+1} ⌉
```

and **the ceiling is the whole story.** For `l ≤ 11`, `2^{l+1} | q` and `M(l) = q/2`
exactly. At `l = 12 = ⌊log₂q⌋`, `⌈4096/8192⌉ = ⌈0.5⌉ = 1`, **not** `0.5`, so

> **`[EXACT]` `M(12) = 2^12 · 1 = 4096 = q` — TWICE the uniform bound.**

Verified against the mechanism, not just the formula: `N(x_{2^l}) = ∏_{i<2^v} f(γ^{2^l(2i+1)})`;
the exponents `2^l(2i+1) mod 2^{v+1}` take `2^{v−l}` distinct values, each `2^l` times;
of the `2^{v−l}` values at level `l = 12` exactly **one** (`4096`) lies in the band,
and it is hit `4096` times. Every occurrence is a separate factor lying in `(p)`.

### R37.2 The ledger, exactly (root-units: `log₂GM = ½log₂K`)

Budget `M_l·log₂p/φ(n)`; cost `1 + l/2 + ½log₂t`. **Quantifier: `t` is the
worst-case per-side support `min(m̄, n−m̄) = 520,192`** (the typical `t* = 262,128`
column shifts everything by `−0.4943`).

| `l` | `M(l)` | budget | cost | deficit **A** (uniform `q/2`) | deficit **B** (per-row) |
|---|---|---|---|---|---|
| 0 | 2048 | 1.0000 | 10.4943 | 9.4943 | 9.4943 |
| … | 2048 | 1.0000 | … | … | … |
| **11** | 2048 | 1.0000 | 15.9943 | 14.9943 | **14.9943 ← binds** |
| **12** | **4096** | **2.0000** | 16.4943 | **15.4943 ← binds** | 14.4943 |

> **`[EXACT]` The repair buys `15.4943 − 14.9943 = +0.5000` bits and moves the
> binding row from `l = 12` to `l = 11`.**

**And it is capped, provably.** `M(l)/(q/2) = ⌈x⌉/x` with `x = q/2^{l+1}`; since
`l ≤ ⌊log₂q⌋` forces `x ≥ ½`, and `⌈x⌉/x ≤ 2` on `[½,∞)` with equality only at
`x = ½`:

> **`[THM]` The per-row multiplicity can gain AT MOST 1.0000 bit, at any `q`** —
> attained iff `q` is an exact power of two, at the top dyadic level. Sweep:
> `q = 4097` → `+0.9996`; `q = 4096` → `+0.5000`; `q = 4095` → `+0.0004`;
> `q = 3000` → `+0.4493`; `q = 1000` → `+0.0342`.

**Mode 12 stands, with corrected numbers**: `+0.5000` bits (ceiling `1.0000`) against
a wall of **`14.9943`**. The verdict my diagnostic was reaching for is unchanged; the
number it reached for was off by half a bit.

**Cross-validated against the corpus, not against itself**: the formula reproduces
`10.4943` (R22.1, worst `t`), `9.4943` and `15.4943` (R36), and `10.0000`
(R16, typical `t*`) — all four to `< 5·10⁻⁴`.

### R37.3 Q1 and Q3/Q4, settled

**Per-row `K_l` alone buys exactly zero.** A uniform `K` must satisfy
`K ≥ 2·max_l E_l`, so every row is priced at the worst; per-row `K_l` prices each
row separately, but the audit is a **conjunction** over `l`, so it fires iff every
row fires iff the worst row fires. `max = max`. **The `12`-bits-per-root pressure at
row 12 is real, but relaxing `K` row-wise does not touch it** — only the *budget*
side (Q2) moves.

**Q3's premise is backwards.** `M_naive(12) = 1`, not `0` — the row itself always
qualifies, since `2^12·1 = 4096 ≤ q`. And after the wrap-around, `M(12) = 4096` is
the **largest** multiplicity of any dyadic row. **The budget does not vanish at the
top row; it doubles there.**

**Q4: no one-row sharpening of the hoped-for kind — but the audit is already a
one-number statement.** `hfire` quantifies a single `K`, so the 13 energies enter
only through their maximum:

```text
   dyadic_energy_audit_implies_orbit_rigid   ⟺   max_{l ≤ 12} rowEnergy(f, 2^l)  <  2.0000
```

*Reality check that this is a wall and not a target:* any nonzero move has
`rowEnergy ≥ 2t ≥ 2(q+1) = 8194`. **At the prize the audit is not merely
undischarged — it is false, by `12.0004` bits in `K`-units** (`6.0002` root-units,
the `l = 0` deficit at the minimum support `t = q+1`). Consistent with R16.4's
measurement that `hsize` is false for generic pairs.

### R37.4 Spec for the formalizer (small, and it is a genuine 0.5-bit tightening)

`Multiplicity15.orbit_rigid_of_norm_lt_split` already carries an **abstract** `M`
precisely so a caller can pass a better bound. It should be instantiated at

```lean
-- M l = 2^l * ⌈q / 2^(l+1)⌉,  in ℕ:
def dyadicMult (q l : ℕ) : ℕ := 2 ^ l * ((q + 2 ^ (l + 1) - 1) / 2 ^ (l + 1))

-- dyadicMult q l = q / 2   whenever 2^(l+1) ∣ q
-- dyadicMult q (Nat.log 2 q) = q   whenever q is an exact power of two
```

not at the uniform `q / 2`. The justification is exactly the wrap-around count
`Multiplicity15`'s docstring flags as *"mechanical … not formalized here"*: the
fibres of `i ↦ 2^l(2i+1) mod 2^{v+1}` all have size `2^l`. **That is the one
unformalized step, and it is now worth 0.5 bits rather than nothing** — which is a
better reason to do it than "tidiness".

### R37.5 The diagnostic, refined — and an amendment, not a retraction

**R36's rule was right and my execution of it was wrong.** "Price the repair against
the wall before tracing" gave the correct *verdict* (≤ 1 bit against ~15 bits) but the
wrong *number* (0 instead of +0.5), because I priced from the docstring's **prose**
rather than from the **formula** the prose summarises. Sharpened:

> **Price from the formula, not from the sentence that summarises the formula — and
> when the formula has a ceiling or a floor in it, evaluate it at the endpoint.**
> Every bit of this round's content lived in `⌈0.5⌉ = 1`.

This is the same species as R22.1's error (quoting a typical parameter where the
theorem needs the worst) and R11's (estimating the gas instead of grepping for the
witness): **a summary consulted in place of the thing it summarises.**

**Amendment to R36 (`DYADIC.ROWS.FORCED.V2.IS.GALOIS.INVARIANT`), not a retraction.**
R36's `15.4943 bits at orbit 12` is correct **for the hypothesis as stated in Lean**
(uniform `p^{q/2}`), which is what it was measuring. With the best count available to
the mechanism, the wall is **`14.9943` bits at orbit 11**. R36's two conclusions are
untouched: `v₂` is still a Galois invariant, and the coprime re-basing is still both
impossible and worth ≤ 6 bits against a wall that remains ≥ 14.99.

---

## R37-AMENDMENT — the band count as a theorem falsified R37's formula off the prize (2026-07-29, filed by orchestrator from the #75 formalization)

Formalizing `card_band_dyadic_values` (commit `b6ab429`) falsified R37's
per-row formula in general: the second factor is the number of **odd** `u`
with `2^l·u ≤ q`, which is `⌈⌊q/2^l⌋/2⌉`, **not** `⌈q/2^{l+1}⌉`. Smallest
counterexample `q = 5, l = 1` (formula says 2 admissible odd rows, truth is
1); 419 disagreements for `q < 200`. The two agree exactly when `2^l ∣ q`
(`dyadicMult_eq_ceil_of_dvd`) — which holds at every row of the prize band
`q = 4096`, so **every number R37 banked stands where R37 used it**: the
+1 bit at `l = 12`, the +0.5000-bit wall move, 14.9943 at orbit 11.
`dyadicMult` is redefined to the honest count in `Multiplicity15.lean` and
its arithmetic re-proved.

Diagnostic, third species in the family: R37's own rule was "price from the
formula, not the prose" — and its formula was itself a hand count that a
theorem falsified. The ladder is now explicit: **prose < formula < theorem;
price from the highest rung available, and when a count gates Lean work,
prove the count first** (which is exactly why #74/#75 refused to thread an
unproved count, and why the error was caught at zero cost to the spine).

Bonus from the threading: `orbit_rigid_of_norm_lt_dyadic` DROPS the old
side condition `2^k(2·M k − 1) ≤ q` (it *was* the undercount), and the
per-row audit discharges `hmult` from the band collision instead of assuming
it — one fewer named hypothesis than `orbit_rigid_of_mult_of_norm_lt`.
Unchanged, both fences: at the prize the audit overshoots by 12.0004 bits in
`K`-units against a refinement capped at 1 bit; still the honest wall, not a
path through it.

---

## R38 (task #77) — orbit 11 attacked: the self-similarity is EXACT and worth EXACTLY ZERO, and the tower's basis is its hardest case (2026-07-29)

*Programme framing, as asked and kept out of the math: this round is part of
establishing that code crystals support the current quantum-physics model, worked
from inside and on the surface of the holographic machine; the computation link via
AIRs is queued as its own round and is **not** developed here. **What follows is the
arithmetic, and it does not bend to the framing.***

*Four angles. The main prize **verifies exactly** — and the verification is what
kills it: the descent preserves the deficit to `10⁻⁹` at all thirteen shells, so it
is a change of coordinates, not a reduction.*

### R38.0 Verdicts

```text
  (a) self-similarity        EXACT — band width is ⌊q/2^l⌋, proved, 0 disagreements
                             for q < 400 — and DEFICIT-INVARIANT, so worth 0.0000 bits
  (a) induction down tower   KILLED, three ways: no contraction (deficit RISES),
                             category change (‖c'‖_∞ ≤ 2^l, not 1), and
                             non-separability (one row = 256 bits > the 56.49 margin)
  (b) exact small-scale      KILLED on a category point — it closes CHAR 0, which
                             Crystal.lean already has at every scale; and the
                             "computable end" is a 2^3328 box
  (c) singleton structure    ALREADY PAID, and can pay only once: exactly one shell
                             can ever gain, and R37 already collected it
  (d) compute                one spec, and it is a FALSIFIER, not a prover
```

### R38.1 (a) The descent, made exact

**The band width, proved rather than hand-waved** (the R37-AMENDMENT's lesson
applied on the way in). The band rows of index divisible by `2^l` are
`{2^l r' : 1 ≤ r' ≤ q/2^l}`, and since `r'` is an integer,

> **`[THM]` `2^l r' ≤ q ⟺ r' ≤ ⌊q/2^l⌋`. The descended band at level
> `n' = n/2^l` is EXACTLY `{1, …, ⌊q/2^l⌋}` — not `q/2^l`, not `⌈q/2^l⌉`.**
> Verified exhaustively for all `q < 400` and all `l ≤ ⌊log₂q⌋`: **0 disagreements.**

At the prize (`2^l ∣ q` throughout) this gives shell `11 → (n', q') = (512, 2)` and
shell `12 → (256, 1)`, confirming the coordinator's guess at the *scale*.

**The descent itself.** With `ξ = ζ^{2^l}` primitive of order `n'`, the level-`n`
row `2^l r'` reads `Σ_{x ∈ ℤ/n'} c'(x)·ξ^{r'x}` where `c'` is the **push-forward** of
`1_A − 1_B`. So the shell-`l` statement of `(n,q)` *is* the shell-`0` statement of
`(n/2^l, ⌊q/2^l⌋)` — **applied to `c'`, with `‖c'‖_∞ ≤ 2^l` and `‖c'‖_1 ≤ 2t`.**

### R38.2 And it is worth exactly zero — the deficit is descent-invariant

| `l` | cost @ `n` | budget @ `n` | deficit | `n'` | `q'` | cost @ `n'` | budget @ `n'` |
|---|---|---|---|---|---|---|---|
| 0 | 10.4943 | 1.0000 | 9.4943 | 1048576 | 4096 | 10.4943 | 1.0000 |
| 1 | 10.9943 | 1.0000 | 9.9943 | 524288 | 2048 | 10.9943 | 1.0000 |
| 10 | 15.4943 | 1.0000 | 14.4943 | 1024 | 4 | 15.4943 | 1.0000 |
| **11** | 15.9943 | 1.0000 | **14.9943** | **512** | **2** | 15.9943 | 1.0000 |
| 12 | 16.4943 | 2.0000 | 14.4943 | 256 | 1 | 16.4943 | 2.0000 |

**Asserted equal to `10⁻⁹` at all thirteen shells**, and the two-line proof:

```text
   cost'   = ½log₂(2·(2^l·2t)) = 1 + l/2 + ½log₂t = cost
   budget' = (M/2^l)·log₂p / φ(n')  and  φ(n') = φ(n)/2^l   ⟹  budget' = budget
```

> **`[THM]` The shell descent preserves both sides of the ledger exactly. It is a
> change of coordinates, not a reduction, and it buys `0.0000` bits.** The `2^l`
> that the raising divides out of the budget is the same `2^l` the push-forward
> multiplies into the coefficients. R36's "information-neutral" now has its
> converse: **neutral in both directions.**

### R38.3 Why it cannot be an induction — three independent reasons

**(i) No contraction: the basis case is the hardest case.** The deficit profile is
`9.4943 + l/2`, **increasing** down the tower — max `14.9943` at `l = 11`, min
`9.4943` at `l = 0`. An induction needs its step easier than its whole; here the
innermost rungs are the *hardest*. **A tower whose basis is its hardest case does
not bottom out.** (Residual wall if every deep shell closed by other means:
`9.4943` bits at `l = 0` — so the whole dyadic apparatus is worth `5.5000` bits,
inside R36's `≤ 6`.)

**(ii) Category change — and the `(512,2)` coincidence is a coincidence of labels.**
Shell 11 descends to `n' = 512, q' = 2`, the same label as the banked task-#57
minimal-deficit instance. **The objects are not the same**: the descended `c'` has
`‖c'‖_∞ ≤ 2^11 = 2048`, a set-pair instance has `‖c‖_∞ = 1`.

> **`[EXACT]` #57 is the `‖c‖_∞ = 1` CORNER of the descended problem, not its basis
> case, and the `l/2 = 5.5` bits between them IS that difference.** Solving #57
> would not discharge shell 11. Recorded before anyone spends the compute.

**(iii) Non-separability, and this is the deepest reason.** The prize's annealed
margin is `−56.49` bits; one band row contributes `log₂p = 256` bits of constraint.

> **`[EXACT]` `256 > 56.49`: dropping even ONE of the 4096 band rows flips the
> annealed count positive.** Every row is load-bearing. Orbit 12 is a single row —
> `0.02441%` of the constraint budget — so it can be at most `0.02441%` of the
> theorem, **and it still cannot be dropped.** No shell is sufficient and no shell
> is dispensable.

### R38.4 (b) Exact small-scale methods close char 0, which was never open

At `q' = 1`, `n' = 256`: `ξ^{x+128} = −ξ^x`, so
`Σ_x c'(x)ξ^x = Σ_{x<128}(c'(x) − c'(x+128))ξ^x`, and those `128 = φ(256)` powers
are a ℤ-basis of `ℤ[ξ]`. Hence **`c'(x) = c'(x+128)` for all `x` — exact, one line**,
and Lam–Leung degenerates to precisely this.

> **`[KILLED]` on a category point: this is CHARACTERISTIC ZERO, which `Crystal.lean`
> already proves at every scale.** The open input is the char-`p` statement, and mod
> `p` those `128` powers are **not** independent — that non-independence *is* the
> problem. The classification transfers nothing.

**And the "computable end" reading is false too.** The candidate boxes are
`(2·2^{11}+1)^{512} = 2^6144` at shell 11 and `(2·2^{12}+1)^{256} = 2^3328` at shell
12. **Small domain, astronomical object.** The shells are small in `n'` and not in
anything that matters.

### R38.5 (c) Singleton-ness has already paid, and can pay only once

`x_{2048}` has `φ(512) = 256` conjugates, exactly one of which is a band row — the
precise content of "no Galois companions". The candidate extra tool, the larger
stabilizer, is `Gal(ℚ(ζ_n)/ℚ(ζ_512))` of order `2048` and index `256` — **which is
the descent, restated.** No new tool; `x_{2048} ∈ ℤ[ζ_512]` is R36's `2^l`-th-power
identity in other words.

**The connection to R37's `M(12) = q` doubling closes the angle.** The doubling
needs `2^l·1 > q/2`, i.e. `2^l > q/2`, i.e. `l > log₂q − 1`:

> **`[THM]` Exactly one shell can ever gain from singleton-ness — `l = ⌊log₂q⌋`,
> and only when `q` is an exact power of two — and R37 already collected it (+1 bit
> at `l = 12`, which is what moved the binding row to 11).** At `l = 11` the count is
> exact (`⌈2/2⌉ = 1`, `M = 2048 = q/2`) and there is nothing to round up. **The
> singleton structure is spent.**

### R38.6 (d) The one computation worth running — and it is a falsifier

Nothing here reduces to a finite check (§R38.4). What *is* finite and decisive is a
**refutation** search on the descended category, which no round has run:

```text
  experiments/r38_descended_falsifier.py   (spec; laptop or builder)

  FOR n' in {16, 32, 64, 128}, q' in {1, 2, 3}, p a prime ≡ 1 mod n' (so μ_{n'} ⊆ F_p),
      K in {1, 2, 4, 8, …} :
    enumerate/lattice-reduce c' ∈ ℤ^{n'} with ‖c'‖_∞ ≤ K and Σc' = 0
    keep those with  Σ_x c'(x)·g^{r x} ≡ 0 (mod p)  for all r ≤ q'
    report: the smallest K at which a NON-(D'-periodic) solution appears, D' = d0(q')
  OUTPUT the curve K*(n', q', p).  Use LLL on the (q'+1)-row constraint lattice;
  brute force only for n' ≤ 20.  Exact integer arithmetic, no floats in the test.

  WHAT IT DECIDES.  K* = 1 for all cells  ⟹  char-p rigidity fails already for set
  pairs at small scale (would refute harith's small-n analogue outright — the
  strongest possible outcome, and the census says expect otherwise).
  1 < K* ≤ 2^l  ⟹  THE DESCENDED STATEMENT AT SHELL l IS FALSE, so the shell
  decomposition is LOSSY as a proof route and not merely estimate-lossy — a real
  kill of the whole radial programme, obtainable at n' = 32.
  K* > 2^l for all reachable cells  ⟹  the descent is sound and the 5.5 bits are
  genuinely estimate-only, which is what R38.2 predicts.
```

**Price it before running** (R36/R37 discipline): the outcome cannot move the wall
— §R38.2 fixes that at `14.9943` regardless. Its value is *diagnostic*: it decides
whether the radial frame is sound-but-useless (R38.2) or actually **false**, and it
is cheap. That is worth running; a bit-gain is not on offer.

### R38.7 What changed

```text
   ADDED  [THM]   descended band width = ⌊q/2^l⌋ exactly (0 disagreements, q < 400)
   ADDED  [THM]   the shell descent is DEFICIT-INVARIANT (asserted to 1e-9, 13 shells)
   ADDED  [EXACT] one band row = 256 bits > the 56.49-bit annealed margin ⟹ every
                  one of the 4096 rows is load-bearing
   ADDED  [EXACT] #57's (512,2) is the ‖c‖_∞ = 1 corner of shell 11, not its basis
   ADDED  [THM]   exactly one shell can ever gain from singleton-ness; R37 took it
   ADDED  [SPEC]  the descended-category falsifier (diagnostic, not a bit-gain)
   KILLED         self-similarity as an INDUCTION (three independent reasons)
   KILLED         exact small-scale classification as a route (char 0 ≠ char p)
   KILLED         "the column's hard end is its computable end" (2^3328)
   KILLED         singleton-ness as an unexploited tool (spent at R37)
```

**The finding, in one sentence.** The radial self-similarity the 13-shell column
suggested is **real and exact**, and that is precisely why it is useless: the same
`2^l` appears on both sides of the ledger, so descending the tower moves the
statement without moving the number — **and the direction of the deficit profile
means the tower has no floor to stand on.**

**One honest scope note.** All of this is about the *estimate* route (Parseval/AM-GM
norms). DEEP's reading stands and is reinforced: *whatever makes `harith` true is
cancellation structure invisible to mass arguments.* R38 shows the radial
decomposition does not make that structure visible either — it commutes with the
mass argument exactly.

### R38.8 Addendum (orchestrator): is orbit 11 a "not-explained case"?

Direct answer to the user's question, assembled from R38's own findings. **No —
and the reason is sharper than "no".** Three readings of "unexplained case",
three verdicts:

1. **Unexplained observation?** No. Nothing measured anywhere in the programme
   is unexplained; orbit 11 is not a data point at all — no experiment has ever
   observed it misbehave. It is the arg-max of an *estimate deficit*.
2. **An isolable hard case?** No — and this is R38's deepest finding. The
   non-separability arithmetic (one band row carries 256 bits of constraint
   against a 56.49-bit annealed margin) means every one of the 4096 rows is
   load-bearing and none is sufficient: there IS no "case" to isolate. Orbit 11
   is not where the difficulty lives; it is where the *estimate's* shortfall
   peaks (14.9943 bits), while the difficulty is inseparably global. Asking
   "what explains orbit 11" is asking "which brick holds up the arch".
3. **True-but-unexplainable at small scale?** No — the hoped-for version
   ("computationally verifiable true, analytically unexplained") died on the
   category point: the descended shell-11 object has ‖c'‖_∞ ≤ 2^11 over 512
   points, a 2^6144 box, small in n' and in nothing that matters. What IS
   decidable at small scale is only the falsifier direction (R38.6), which can
   kill the radial frame but cannot verify harith.

What remains genuinely unexplained is exactly one thing, and it is not a case
but a mechanism: **the cancellation structure that makes harith true (if it is
true), which is invisible to mass arguments at every shell equally.** The
column's flat requirement says this structure, whatever it is, is
shell-independent — one explanation owed, not thirteen.

---

## R39 (task #78) — the AIR link: the nested crystal was already banked, "constraints = band conditions" is FALSE by one blowup factor, and the circularity hazard turns out to be a THEOREM with a 2×-query escape (2026-07-29)

*Stub landed first (interruption discipline); expanded below.*

### R39.0 Verdicts

```text
  seed / pre-registered contact        tag        verdict
  -----------------------------------  ---------  -------------------------------------
  AIR trace = crystal one level down   [EXACT]    ALREADY BANKED 2026-07-22
                                                  (notes/air_spacetime_crystal.md);
                                                  no new credit. One new corollary: at
                                                  rate 1/2 the trace domain IS shell 1
                                                  of the fold tower
  constraints as band conditions       KILLED     different SPECIES of linear condition:
                                                  band = coordinate subspace of modes;
                                                  AIR = kernel of the fold pushforward
                                                  (mode SUMS). Coincide iff blowup = 1
  → at blowup 2 (the prize's rate)     [EXACT]    the constraint sector IS the odd
                                                  sector R35 proved the fold DISCARDS
  AIR as a second (G,R,H) instance     [EXACT]    yes, and it is the SAME SPECIES
                                                  (cyclic 2-power) — so it is worth
                                                  ZERO as a test of §14 B2
  FRI soundness + vicious circularity  [THM]      the hazard is theorem-certified
                                                  (BCHKS Thm 1.9) and ESCAPABLE at
                                                  exactly 2× queries, at every rate
  zkVM / von-Neumann upgrade on R29    KILLED     no diagonal — and the honest finding
                                                  is the opposite of an obstruction:
                                                  the prize is Δ₀, so it CANNOT be
                                                  independent. Proof-length problem
  R38.8 (orchestrator) review          CORRECTION filed at R39.6 — item 2 promotes an
                                                  annealed-accounting fact into a claim
                                                  about where the difficulty lives
```

*(stub verdict table above; body follows)*

### R39.1 What was already banked — and the one new corollary

**Grep before the sweep (standing rule), and it paid.** The AIR↔crystal bridge is not
new work: `notes/air_spacetime_crystal.md` (2026-07-22, five independent sources
verified, plus a §7 self-correction) already establishes, at `[EXACT]`:

```text
   trace domain ⟨g⟩ of order T = a 1-D multiplicative lattice; clock index = exponent of g
   "next row" = x ↦ g·x  = the unit translation          (source-verified)
   w registers            = the motif inside one cell
   uniform transition     = discrete translation invariance (UNBROKEN — so "time crystal"
                            is a MISNOMER; the correct label is TEMPORAL LATTICE)
   boundary/assertion     = surface termination (the two capped faces)
   LDE to order n         = embedding into the code crystal μ_n, index n/T = 1/rate
   ⟹ the STARK stack is TWO NESTED CRYSTALS, ⟨g⟩ ⊂ μ_n at index 1/rate
```

R39 claims **no credit** for any of that. What R39 adds is one corollary the note could
not have seen (it predates the fold-tower column), and it is exact:

> **`[EXACT]` At the prize's rate `1/2` the blowup is `2`, so `T = 2^19` and the trace
> domain is the unique subgroup of that order — which is `μ_{n/2}`, i.e. **shell 1 of the
> fold tower**, and set-theoretically the *image of the fold map* `x ↦ x²` (the squares of
> `μ_n` are its index-2 subgroup). The 20-shell radial tower is therefore the iterated
> decimation of the computation's own clock: shell `l` is the trace domain of a STARK at
> blowup `2^l`.**

Scope, stated: this is a statement about *the prize's parameters*. Deployed blowups are
2–8, which places the trace domain at shell `log₂(blowup)` — still on the tower, just not
always at rung 1. It does **not** say the LDE inverts the fold: the fold pushforward is
2-to-1 on functions and the LDE is low-degree interpolation. Their exact relation is
R39.2's punchline.

### R39.2 "Constraints as band conditions" — KILLED, and exactly one of the STARK's two conditions is a band condition

The pre-registered contact conflated two different algebraic conditions imposed on the
same domain `μ_n`. Separating them is the round's main arithmetic.

**The lemma.** For `H ≤ G` finite abelian and `f : G → F` (with `|H|` invertible),

```text
     Σ_{h∈H} f(h)·ψ(h)^{-1}  =  |H| · Σ_{χ ∈ Ĝ, χ|_H = ψ}  f̂(χ)      for each ψ ∈ Ĥ
  ⟹  f|_H ≡ 0   ⟺   the PUSHFORWARD of f̂ along Ĝ ↠ Ĥ vanishes identically.
```

So "vanishes on the trace subdomain" is `|Ĥ| = T` conditions, **each of which sums
`B = n/T = blowup` Fourier coefficients**. Compare R33's band condition, which *deletes
individual modes* — a coordinate subspace of the character basis. These are different
species of linear condition, and the difference is exactly the blowup:

> **`[THM-shape]` `f|_H ≡ 0` is a band condition in R33's sense (a coordinate subspace of
> the character basis) **iff `B = 1`**, i.e. `T = n`: rate 1, no blowup, no FRI, no proof
> system. For every `B > 1` it is a kernel-of-mode-SUMS condition, not a
> deleted-modes condition.**

Verified by exact linear algebra over `F_ℓ` with `μ_n ≤ F_ℓ^×`
(`experiments/r39_air_band.py`), 11 cells including non-2-power `n`:

| `n` | `T` | blowup | rank(vanish) | rank(pushforward) | same row space | coordinate subspace |
|---|---|---|---|---|---|---|
| 8 | 4 | 2 | 4 | 4 | ✓ | ✗ |
| 12 | 6 | 2 | 6 | 6 | ✓ | ✗ |
| 12 | 4 | 3 | 4 | 4 | ✓ | ✗ |
| 16 | 8 | 2 | 8 | 8 | ✓ | ✗ |
| 16 | 2 | 8 | 2 | 2 | ✓ | ✗ |
| **16** | **16** | **1** | 16 | 16 | ✓ | **✓** |
| 18 | 9 | 2 | 9 | 9 | ✓ | ✗ |
| 20 | 10 | 2 | 10 | 10 | ✓ | ✗ |
| 24 | 8 | 3 | 8 | 8 | ✓ | ✗ |

**And now the clean split, which is the round's sharpest sentence.** The STARK imposes
*two* algebraic conditions on `μ_n`, and exactly one of them is a band condition:

> **`[EXACT]` LOW-DEGREENESS **IS** a band condition — the LDE image is
> `{f : f̂ supported on {0,…,T−1}}`, band `R = {T,…,n−1}`, a coordinate subspace, and this
> is the condition FRI tests. AIR CONSTRAINT SATISFACTION **IS NOT** — it is the kernel of
> the fold pushforward. The pre-registered contact attached the crystal frame to the wrong
> one of the two.**

**Two consequences worth their own lines.**

**(a) At blowup 2 the constraint sector is exactly the sector R35 proved the machine
throws away.** With `n = 2T` the pushforward has two-element fibres `{j, j+T}`, so its
kernel is `{f̂ : f̂(j) = −f̂(j+T)}` — the **anti-symmetric sector**. Verified at
`T = 2,4,8,16`: `dim ker = T` and the antipodal-antisymmetric basis spans it exactly.

> **`[EXACT]` At the prize's rate, AIR constraint satisfaction lives in the ODD sector —
> the half that R35's fold discards (`T*T = 2·P_even`, `ker T =` odd). The machine's
> radial dynamics keeps precisely the sector its constraints do *not* live in.**
> *Fence, stated because it is easy to overclaim:* R35's `T` is the **domain-side**
> pushforward along `x ↦ x²`; ours is the **frequency-side** pushforward along `Ĝ ↠ Ĥ`.
> They are the same operator shape read on dual sides of a self-dual group — Pontryagin-
> conjugate, not literally equal, and no domain-side identity is claimed.

**(b) The last-row exclusion is what decouples "satisfies the AIR" from "band-limited",
and the decoupling is quantitative.** Take the smallest honest case, a uniform *linear*
one-register AIR `f(g·x) = λ·f(x)`:

```text
   imposed on ALL of ⟨g⟩ (cyclic closure):  λ^T = 1 forced;  solution space dim 1;
       solutions are EXACTLY the characters of ⟨g⟩ — the constraint IS a spectral selection
   imposed on ⟨g⟩ minus the last row (the DEPLOYED divisor (X^T−1)/(X−g^{T−1})):
       solution space dim 1 for EVERY λ ∈ F^× (f(0) free, then propagated);
       band-limited only when λ^T = 1
```

Verified at `T = 4, 6, 8, 12` (dim 1 in the closed case exactly on the `T` values with
`λ^T = 1`, dim 0 otherwise; dim 1 in the open case for all `ℓ−1` values of `λ`).

> **`[EXACT]` The fraction of transition rules whose deployed solution is band-limited is
> exactly `T/(p−1)`. At the prize that is `2^19/(p−1) ≈ 2^{−237}`.** The "surface
> termination" that `air_spacetime_crystal.md` §2 identified as the AIR's boundary faces is
> precisely what takes the constraint system out of the band category — a `2^{−237}`
> departure, not a rounding error.

**A candidate reading, tagged and not banked.** The information content of a deployed AIR
sits entirely in its boundary datum (the open-case solution space is 1-dimensional,
parametrized by `f(0)` = the input), which rhymes with R34's *"disorder is in the boundary
condition, not the couplings."* `[VOCAB]` until someone produces an exact statement
relating the two boundaries; the rhyme is a rhyme.

### R39.3 The second `(G,R,H)` instance — exact, and worth zero

The instance exists and the dictionary is clean. `G = ⟨g⟩ ≅ ℤ/T`; protected objects are
*traces* `f : G → F` rather than set indicators, and R33's admissibility criterion
transfers **verbatim** because an `H`-periodic `f` has spectrum in `H^⊥` exactly as a union
of `H`-cosets does:

| R33 object on `μ_n` | AIR object on `⟨g⟩` | tag |
|---|---|---|
| domain `G` | the trace domain, `T` = trace length | `[EXACT]` |
| band `R ⊆ Ĝ` | for a linear AIR with matrix `A`: the COMPLEMENT of `spec(A)` | `[EXACT]`, linear case |
| admissibility `R ∩ H^⊥ = ∅` | same criterion, same proof | `[EXACT]` |
| crystal at level `H` = unions of `H`-cosets | traces **periodic in time** with period `[G:H]` — i.e. **loop computations** | `[EXACT]` |
| crystal scale `d0` | the **minimal loop period** compatible with the constraints | `[EXACT]` |
| sporadics / the gas | aperiodic executions | `[VOCAB]` |

**And the kill.** In every deployed instance `T` is a 2-power — `T ∣ p−1` with large
2-adic valuation *is* the design criterion for STARK-friendly primes (Goldilocks, BabyBear,
KoalaBear, M31). So `G` is cyclic of 2-power order, the chain condition holds, and:

> **`[EXACT]` The AIR instance is in the SAME SPECIES as `μ_n`. It provides **no**
> independent test of §14 B2's classification conjecture. The missing experiments there are
> still the non-chain `G` instances and the `ε`-biased census (#62); the AIR link cannot
> supply them — and the reason it cannot is R33's own invoice: explicitness + FFT forces
> the chain condition, so engineering already exhausted the species before we arrived.**

That is a real finding and it is negative in the useful direction: it says the universal
theory's classification gap cannot be closed by looking harder at deployed systems.

### R39.4 FRI soundness and the vicious circularity — the hazard is a THEOREM, and it has a 2×-query escape

R29 named the hazard as a practitioner's caution. It is more than that.

**(i) The dependency is certified.** BCHKS, *On Proximity Gaps for Reed–Solomon Codes*
(Nov 2025; abstract read at source this round, §-level audit already in
`notes/audit_TR25-169.md`), Thm 1.9: *improved proximity gaps imply improved bounds for
their list-decodability* — so *"improved bounds on the list-decoding radius of Reed–Solomon
codes is a prerequisite for any new proximity gaps results beyond the Johnson radius."*

> **`[THM, theirs + our chain]` The license for a conjectured-mode (capacity-radius) STARK
> strictly REQUIRES the list quantity `Λ_max` — which is exactly what
> `harith → Λ < 2^128` delivers. So a conjectured-mode STARK certifying a proof of `harith`
> is circular at the level of a theorem, not by suspicion about a shared ancestor. The
> composed argument has the form "assume PG, derive PG": **VACUOUS**, which is a sharper
> diagnosis than R29's "invalid" — no step is false, and no bit of the `2^{−128}` is
> available unconditionally.**

**(ii) The escape is unique among parameter choices, and its price is exactly 2.** The
query-phase soundness error is `(1−δ)^s` for `s` queries
(`notes/security_bits_ledger.md`, `notes/multiround_union_soundness_audit.md`), so the
per-query exponent is `−log₂(1−δ)`. And

```text
      proven regime (Johnson):     δ = 1 − √ρ    ⟹   1 − δ = √ρ   ⟹   ½·log₂(1/ρ) bits/query
      conjectured regime (cap.):   δ = 1 − ρ     ⟹   1 − δ = ρ    ⟹      log₂(1/ρ) bits/query
```

| `ρ` | `δ_Johnson` | `δ_capacity` | bits/query proven | bits/query conjectured | ratio |
|---|---|---|---|---|---|
| 1/2 | 0.2929 | 0.5000 | 0.5000 | 1.0000 | **2.0000** |
| 1/4 | 0.5000 | 0.7500 | 1.0000 | 2.0000 | **2.0000** |
| 1/8 | 0.6464 | 0.8750 | 1.5000 | 3.0000 | **2.0000** |
| 1/16 | 0.7500 | 0.9375 | 2.0000 | 4.0000 | **2.0000** |
| 127/256 | 0.2957 | 0.5039 | 0.5057 | 1.0113 | **2.0000** |

> **`[EXACT]` The ratio is exactly 2 at every rate — a `√` on the agreement parameter is a
> factor 2 in the exponent, identically. Escaping R29's circularity costs exactly a
> doubling of queries: at 128 target bits and `ρ = 1/2`, 128 queries conjectured vs 256
> proven. The hazard is not a wall; it is a one-bit-per-query tax, and naming the tax
> retires the hazard.**

The 2× trade itself was already in the corpus (`stark_playbook.md`, `ethereum_fri_pcs.md`,
and priced in system units in `ethstark_absolute_bits.md`). **What is new is that it is
R29's hazard's exact remedy** — nobody had connected the caution to its price. *Fence:* the
2× prices the query-phase term only; `ethstark_absolute_bits.md` shows the commit-phase
ceiling can bind first at some parameter sets.

**(iii) Two corrections to §14 B4's phrasing, which R39 owes as the round that owns this
link.**

1. *"FRI is the radial fold"* — **imprecise, and R33 already has the classification.**
   FRI's **domain** map is the radial fold `x ↦ x²` (R33 type (a), crystal-preserving);
   FRI's **message** map `f ↦ f_e + γ·f_o` is R33 type **(c)**, *"a fold of FUNCTIONS, not
   domains"*, explicitly *"a different type entirely"* — it is where `FoldCoupling` lives
   and it is not crystal-preserving in type (a)'s sense. Correct form: *FRI's domain map is
   the radial fold; its message map is a random combination, one category up.*
2. *"harith is the soundness of the holography"* — **correct only BEYOND Johnson.** Up to
   `δ < 1 − √ρ` the machine's soundness is unconditional (BCIKS/BCHKS proven regime) and
   needs nothing from us. Correct form: *harith is an input to the soundness of the
   holographic machine in its conjectured mode, and by BCHKS Thm 1.9 a necessary one.*

### R39.5 The zkVM / von-Neumann upgrade on R29 — no diagonal, and the honest finding is a GUARANTEE

R29.2 killed self-applicability because *"our self-reference is a number, not a
predicate."* The von-Neumann upgrade attacks that premise, and **the premise does give
way**: a stored-program machine encodes instructions and data in the same memory
(source-checked this round), so quining, self-modifying code, and a machine verifying its
own verifier are all available. The ingredient R29 said was missing — a negatable
predicate — **is** present in a zkVM: halting is one.

**And it still cannot reach the prize, for a reason that is better than the one R29 gave.**

> **`[EXACT]` `Λ_max(RS[F_p, μ_{2^20}, 2^19], 520192/2^20) < 2^128` is DECIDABLE by a
> finite computation on explicitly bounded data. Hence it and its negation are both `Σ₁`
> ("there is a halting transcript with output YES"), so exactly one of them is a **true
> `Σ₁` sentence** — and every true `Σ₁` sentence is provable already in Robinson arithmetic
> `Q` by `Σ₁`-completeness. **Gödel incompleteness and independence from any sound
> recursively axiomatised theory are unavailable in principle.**

Three consequences.

1. **The prize is guaranteed to have a proof if it is true.** There is no independence
   hazard to fence, and any future "maybe it's independent" suggestion is answered by this
   line. R29 retired the complexity floor; R39 retires the independence hazard. *Both fail
   for the same shape of reason: a single fixed finite instance admits neither.*
2. **The whole difficulty is PROOF LENGTH.** Via the anchor identity the naive certificate
   enumerates the configuration space — `≈ 2^{1048519.5}` lines, R31.2's own Kolmogorov
   number. What the prize asks for is a compression of that by six orders of magnitude *in
   the exponent*. This is R31.2's statement of the problem, now with a proof-theoretic
   reason why it is the *only* statement of the problem. *Fence, and it matters:*
   `Σ₁`-completeness bounds nothing about length, and a **lower** bound on the shortest
   proof would itself be a proof-complexity statement about a single instance — which
   R29's single-instance quantifier blocks exactly as before. **No method is on offer
   here; a hazard is being removed, not a route opened.**
3. **Gödel II does apply — to a different sentence.** *"This proof system is sound"* is the
   sentence a system cannot prove about itself, and its practical shadow is precisely
   R39.4's circularity. So the two walls of this section are one wall seen twice: the
   logical form (Gödel II, about soundness) and the arithmetic form (conditionality on the
   proximity-gap statement). The escape in both cases is *relative*: certify in a mode
   whose license is a strictly weaker, proven statement. That is what the 2× buys.

**Why no diagonal, stated sharply.** A diagonal needs the *statement* to quantify over
machines so that it can be applied to itself. `Λ_max < 2^128` quantifies over nothing — it
names one number. The single-instance quantifier, third appearance, and the first time it
kills a *logical* upgrade rather than a complexity one.

### R39.6 REVIEW of R38.8 (orchestrator addendum) — one correction filed

R38.8's direct answer ("orbit 11 is not a not-explained case") is right, and items 1 and 3
stand. **Item 2 overreaches by exactly one quantifier**, and R38's own closing scope note
is the authority against it.

> R38.8 item 2, as written: *"the non-separability arithmetic … means every one of the 4096
> rows is load-bearing and none is sufficient: there IS no 'case' to isolate … the
> difficulty is inseparably global."*

The premise (R38.3(iii): `256 > 56.49`, so dropping one band row flips the annealed count
positive) is correct. The conclusion is not what it establishes.

> **`[CORRECTION]` What `256 > 56.49` establishes is: **no proper subset of the 4096 band
> rows supports the FIRST-MOMENT bound.** It does not establish that `harith` fails on a
> subset of rows, nor that a proof of `harith` must use all of them. A positive annealed
> count means the mean-based method is *silent*, not that the truth is different. R38's own
> scope note — *"All of this is about the ESTIMATE route"* — forbids the promotion, and
> item 2 makes it.**

**Why the correction is not pedantic.** As written, item 2 reads as having foreclosed
per-shell mechanisms. It has not, and §14 A1 item 2 — *exact algebraic evaluation of
`sepRes` at the dyadic rows, where shells 11 and 12 are singleton orbits* — is exactly a
per-shell mechanism and is currently the number-two live route. A summary must not retire a
route the round it summarizes left open.

**One narrowing on item 1.** *"Nothing measured anywhere in the programme is unexplained"*
is overbroad: SYNTHESIS §13 lists the corrected-`τ` modular-relations harness as *"the one
unpriced frame."* Accurate form: *no measurement is unexplained **and priced**; one frame
is unpriced.*

Nothing else in R38 or R38.8 is touched; every figure in R38 stands.

### R39.7 What changed

```text
   ADDED  [EXACT] at rate 1/2 the STARK trace domain IS shell 1 of the fold tower
                  (= μ_{n/2} = the squares of μ_n); shell l = blowup 2^l
   ADDED  [THM-shape] f|_H = 0 ⟺ pushforward of f̂ along Ĝ ↠ Ĥ vanishes; a band
                  condition iff blowup = 1 (11 cells verified, incl. non-2-power n)
   ADDED  [EXACT] exactly ONE of the STARK's two algebraic conditions is a band
                  condition: low-degreeness IS (band {T..n−1}); AIR constraints are NOT
   ADDED  [EXACT] at blowup 2 the constraint sector = the ODD sector R35's fold discards
   ADDED  [EXACT] deployed band-limited fraction = T/(p−1) ≈ 2^{−237} at the prize
   ADDED  [EXACT] the AIR (G,R,H) dictionary: crystal at level H = LOOP computations,
                  d0 = minimal loop period, band = complement of the transition spectrum
   ADDED  [THM]   R29's circularity is certified by BCHKS Thm 1.9 and VACUOUS, not invalid
   ADDED  [EXACT] its escape costs exactly 2× queries at EVERY rate (5 rates checked)
   ADDED  [EXACT] the prize is DECIDABLE ⟹ Σ₁ both ways ⟹ provable-if-true in Q ⟹
                  NO independence hazard; the difficulty is proof LENGTH (~2^{1048519.5})
   KILLED         "AIR constraints are band conditions" (wrong one of the two conditions)
   KILLED         the AIR instance as a test of §14 B2 (same species: T is a 2-power by
                  design — R33's invoice, seen from deployment)
   KILLED         the zkVM/von-Neumann diagonal (no quantifier over machines in the
                  statement) — and the by-product is a guarantee, not an obstruction
   CORRECTED      §14 B4: "FRI is the radial fold" (domain map yes, message map is R33
                  type (c)); "harith is the soundness of the holography" (beyond Johnson only)
   CORRECTED      R38.8 item 2 (annealed-scoped fact promoted to a claim about the
                  difficulty); item 1 narrowed
```

**The finding, in one sentence.** The AIR link *is* literal — the trace crystal sits inside
the code crystal at index `1/rate`, and at the prize's rate it sits at shell 1 of the fold
tower — but the crystal frame attaches to **low-degreeness**, not to the constraints, and
the deployed constraints miss the band category by a factor `T/(p−1) ≈ 2^{−237}`; what the
link does buy is on the *soundness* side, where the vicious circularity turns out to be a
theorem with a 2×-query escape, and where the natural fear of independence turns out to be
impossible because a single decidable instance can only be a proof-length problem.


---

## R40 (task #81) — the strong/weak force gap: confinement is REAL, CHEAP, and the wrong question; the fold's chirality is FORCED; and the hierarchy is not well-posed because the model has no free couplings (2026-07-29)

*Stub landed first; body below.*

### R40.0 Verdicts

```text
  angle                              tag         verdict
  ---------------------------------  ----------  --------------------------------------
  confinement: gapped band           [EXACT]     REAL and exactly named: "no colour
                                                 singlet smaller than a block" =
                                                 MDS/Singleton q+1 improved to 2q for
                                                 NON-NEGATIVE coefficients. New object
                                                 harith_conf, strictly weaker than harith
  → char 0                           [THM]       TRUE, by the R38 shell descent +
                                                 Lam–Leung, proof in five lines
  → char p, small scale              MEASURED    0 counterexamples, 12 cells exhaustive
                                                 in char 0 and at 3 primes each
  → and it is CHEAP                  [EXACT]     annealed margin −979,461.5 bits vs the
                                                 prize's −56.49. Worth 0.0000 bits
  confinement: "free Galois"         KILLED      category error: Galois is a SYMMETRY
                                                 (rowEnergy_coprime — it preserves energy
                                                 exactly), not a second interaction
  parity: the fold kernel            [THM]       maximal parity violation is already a
                                                 theorem (T*T = 2·P_even annihilates one
                                                 chirality outright, not partially)
  → why EVEN and not ODD             [EXACT]     FORCED: even is the pointwise subalgebra
                                                 ≅ F[μ_{n/2}]; odd omits the unit, so it
                                                 is not the function ring of any domain
  → the convolution reading          CORRECTED   my own first guess was WRONG: BOTH
                                                 sectors are convolution ideals
  parity: metaplectic scalar×PARITY  [EXACT]     parity is internal (S² = n·J), and the
                                                 ℤ[ζ₈] anomaly is the obstruction to a
                                                 square root of it — not new content
  coupling-ratio numerology          KILLED      LOUDLY, two ways: the model has NO free
                                                 couplings (every band term has
                                                 coefficient exactly 1, forced), and the
                                                 search prices any match at −4.33 bits
```

### R40.1 Confinement, made exact — and the name it deserves

**Sources first** (standing rule): Wikipedia *Color confinement* and *Weak interaction*
fetched this round. The two facts the round needs, verbatim in substance: colour-charged
particles *"cannot be isolated"* and must combine into hadrons, with *"not yet an analytic
proof of color confinement in any non-abelian gauge theory"*; and the weak interaction
*"acts only on left-handed particles (and right-handed antiparticles)"*, with couplings
`≈ 1 : 10^{−2} : 10^{−7…−6}` for strong : electromagnetic : weak.

**The translation, and it is forced by `psum_block_eq_zero`.** Call `S ⊆ μ_n`
**colour-neutral** if `Σ_{a∈S} g^{ra} = 0` for every band row `r = 1,…,q`. This is the
right definition and not a choice: row `0` must be excluded, because a block (a coset of
`μ_D`) has row-`0` sum `= D ≠ 0` and rows `1..q` sum `= 0` — blocks are neutral for exactly
these rows. So:

```text
   colour-neutral singlet   =   band-neutral configuration
   hadron / minimal singlet =   a block, coset of μ_D, D = d0(q) = smallest 2-power > q
   CONFINEMENT              =   no nonempty S with |S| < D is neutral
```

> **`[EXACT]` The neutral vectors form a Reed–Solomon code of dimension `n−q`, whose minimum
> distance is exactly `q+1` (Singleton/MDS). So **confinement is the MDS bound improved by a
> factor 2 for NON-NEGATIVE coefficients**: `weight ≥ 2q` instead of `q+1`, at 2-power `q`.
> Name it `harith_conf`. It is implied by `harith` (a block-constant indicator of size `< D`
> is empty) and it is **strictly weaker** — `harith` allows `c = 1_A − 1_B`.**

This is the smallest nontrivial rigidity statement anywhere in the family, and R40 is the
first round to notice it exists. It arrived through the physics word.

**Char 0: a theorem, and its proof is R38's own descent.** Over `μ_{2^v}` every vanishing
sum of roots of unity with **non-negative** coefficients is an `ℕ`-combination of antipodal
pairs `ζ^a(1 + ζ^{n/2}) = 0` (Lam–Leung at a 2-power; R33.1 cites the classification, R38.4
uses the same antipodal fact one level down). Then:

```text
   row 1 vanishes  ⟹  S is a union of antipodal pairs  =  a union of μ_2-cosets
   every ODD row then vanishes automatically:  ζ^{ra} + ζ^{r(a+n/2)} = ζ^{ra}(1+(−1)^r) = 0
   the EVEN rows descend: r = 2r' on μ_n  becomes  row r' on μ_{n/2}
   ⟹  rows 1..q on μ_n   reduces to   rows 1..⌊q/2⌋ on μ_{n/2}
```

> **`[THM, char 0]` Iterate `log₂D` times, and the recursion terminates at `⌊q/2^l⌋ = 0`:
> `S` is a union of `μ_D`-cosets, so `|S| ≥ D`. **The band width in the recursion is exactly
> `⌊q/2^l⌋` — R38.1's theorem, reappearing as the engine of the confinement proof.** So the
> shell descent DOES bottom out — for the unsigned char-0 problem. What R38 killed was the
> descent as a route to the *signed char-p* problem, and R40 can now name the step that
> breaks mod `p`: **Lam–Leung's classification itself.** Mod `p` the statement "`Σ_{a∈S}g^a
> ≡ 0` forces `S` antipodally paired" is wildly false (one linear condition mod `p` has
> `≈ 2^n/p` solutions), and that failure at the first rung is the whole of the difficulty.**

**Char `p`, measured.** Exhaustive enumeration (fixing `0 ∈ S` by translation-covariance of
the syndrome; `|S| ≤ D−1`), 12 cells, char 0 and three primes `p ≡ 1 mod n` each:

| `n` | `q` | `D` | subsets tried | char 0 | `p₁` | `p₂` | `p₃` |
|---|---|---|---|---|---|---|---|
| 16 | 2 | 4 | 121 | 0 | 0 | 0 | 0 |
| 16 | 3 | 4 | 121 | 0 | 0 | 0 | 0 |
| 32 | 2 | 4 | 497 | 0 | 0 | 0 | 0 |
| 32 | 4 | 8 | 942 649 | 0 | 0 | 0 | 0 |
| 64 | 2 | 4 | 2 017 | 0 | 0 | 0 | 0 |
| 64 | 3 | 4 | 2 017 | 0 | 0 | 0 | 0 |
| 128 | 2 | 4 | 8 129 | 0 | 0 | 0 | 0 |
| 128 | 3 | 4 | 8 129 | 0 | 0 | 0 | 0 |

All enumerations **complete**; zero counterexamples. Per standing rule, nothing is inferred
from absence beyond "no counterexample at these cells" — and the cells reach only `D ≤ 8`
against the prize's `D = 8192`.

### R40.2 And confinement is CHEAP — the number that ends the angle

```text
   constraint budget            q·log₂p                     = 1 048 576.0 bits
   confinement configurations   log₂ Σ_{s<2q} C(n,s)        ≤    69 114.5 bits
   prize configurations         log₂ C(n, m̄), m̄ = 520192    = 1 048 519.5 bits

   annealed margin, CONFINEMENT                             =  −979 461.5 bits
   annealed margin, THE PRIZE                               =      −56.49 bits
```

*(The `−56.49` is reproduced by the same script from the same formula — an incidental
self-consistency check on a banked figure.)*

> **`[EXACT]` The model IS confining, and the first moment says so with a margin four orders
> of magnitude larger than the prize's. The reason is one line: **confinement asks about
> configurations of size `< 2q = n/128`; the prize asks about size `≈ n/2`.** Entropy at
> `n/128` is 69 kilobits; entropy at `n/2` is 1048.5 kilobits, against the same 1048.576
> kilobit budget. The whole difficulty of the program sits in that last `0.005 %`. **Bit-gain
> toward the prize: 0.0000.**

So the honest close: *yes, the crystal confines; it is a theorem in char 0, unrefuted in
char `p` at small scale, and it is the wrong question* — the physics word lands on the
easiest corner of the object.

### R40.3 "Free Galois" is a category error

The pre-registered framing pairs "gapped band" with "free Galois" as two forces. It cannot
be that pair.

> **`[KILL]` The band is an **interaction**: it costs energy (`H(M) = Σ_{r≤q}|1̂_M(r)|²`), it
> confines (§R40.1), and it is frustration-free (R34: blocks minimise every row separately).
> Galois is a **symmetry**: `rowEnergy_coprime` says it preserves the energy *exactly*, and
> R36 says it moves rows only along shells. **A symmetry has no coupling and cannot be one
> side of a hierarchy.** The model has one interaction and one symmetry, not two forces.**

What *is* true and worth keeping is the R36 statement in force-flavoured language: the band
window `{1,…,q}` is **not** Galois-stable (orbit 11 is a singleton precisely because
`3·2048` exits the band), and R15's multiplicity is the exact measure of that instability.
That is a real asymmetry between the two structures — it is just not a hierarchy of
couplings.

### R40.4 Parity — the one place the physics word earns new arithmetic

**Already banked, restated so the round does not double-count it.** Maximal parity violation
is a **theorem** here, not an analogy: `T*T = I + σ = 2·P_even` (R35) annihilates one parity
sector *outright*, with a half-dimensional kernel — structurally the rank-half chirality
projector `P_L` of the weak charged current, which is exactly why the source's *"acts only
on left-handed particles"* reads as a match. And parity is **internal**: `S² = n·J` exactly
(R12.7), so `PARITY = S²/n`, and DEEP's "`i` is the square root of parity" makes the
`ℤ[ζ₈]` metaplectic anomaly the obstruction to extracting that square root inside the group.
Neither item is new arithmetic; both are names for banked theorems, and the dictionary row
`P_even ↔ P_L` is `[VOCAB]`.

**NEW, and it answers the question the analogy provokes.** "Why left and not right?" is, in
our object, "why does the fold keep even and kill odd?" — and the answer is not a
convention:

> **`[EXACT]` Of the two parity sectors of `F[μ_n]`: the **EVEN** sector is exactly the
> pullbacks along `x ↦ x²`, and it is a **pointwise subalgebra isomorphic to `F[μ_{n/2}]`**
> — it *is* the next shell's function ring. The **ODD** sector is not closed under pointwise
> product (`odd·odd = even`) and **does not contain the pointwise unit `1`**, so it is not
> the function ring of *any* domain. A fold that is to land on the next shell must therefore
> keep even and kill odd. **There is no mirror machine.**** Verified at
> `(n,p) = (8,17), (16,17), (16,97), (32,97)`.

> **`[CORRECTION, mine, before banking]`** My first formulation was *"odd is the convolution
> ideal a quotient must kill, even is not"*. **That is false, and the script caught it:**
> both sectors are convolution ideals — they are the two eigenspaces of the *central* element
> "translation by `n/2`". The convolution picture does not distinguish them at all. The
> forced-chirality argument rests on the **pointwise** structure alone. Recorded because the
> discipline (script before claim) is what produced the correction rather than a later
> retraction.

### R40.5 The coupling hierarchy — not well-posed, and the numerology dies loudly

**(i) The structural verdict, which is the real one.** The model has **no free couplings.**
`H(M) = Σ_{r≤q}|1̂_M(r)|²` gives every band row coefficient exactly `1`, and the flat-shell
requirement is the statement that this flatness is *forced*: R36/R38's per-root requirement
is `GM < 2.0000` **identically at all 13 shells** — radial equipartition, the Schwarzschild
tuning seen from inside. The only other Hamiltonian in the object is the bulk one, and its
exact conservation law `capacity = agr + BulkHamiltonian` (univ/Bulk.lean) again carries
coefficient `1` on each side.

> **`[EXACT]` The only coupling ratio the model contains is `1 : 1`. A hierarchy needs at
> least two independent coefficients; the crystal has exactly one and it equals `1`. **The
> force-hierarchy question is not answered wrongly — it is not well-posed in the model**,
> which has no gauge group with several factors, no continuum limit, and one thermodynamic
> parameter `β = log p`. The observed `1 : 10^{−2} : 10^{−6.5}` has nothing here to be a
> ratio of.**

**(ii) The evidence test, run anyway because the brief pre-registered it.** Enumerating
3224 simple expressions from the model's own constant pool (`n, q, D, B, log₂p, ln p, 63.5,
16√π, 10.5, 4.83, 2^128, φ(n), 20, 13, 127/256, 56.49, 9.4943`; integer powers ≤ 3,
reciprocals, log-ratios) and asking how many land in the weak-coupling window `[10^{−7},
10^{−6}]`:

```text
   expressions searched                                  N = 3224
   window                                        1.00 decade   (log-uniform prior: 160)
   hits found                                             61      (expected under null 20.2)
   value of ONE PRE-REGISTERED expression hitting     +7.3219 bits
   value of a hit AFTER searching N                   −4.3327 bits
```

> **`[KILLED, loudly]` Every hit is worth **negative** bits. Same verdict shape as R35's
> `d0`-inside-the-Page-range kill (`−0.49` bits), and worse by an order of magnitude,
> because the constant pool spans far more decades than the target window. **No match on
> this pool can ever be evidence, whatever it is.** Sample hits, all worthless:
> `2/q² `, `8/D²`, `2/B³`, `2/(log₂p)³`. Pre-registration passed by dying.**

Third appearance of the Page-range test, and the first time it was pre-registered by the
brief rather than improvised — which is the right way round.

### R40.6 What changed

```text
   ADDED  [EXACT] harith_conf: a NEW named object — 0/1 band-killed vectors have weight
                  ≥ 2q; the MDS bound q+1 improved by a factor 2 for non-negative c;
                  implied by harith and strictly weaker
   ADDED  [THM]   harith_conf in char 0, proof = R38's shell descent + Lam–Leung, and it
                  BOTTOMS OUT — so R38's kill was specifically about the signed char-p case
   ADDED  [EXACT] the mod-p breaking step NAMED: Lam–Leung's antipodal classification at
                  row 1 (≈ 2^n/p solutions mod p)
   ADDED  MEASURED 0 counterexamples, 12 cells complete, char 0 + 3 primes each
   ADDED  [EXACT] confinement's annealed margin −979 461.5 bits vs the prize's −56.49:
                  confinement lives at size n/128, the prize at n/2
   ADDED  [EXACT] the fold's chirality is FORCED: even is the pointwise subalgebra ≅ the
                  next shell's function ring; odd omits the unit
   ADDED  [EXACT] no free couplings: every band coefficient is 1 and the flatness is forced;
                  the only ratio in the model is 1:1
   ADDED  [EXACT] numerology price −4.3327 bits after search (61 hits, 20.2 expected)
   KILLED         "gapped band vs free Galois" as a pair of forces (symmetry ≠ interaction)
   KILLED         coupling-ratio numerology, structurally and on the evidence test
   CORRECTED      my own convolution-ideal formulation of the chirality argument (both
                  sectors are convolution ideals) — caught by the script, pre-banking
```

**The finding, in one sentence.** The two serious angles both land, and they land in opposite
places: **confinement is exactly a factor-2 improvement on MDS for non-negative coefficients,
true in char 0 by R38's own descent and annealed-dead by 979 kilobits at the prize — real,
cheap, and the wrong question; while parity is where the physics word buys new arithmetic,
because "why this chirality" has the exact answer "only one of the two sectors can be a
domain" — and the hierarchy itself is not a question this model can be asked, since every
coefficient it has is `1` and the flatness is forced.**


---

## R41 (task #82) — branes and mirror symmetry: one exact identification (combs interpolate Dirichlet↔Neumann and comb duality IS single-circle T-duality), SYZ vacuous twice, and the A/B-model frame names an existing desideratum without supplying it (2026-07-29)

*Links fetched first: Wikipedia "Brane", "Mirror symmetry (string theory)". Four
pre-registered contacts, two survivals, three kills, one reframing. Checked by
`experiments/r41_branes_mirror.py`.*

### R41.0 Verdicts

```text
  pre-registered contact               tag        verdict
  -----------------------------------  ---------  ------------------------------------
  branes = boundary conditions         [EXACT]    SURVIVES in one exact form: the comb
                                                  family interpolates DIRICHLET (H=0,
                                                  a delta) and NEUMANN (H=G, a
                                                  constant), and comb duality H↔H^⊥
                                                  exchanges them exactly as T-duality
                                                  exchanges D↔N
  → D·B = n as brane dimension         [EXACT]    log₂D + log₂B = 13 + 7 = 20 = log₂n —
                                                  the complementarity is literal
  → the crystal comb is self-dual?     NO         self-duality needs |H| = √n = 2^10;
                                                  ours is 2^13. The CODE is isodual,
                                                  the COMB is not. Two self-dualities,
                                                  one holds — a correction to the
                                                  τ = i draft's slide between them
  comb = finite Cardy state            TRUE&EMPTY comb overlaps are |aH ∩ bH'| ∈ ℕ
                                                  always, so Cardy integrality is
                                                  automatic and classifies nothing
  SYZ = fibrewise T-duality            KILLED     twice, on computations: (a) the fold's
                                                  fibre μ_2 is Pontryagin SELF-DUAL, so
                                                  fibrewise duality is the IDENTITY;
                                                  (b) the fold is a NON-SPLIT extension
                                                  at every shell, so the domain is ONE
                                                  circle, not a torus fibration
  grand list ↔ grand MCA as a mirror   KILLED     a mirror pair needs an INVOLUTION;
  pair                                            R18's relation is a one-directional
                                                  TRANSLATION by one grid step
  A-model/B-model = (P) vs R15         [VOCAB]    names the missing bridge precisely and
                                                  supplies none — but it CONFIRMS §14
                                                  A1.2's ranking, and identifies the
                                                  Gauss sum as the one complete
                                                  "period computation" in the corpus
```

### R41.1 The one exact identification: combs are the D↔N interpolation

Sources, verbatim in substance: a D-brane is where open-string endpoints are pinned by a
*Dirichlet* condition, and *"T-duality exchanges Dirichlet and Neumann boundary conditions,
thereby altering D-brane dimensionality."* Now the finite picture, verified at
`n = 16, 64, 1024` (DFT of `1_H` supported exactly on `H^⊥` at every divisor, no
exceptions):

```text
   |H| = 1   → 1_H is a DELTA          = position fixed        = DIRICHLET
   |H| = n   → 1_H is a CONSTANT       = momentum fixed        = NEUMANN
   1 < |H| < n → a COMB, localized on H, dual localized on H^⊥
   comb duality H ↔ H^⊥ exchanges the two extremes
```

> **`[EXACT]` The comb family is the finite interpolation between Dirichlet and Neumann
> boundary states, and comb duality is single-circle T-duality on the nose. `D·B = n` is
> the statement that a comb has a well-defined complementary "brane dimension":
> `log₂D + log₂B = 13 + 7 = 20 = log₂n`.**

**And a correction the round owes.** DEEP's `τ = i` draft says *"our case — the rate-1/2,
MacWilliams-fixed, isodual object"* lives at the self-dual point. Two different
self-dualities are in play and only one holds:

> **`[CORRECTION]` The **CODE** is self-dual (rate 1/2, `weightEnum_dual_eq_self`,
> `Isodual.lean`). The **COMB** is **not**: self-duality of a comb needs `|H| = √n = 2^10`,
> and the crystal's is `|H| = D = 2^13` against `|H^⊥| = B = 2^7`. So "our object sits at
> the duality's fixed point" is true of the code and false of the crystal comb. R46 must
> pick one before banking `τ = i`; the aspect that is fixed by the duality is the
> **weight enumerator**, not the crystal scale.**

**Cardy: true and empty.** Overlaps of comb boundary states are `|aH ∩ bH'| ∈ {0, |H∩H'|}`
— non-negative integers, always (verified exhaustively at `n = 8, 16`: overlap values
`{0,1,2,4,8,16}`, zero violations). So every comb satisfies Cardy's integrality condition.

> **`[TRUE AND EMPTY]` "The comb is a finite Cardy state" is a theorem and carries no
> information: the condition that classifies boundary states in BCFT is automatic here, so
> it selects nothing. Recorded as a kill of the *hope*, not of the statement.**

### R41.2 SYZ dies twice, and both deaths are one-line computations

SYZ says mirror symmetry *is* simultaneous T-duality on the special-Lagrangian **torus
fibres**. Two independent reasons this cannot be our fold tower.

**(a) The fibre is self-dual, so fibrewise duality is the identity.** The fold
`μ_n ↠ μ_{n/2}` has fibre `μ_2`, and `Hom(ℤ/2, ℂ^×) ≅ ℤ/2` — verified. Dualising a
`ℤ/2` fibre returns it unchanged.

> **`[EXACT]` Fibrewise T-duality on the fold tower is the IDENTITY. Every bit of comb
> duality lives in the **total** group (full Pontryagin duality), not fibrewise. SYZ's
> mechanism is not merely inapplicable here — it is *trivial*.**

**(b) There is no torus fibration, because the tower is not a product.** `ℤ/2^v` has
exactly **2** elements of order ≤ 2, while `ℤ/2^{v−1} × ℤ/2` has **4** — checked at
`v = 2, 3, 4, 20`.

> **`[EXACT]` The fold is a **non-split** extension by `μ_2` at every shell. The domain is
> ONE circle with `2^20` points, not a product of 20 circles, so there is no
> positive-dimensional torus fibration to dualise fibrewise. This is R33's chain condition
> read geometrically, and it is the exact reason the "20 shells = 20 dimensions" reading is
> wrong. The tower is a FLAG in a cyclic group, not a decomposition.**

That last line is worth keeping on its own: several sections of DEEP use dimensional
language about the tower. The tower has one direction and twenty scales.

### R41.3 The list/MCA "mirror pair" is a translation

R18: `δ*_C = 520191/2^20`, one grid step below the list-side `520192/2^20`, with the same
`2^128` target. A mirror pair requires an **involution** — mirror of mirror is the original.

> **`[KILL]` Applying R18's shift twice gives `520190`, not `520192`. The relation is a
> one-directional TRANSLATION in the counting lattice, and "mirror pair" is the wrong name
> for it. (The verbatim adjudication — separate radii, R18.6 — is unaffected.)**

### R41.4 The A/B-model frame: it names the desideratum, and does not supply it

A-model = symplectic, its invariants are **enumerative** (infinitely many Gromov–Witten
counts, hard); B-model = complex structure, its computations *"reduce to classical
integrals"* (periods, easy). Mirror symmetry's whole value is the equality: a hard count
equals an easy period. Our two frames map cleanly:

```text
   A-side  =  the counting frame point (P)   — §14 A1.4, "the deepest formulation;
                                               no mechanism attached"
   B-side  =  the valuation frame (R15)      — v_p multiplicities, algebraic evaluation
```

> **`[VOCAB, with a named desideratum]` A mirror statement here *would be* "the counting
> frame's answer equals a closed-form algebraic evaluation" — which is **exactly** §14
> A1.2: *"gauss_two_pow_closed shows 2-power Gauss sums evaluate in closed form — the
> analogous closed form for band-constrained sepRes is not known."* So the mirror frame
> supplies no new object; it CONFIRMS A1.2's ranking and identifies the **Gauss sum as the
> one complete count-equals-period identity the corpus already owns**. The open question is
> its band-constrained analogue, which is already ranked #2 among the live routes.**

Honest scope: there is no Calabi–Yau, no complex structure, no Ext-groups and no Fukaya
category in this object; the homological mirror symmetry statement has no counterpart, and
the "`Λ_max` = an intersection number" reading adds nothing to R21.1's already-banked
`Λ_max = [S_B : S_j × S_{B−j}]`, which is an index by construction.

### R41.5 What changed

```text
   ADDED  [EXACT] combs interpolate Dirichlet↔Neumann; comb duality = single-circle
                  T-duality; D·B = n is brane-dimension complementarity (13+7=20)
   ADDED  [EXACT] fibrewise T-duality on the fold tower is the IDENTITY (μ_2 self-dual)
   ADDED  [EXACT] the fold is a NON-SPLIT extension at every shell ⟹ ONE circle, twenty
                  scales; the tower is a flag, not a product — "20 dimensions" is wrong
   ADDED  [CORRECTION] the CODE is self-dual, the COMB is not (2^13 vs 2^10); DEEP's
                  τ = i draft conflates them and R46 must pick one
   ADDED  TRUE&EMPTY the finite Cardy condition is automatic (overlaps are |aH∩bH'| ∈ ℕ)
   KILLED         SYZ as our mirror mechanism (twice, on computations)
   KILLED         list ↔ MCA as a mirror PAIR (a translation, not an involution)
   REFRAMED       A/B-model = (P) vs R15: no new object, but it confirms §14 A1.2's
                  ranking and names the Gauss sum as the corpus's one count=period identity
```

**The finding, in one sentence.** The brane half of the seed lands exactly — our combs *are*
the finite Dirichlet–Neumann family and comb duality *is* T-duality on one circle, with
`D·B = n` as the dimension bookkeeping — while the mirror half dies on the geometry: the
fold tower is a flag in a single cyclic group, its fibres are self-dual, and so the one
mechanism mirror symmetry offers (fibrewise duality) is literally the identity map here;
what survives of "mirror" is a name for a bridge the program already knew it was missing.


---

## R42 (task #83) — the two-DVR question answered: the radial coordinate IS the ramification depth at 2, the "coupling" is a PRODUCT FORMULA with THREE places, and the topological-defect classification of this object is empty (2026-07-29)

*Links fetched first: Wikipedia "Discrete valuation ring", "Topological defect", plus the
topological-string A/B material already read for R41. Checked by
`experiments/r42_two_dvrs.py`.*

### R42.0 Verdicts

```text
  pre-registered candidate           tag         verdict
  ---------------------------------  ----------  ------------------------------------
  two DVRs: v₂ radial, v_p mult.     [EXACT]     BOTH real, and the radial one is
                                                 sharper than advertised: shell l IS
                                                 the ramification depth at 2 —
                                                 e₂ = 2^{19−l} exactly
  "the coupling is not ramification  ANSWERED    nothing couples them. They meet only
   — so what is it?"                             at a THIRD place, ∞, via a product-
                                                 formula argument — and ∞ is exactly
                                                 the place that fails
  "both unramified"  (seed's aside)  CORRECTED   FALSE for 2: in ℚ(ζ_n) the place 2 is
                                                 TOTALLY ramified, e = φ(n) = 2^19,
                                                 while p is totally split, e = 1. The
                                                 asymmetry is maximal, not absent
  the Schwarzschild identity as the  [EXACT]     it is not one coincidence — it is a
   coupling                                      SUM of per-shell identities
                                                 e₂(l) = log₂p · dyadicMult(q,l), true
                                                 at l = 0..11 and failing at exactly
                                                 one shell, l = 12 — where R37 took
                                                 its +1 bit
  sporadics as topological defects   KILLED      the classification is EMPTY: a finite
                                                 discrete vacuum manifold has π_k = 0
                                                 for all k ≥ 1. No vortices, no
                                                 monopoles, no textures — one row
  → the surviving π₀ row             not new     in 1-D a π₀ defect is a KINK, and the
                                                 anchored split (whole blocks + one
                                                 confined defect) IS that; a NAME for
                                                 ClassCeiling/Anchored, mechanism
                                                 count unchanged
  Frenkel / A < 1 as defect          KILLED      A < 1 is an ANNEALED-COUNT threshold
   confinement                                   (R35.8: the Frenkel line IS A < 1,
                                                 exactly), i.e. a first-moment
                                                 crossover — nothing topological
  topological string A/B twist       [VOCAB]     handled at R41.4; not re-developed.
                                                 GW counts have no counterpart
```

### R42.1 The radial coordinate is the ramification depth at 2 — exactly

`ℤ_2` and the completion of `ℤ[ζ_n]` at a prime above `p` are both DVRs in the source's
sense (local PIDs, value group `ℤ`, uniformizers `2` and `π_p`). The seed asked what
couples them. The first answer is that one of them is not what it looked like.

Row `r` generates the cyclotomic subfield `ℚ(ζ_{n/gcd(n,r)}) = ℚ(ζ_{n/2^{v₂(r)}})`, and at
a 2-power conductor the place 2 is **totally ramified**, so `e₂ = φ(n/2^l) = 2^{19−l}`,
which is also the number of conjugates:

| shell `l` | subfield conductor | `[F:ℚ] = e₂ = #conj` | band-orbit count | R38 deficit |
|---|---|---|---|---|
| 0 | 2^20 | 524288 | 2048 | 9.4943 |
| 1 | 2^19 | 262144 | 1024 | 9.9943 |
| … | … | … | … | … |
| 10 | 2^10 | 512 | 2 | 14.4943 |
| **11** | 2^9 | **256** | **1** | **14.9943** |
| 12 | 2^8 | 128 | 1 | 15.4943 |

> **`[EXACT]` The shell index and the ramification depth at 2 are the SAME coordinate:
> `e₂(l) = 2^{19−l}`. R36's "`v₂` is a Galois invariant" is then structural rather than
> computational — the Galois action `a ↦ a^c` with `c` odd fixes `gcd(n,r)`, hence the
> subfield, hence `e₂`. The 20-shell tower is the ramification filtration of the place 2,
> which is what DEEP's `i`-section asserted; R42 makes it an identity with a formula.**

**And the direction is worth staring at.** `e₂` and the conjugate count both *fall* with
depth while R38's deficit *rises*.

> **`[EXACT]` The estimate is worst exactly where the arithmetic is TAMEST — fewest
> conjugates, smallest field, least ramification. Shell 11 has `e₂ = 256` and a single band
> conjugate. This is R38.5's "singleton-ness is spent" and R38.3's "the basis is the hardest
> case", now with one cause instead of two: **both are the statement that depth removes
> arithmetic.** A tower whose deep end is arithmetically tamer cannot be climbed by
> arithmetic.**

**Correction owed to the seed.** DEEP's R42 seed says *"p ≡ 1 mod n: p splits completely,
both unramified"*. That is false for 2 in the coefficient field: `2` is **totally
ramified** in `ℚ(ζ_n)` with `e = φ(n) = 2^19`, while `p` is totally split with `e = 1`.
(The seed's reading is defensible only for `v₂` acting on the *index set* `ℤ`, where no
extension is in play — but the sentence as written asserts both places are unramified in
one field, and they are not.) **The asymmetry between the two places is maximal:
`e = 2^19` versus `e = 1`.**

### R42.2 The Schwarzschild identity, resolved shell by shell

```text
   Σ_{l=0}^{12} dyadicMult(q, l)              = 4096      = q        EXACT
   Σ_{l=0}^{12} dyadicMult(q, l) · log₂p      = 1 048 576 = n        EXACT
   per shell:  e₂(l)  vs  log₂p · dyadicMult(q, l)
       l = 0…11 :  ratio 1.0   (524288/524288, …, 256/256)
       l = 12   :  ratio 0.5   (128 vs 256)      ← the ONLY failure
```

> **`[EXACT]` `q·log₂p = n` is **not one coincidence at the top**. The shells partition the
> band exactly (`Σ_l dyadicMult = q`), and for every shell `l = 0,…,11` the number of
> CONJUGATES of that shell's dyadic row equals `log₂p` times its band-orbit count:
> `e₂(l) = 256·dyadicMult(q,l)`. The Schwarzschild tuning is therefore a SUM of thirteen
> per-shell identities. **It fails at exactly one shell — `l = 12`, where the conjugate
> count 128 is half the constraint share 256 — and that single failure is precisely where
> R37 collected its `+1` bit.** The seventh appearance of the identity is also the first
> time it has been resolved into parts, and the parts explain R37.**

This is the round's best find: it converts a repeatedly-noted coincidence into an
accounting identity with a named unique defect.

### R42.3 What couples the two DVRs: nothing — they meet at a third place, and that place is where the wall is

`NormBound`'s audit has one logical shape, and naming it correctly is the answer to the
seed's question:

```text
   p^{2M} ∣ sepRes            — a p-ADIC statement; the exponent M = dyadicMult(q, v₂(r))
                                is set by the place 2 (a COUNT, not a valuation identity)
   |sepRes|_∞ < p^{2M}        — an ARCHIMEDEAN statement (the ℓ²/AM-GM energy bound)
   ⟹ sepRes = 0               — the classical size-versus-divisibility argument
```

> **`[EXACT]` The two DVRs are **not** coupled to each other. `v₂` indexes the constraint
> and counts its multiplicity; `v_p` supplies divisibility; and they are combined only
> through a **product formula at the archimedean place**. The audit is a Liouville-type
> argument with **three** places — 2, `p`, and `∞` — and the `p`-adic side is a **theorem**
> (`pow_dvd_sepRes_twistPoly_dyadic`) while the archimedean side **overshoots by 12.0004
> bits in `K`-units**. So: *the DVRs meet only at infinity, and infinity is exactly the
> place that fails.* Mode 12 in adelic form, and a pre-registration for R44: the honest
> place-set is `{2, p, ∞}`, not `{2, p}`.**

The `p`-adic criterion is sharp, which is why nothing is available on that side: the
smallest nonzero multiple of `p^M` has absolute value exactly `p^M` (checked at
`(p,M) = (3,2), (5,3), (7,2), (97,2)`), so the size threshold cannot be improved by even one
unit without becoming false.

### R42.4 Topological defects: the classification is empty, and its one surviving row is already a theorem

Source: defects are classified by the homotopy groups of the vacuum manifold — `π₁`
vortices/strings, `π₂` monopoles, `π₃` textures — and the manifold *"must be
non-simply-connected"* for line defects to form.

> **`[EXACT]` Our vacuum manifold is the crystal-member set: **finite and discrete**
> (`C(127,64) = 2^123.171` members at the prize radius). A finite discrete space has
> `π_k = 0` for every `k ≥ 1`. **Therefore this model admits NO vortices, NO monopoles and
> NO textures — not as an absence of evidence but as a consequence of discreteness.** The
> classification has exactly one nonempty row, `π₀`.**

And the `π₀` row is not new content: in one dimension a `π₀` defect is a **kink**, and the
anchored split — whole blocks plus one *confined* defect — is exactly a periodic background
carrying one kink. So the topological frame supplies a physics name for
`ClassCeiling`/`Anchored` and nothing more; per R34's bookkeeping rule, **the count of
mechanisms does not go up.**

**Frenkel dies on a category point.** The candidate was "the `A < 1` freeze-out as defect
confinement". R35.8 already established that the Frenkel-line location **is** `A < 1`
exactly — and `A` is the **annealed (first-moment) count**. A first-moment crossover is not
a topological phenomenon: nothing is protected, nothing is quantized, and the transition is
in an *estimate*, not in a homotopy class. `[KILLED]`

### R42.5 What changed

```text
   ADDED  [EXACT] shell l = ramification depth at 2: e₂(l) = 2^{19−l}, and R36's Galois
                  invariance of v₂ becomes structural (Galois fixes the subfield)
   ADDED  [EXACT] the estimate is worst where the arithmetic is TAMEST — one cause for
                  both R38.3(i) and R38.5
   ADDED  [EXACT] Σ_l dyadicMult(q,l) = q and Σ_l dyadicMult·log₂p = n exactly; the
                  Schwarzschild identity is a SUM of per-shell identities
                  e₂(l) = log₂p·dyadicMult(q,l), l = 0..11
   ADDED  [EXACT] its UNIQUE failure is l = 12 (128 vs 256) — exactly R37's +1 bit
   ADDED  [EXACT] the audit is a THREE-PLACE product-formula argument {2, p, ∞}; the DVRs
                  meet only at ∞ and ∞ is the failing place. Pre-registration for R44
   ADDED  [EXACT] the p-adic criterion is sharp (smallest nonzero multiple of p^M is p^M)
   ADDED  [EXACT] π_k = 0 for k ≥ 1 by discreteness ⟹ no vortices/monopoles/textures
   CORRECTED      the seed's "both unramified": 2 is TOTALLY ramified (e = 2^19), p is
                  totally split (e = 1) — the asymmetry is maximal
   KILLED         sporadics as topological defects (empty classification)
   KILLED         Frenkel/A<1 as defect confinement (A is an annealed count)
   not new        the π₀/kink row = the anchored split, already a theorem
```

**The finding, in one sentence.** The two-DVR seed was right that the object runs on two
valuations and wrong about how they meet: `v₂` is literally the ramification depth at the
place 2 (`e₂ = 2^{19−l}`, which makes the Schwarzschild identity a sum of thirteen per-shell
identities with one named defect at `l = 12`), `v_p` supplies a sharp divisibility theorem,
and the two are joined only by a product formula at a **third** place — the archimedean one,
which is the only place in the argument that fails; meanwhile the topological-defect frame
returns an empty classification, because a discrete vacuum manifold has no homotopy above
`π₀`.


---

## R43 (task #84) — profinite ℤ̂ and the honest completion: the solenoid is the WRONG completion (ours is ℤ₂), the completion adds NO Fourier modes so DEEP's continuum bet is SETTLED, the chain condition is single-place support, and `d0` as a SET is computed for the first time (2026-07-29)

*Links fetched first: Wikipedia "Profinite integer", "Solenoid (mathematics)", "Pontryagin
duality". The scanner's `notes/bruhat_tits_holography_scan.md` (task #80) is absorbed here.
Checked by `experiments/r43_profinite_solenoid.py`.*

### R43.0 Verdicts

```text
  pre-registered candidate            tag         verdict
  ----------------------------------  ----------  -----------------------------------
  comb duality = annihilator duality  [EXACT]     confirmed at source (dual(G/H)=H^⊥,
                                                  dual(H)=Ĝ/H^⊥), and admissibility
                                                  |H| > q is that duality in one line
  the two ends of the tower are dual  [EXACT]     lim← = ℤ₂ (compact), lim→ = Prüfer
                                                  ℤ(2^∞) (discrete), and they ARE
                                                  Pontryagin dual — the machine's
                                                  bulk/boundary relation is a duality
                                                  THEOREM, not an analogy
  the 2-adic solenoid as the bulk     KILLED      wrong by one functor: the solenoid is
   completion                                     lim←(S¹, z↦z²), needing a CIRCLE at
                                                  every level, and is CONNECTED; ours
                                                  is lim←(μ_{2^k}, squaring) = ℤ₂,
                                                  TOTALLY DISCONNECTED
  "does anything live only in the     SETTLED     NO, and it is a theorem:
   completion?" (DEEP R49 draft)                  dual(ℤ₂) = ⋃_k dual(μ_{2^k}) — the
                                                  completion introduces no new Fourier
                                                  mode at all. The model's bet is
                                                  CONFIRMED
  (G,R,H) over ℤ̂                      [EXACT]     buys exactly one thing, and it is the
                                                  right name: the chain condition IS
                                                  "the domain is supported at a SINGLE
                                                  PLACE of ℤ̂ = ∏_p ℤ_p"
  → d0 as a SET                       MEASURED    computed for the first time: genuine
                                                  antichains, smallest witness
                                                  m = 12, q = 2 → scales {3,4},
                                                  ceilings {4,3}
  the tower fingerprint's consumer    CLOSED      named (residue degree = Frobenius
                                                  order per level) and still no
                                                  consumer — because n ∣ p−1 forces
                                                  ord_{2^k}(p) = 1 at EVERY level. Not
                                                  a search failure, a theorem
  the Bruhat–Tits scan               RECONCILED   the scan's "rooted truncated half-tree
                                                  of T_2" has end-space ℤ₂ — the same
                                                  completion, reached from the tree side
```

### R43.1 The two ends of the tower are Pontryagin dual

Source, verbatim in substance: *"The Pontryagin dual of the group of p-adic integers `ℤ_p`
is the Prüfer p-group `ℤ(p^∞)`"*, and *"`G` is compact iff `Ĝ` is discrete."* Now our tower
read both ways — the fold `x ↦ x²` on `μ_{2^{k+1}}` is the exponent projection
`ℤ/2^{k+1} ↠ ℤ/2^k` (verified at `k = 1,2,3,4,8`):

```text
   read DOWN (the folds, the BULK direction):   lim←( μ_{2^k}, squaring ) = ℤ₂    COMPACT
   read UP   (the inclusions, the BOUNDARY):    lim→( μ_{2^k}, ↪ )       = ℤ(2^∞) DISCRETE
   and                                          dual(ℤ₂) = ℤ(2^∞)                 EXACTLY
```

> **`[EXACT]` The two ends of the fold tower are each other's Pontryagin duals: the bulk
> limit is the compact totally-disconnected `ℤ₂`, the boundary colimit is the discrete
> Prüfer group `ℤ(2^∞)`, and compact–discrete duality relates them. **The holographic
> machine's bulk/boundary relation is therefore a duality theorem rather than a
> construction-plus-analogy** — and comb duality at each finite level is that theorem's
> shadow. This is the strongest single sentence the profinite frame contributes.**

### R43.2 The solenoid is the wrong completion — and the right one adds nothing

**The kill.** The 2-adic solenoid is `lim←(S¹, z ↦ z²) = (ℝ × ℤ₂)/ℤ`: it requires a
**circle** at every level, and it is **connected** (indeed an indecomposable continuum,
not even locally connected). Our levels are **finite cyclic groups** `μ_{2^k} ⊂ 𝔽_p^×`.

> **`[KILL]` The seed's "the 2-adic solenoid as the honest bulk completion of the
> holographic machine" is wrong by one functor. The honest completion is `ℤ₂` — compact,
> **totally disconnected**, the 2-adic factor of `ℤ̂ = ∏_p ℤ_p`. The solenoid completes a
> *different tower* (the circle tower) and has the opposite connectivity. This is R33.3's
> "`ℤ[ζ_n]` casts two shadows" one level up: the solenoid is the **archimedean sibling** of
> our completion, exactly as the quasicrystal is the archimedean sibling of `μ_n`.**

**And now DEEP's open item, settled.** DEEP's R49 draft asks: *"does anything physical live
ONLY in the completion? The model's bet is no."*

> **`[EXACT — SETTLED]` `dual(ℤ₂) = ℤ(2^∞) = ⋃_k dual(μ_{2^k})`. The completion's character
> group is **exactly the union of the finite ones**, so passing to the completion introduces
> **no new Fourier mode whatsoever** (verified: every character of `μ_{2^k}` extends to
> `μ_{2^{k+1}}`, `k = 1..6`). Since every statement in this corpus about the band, the
> crystal, the syndrome and the fold is a statement about characters, **nothing can live
> only in the completion. The model's bet is confirmed, and it is a theorem, not a bet.****
>
> *And the contrast sharpens the kill:* `dual(2-adic solenoid) = lim→(ℤ, ×2) = ℤ[1/2]`,
> which **does** contain new modes — dyadic *fractions*, with no finite counterpart. So the
> wrong completion is exactly the one that would have added phantom structure.

**Reconciliation with the Bruhat–Tits scan (task #80).** The scan's finding was that our
tower is *"a finite rooted binary subtree of `T_2`… a truncated half-tree / ball rooted at a
point — not a group quotient `T_p/Γ`"*, and that no radial-shell analogue exists in the
literature. That is consistent and now has a limit statement: **the end-space of the rooted
infinite binary tree is `ℤ₂`**, so the scan's half-tree and R43's inverse limit are the same
completion reached from two sides. The scan's negative (no quotient, no literature analogue)
is unaffected and is reinforced: what we have is a *ball with its end-space*, and the
end-space is a group only because the tree is the coset tree of `ℤ₂`.

### R43.3 (G,R,H) over ℤ̂: the chain condition is single-place support

`G = ℤ/n = ℤ̂/nℤ̂`, so every finite cyclic domain is a quotient of `ℤ̂ = ∏_p ℤ_p`.

> **`[EXACT]` The chain condition "`n` is a 2-power" is exactly "`G` is a quotient of the
> **single factor** `ℤ₂ ⊂ ℤ̂`". Stating `(G,R,H)` over `ℤ̂` buys precisely one thing, and it
> is the right name for R33.1's essential input: **single-place support.** General
> `n = ∏ p_i^{a_i}` means the domain is supported at several places, one filtration per
> place, and R33.1's "`d0` becomes a SET of pairwise incomparable minimal scales" is exactly
> the statement that several places give several incomparable filtrations. **For §14 B1 this
> is actionable: the general axiomatisation should be indexed by a finite set of places with
> one chain per place, and `d0` should be typed as an antichain from the start.****

**And the antichain, computed — R33.1 asserted it and nobody had produced one.** For
`G = ℤ/m`, `H` of order `d`, we have `H^⊥ = ⟨d⟩`, so admissibility `R ∩ H^⊥ = ∅` for the
band `R = {1..q}` is exactly `d > q` (verified by enumeration at `m = 16, 12, 36`,
`q = 1,2,3,5`). The crystal scales are then the divisors of `m` exceeding `q`, and the
*minimal* ones **under divisibility**:

| `m` | `q` | minimal scales | ceilings `B = m/d` | |
|---|---|---|---|---|
| 16 | 2 | {4} | {4} | chain — unique |
| 32 | 4 | {8} | {4} | chain — unique |
| **12** | **2** | **{3, 4}** | **{4, 3}** | **smallest antichain** |
| 12 | 1 | {2, 3} | {6, 4} | |
| 24 | 2 | {3, 4} | {8, 6} | |
| 36 | 4 | {6, 9} | {6, 4} | |
| 60 | 3 | {4, 5, 6} | {15, 12, 10} | three species |
| 72 | 5 | {6, 8, 9} | {12, 9, 8} | three species |
| 210 | 6 | {7, 10, 15} | {30, 21, 14} | three species |

> **`[MEASURED]` For 2-power `m` the minimal admissible scale is **always unique** — that is
> the chain condition and it is *why* `d0` is a number. For `m` with two or more prime
> factors the minimal scales form a genuine **antichain**, each carrying its own ceiling.
> Smallest witness: `m = 12, q = 2`, scales `{3,4}`, ceilings `{4,3}` — **two incomparable
> crystal species in one domain.** R33.1's assertion, now exhibited. And it is a concrete
> target for §14 B2's missing non-chain experiments: the natural conjecture is
> `Λ_max = max over the antichain of the per-scale two-branch ceiling`, which is now
> testable at `m = 12` by hand.**

### R43.4 The tower fingerprint: named, and its non-consumer explained

R32.6 recorded `ord_{2^k}(p)` in closed form as "available, no consumer". The profinite
frame supplies the name — `ℤ̂ ≅ Gal(F̄_q/F_q)` via Frobenius, so `ord_{2^k}(p)` is the
**residue degree / Frobenius order** at tower level `k`, i.e. the order of the decomposition
group — and simultaneously explains why no consumer will appear:

> **`[EXACT]` `n ∣ p−1` forces `2^k ∣ p−1` for every `k ≤ 20`, hence `ord_{2^k}(p) = 1` at
> **every** level of the prize's tower. The fingerprint is identically 1 along the whole
> tower, so R32.6's "no consumer at `f = 1`" is not a search failure — it is a theorem: the
> prize instance is **totally split at every shell by construction.** Any consumer requires
> a non-split variant, which is a different instance, not a different reading of ours.**

### R43.5 What changed

```text
   ADDED  [EXACT] the tower's two ends are Pontryagin dual: lim← = ℤ₂ (compact),
                  lim→ = Prüfer ℤ(2^∞) (discrete); bulk/boundary IS a duality theorem
   ADDED  [EXACT] the fold is the exponent projection ℤ/2^{k+1} ↠ ℤ/2^k (verified)
   ADDED  [EXACT — SETTLES a DEEP open item] dual(ℤ₂) = ⋃_k dual(μ_{2^k}): the completion
                  adds NO Fourier modes, so nothing can live only in the completion
   ADDED  [EXACT] the chain condition = single-place support in ℤ̂; the general (G,R,H)
                  should be indexed by places with one chain each, d0 typed as an antichain
   ADDED  MEASURED d0 as a SET, first explicit computation: antichains at m = 12, 24, 36,
                  60, 72, 210; smallest witness m = 12, q = 2 → {3,4}, ceilings {4,3}
   ADDED  [EXACT] the tower fingerprint = residue degree per level, identically 1 at the
                  prize because n ∣ p−1 — R32.6's "no consumer" upgraded to a theorem
   KILLED         the 2-adic solenoid as our completion (wrong by one functor; connected
                  vs totally disconnected; and its dual ℤ[1/2] would add phantom modes)
   RECONCILED     the Bruhat–Tits scan: the half-tree's end-space IS ℤ₂
```

**The finding, in one sentence.** The profinite frame is the first outside frame this program
has met that **settles** something rather than renaming it: the honest completion of the fold
tower is `ℤ₂` and not the solenoid, its character group is exactly the union of the finite
ones so the continuum adds nothing that any statement in this corpus could see, the two ends
of the tower are literally each other's Pontryagin duals, and the chain condition finally has
its one-word name — *single-place support* — which comes with the first explicit computation
of `d0` as an antichain.


---

## R44 (task #85) — the adelic restatement exists, is exact, and its content is a PROHIBITION: strong approximation forbids any purely finite-place proof of harith, so an archimedean input is logically required (2026-07-29)

*Links fetched first: Wikipedia "Adele ring", "Tate's thesis", plus "Locally compact group"
material via the Pontryagin page read for R43. Checked by `experiments/r44_adelic.py`.*

### R44.0 Verdicts

```text
  pre-registered candidate            tag          verdict
  ----------------------------------  -----------  ----------------------------------
  finite Poisson summation = comb     [EXACT]      confirmed; it is R39.2's lemma, and
   duality; Tate = its completion                  Tate's thesis is its adelic version.
                                                   Correctly named, not new
  the two places S = {2, p}           CORRECTED    the place set is {2, p, ∞} — R42
                                                   pre-registered this; R44 now proves
                                                   the archimedean place is not
                                                   optional
  adelic product-formula restatement  [EXACT]      EXISTS and is exact: ∏_v|x|_v = 1
   of harith                                       turns P^M ∣ x into |Norm x| ≥ p^M,
                                                   and NormBound's audit is that
                                                   inequality used contrapositively
  → "open content at exactly {2,p}"   FALSE        the open content is at ∞
  → and the bound is EXTREMAL         [EXACT]      equality is achieved, so there is no
                                                   slack anywhere on the p-adic side
  THE ROUND'S FINDING                 [EXACT]      STRONG APPROXIMATION FORBIDS a
                                                   finite-place-only proof: any finite
                                                   conjunction of finite-place
                                                   divisibility conditions has NONZERO
                                                   solutions, so no purely p-adic
                                                   mechanism can conclude x = 0
  self-dual Haar ⟹ ±√n                [EXACT]      confirmed as a NORMALISATION fact
                                                   (F/√n unitary of order 4), not a
                                                   mechanism
  self-dual Haar ⟹ 16√π               PLACED       √π = Γ(1/2) is the ARCHIMEDEAN local
                                                   factor; √n is the finite-place one.
                                                   The corpus's constant taxonomy IS
                                                   the place split
  pre-work for R45                    MEASURED     the DFT spectrum contains ±i√n with
                                                   positive multiplicity for EVERY
                                                   n ≥ 3 — so a measured ±√n-only
                                                   spectrum is a DIFFERENT operator
```

### R44.1 The adelic restatement, exactly — and it is the audit

Source, verbatim: for `a ∈ K^×`, `∏_v |a|_v = 1`; the adele ring is *self-dual*; `K` is
discrete in `𝔸_K` but *dense* in the adeles with one place omitted.

Let `x` be a nonzero algebraic integer of `ℚ(ζ_n)` with `𝔭^M ∣ x`, where `𝔭` is one of the
degree-1 primes above `p` (degree 1 because `p ≡ 1 mod n` splits completely, so
`Norm(𝔭) = p`). The product formula gives immediately

```text
        ∏_v |x|_v = 1  ,  |x|_𝔭 ≤ p^{−M}   ⟹   ∏_{v | ∞} |x|_v = |Norm(x)| ≥ p^M .
```

> **`[EXACT]` **The adelic restatement of harith's estimate route is the product formula.**
> `p`-adic divisibility is converted into an archimedean LOWER bound on size, and
> `NormBound`'s audit is exactly that inequality used contrapositively: *assert the
> archimedean size is `< p^M`, conclude `x = 0`.* And the bound is **extremal** — equality
> is achieved (in `ℤ` by `p^M` itself; in `ℤ[i]` by `(a+bi)^M` with `a²+b² = p`, checked at
> `p = 5, 13, 17`) — so **there is no slack anywhere on the `p`-adic side to trade.** That
> is the same sharpness R42 measured, now in Tate's own currency.**

### R44.2 The finding: strong approximation forbids a finite-place-only proof

This is the round's real content, and it is a statement about the *route space*, not about a
route.

> **`[EXACT]` Every finite conjunction of finite-place divisibility conditions has **nonzero**
> solutions — constructively, by CRT (witnesses exhibited for condition sets
> `{(2,5)}`, `{(2,5),(97,2)}`, `{(3,4),(5,3),(7,2)}`, `{(2,20),(257,3),(641,1)}`).
> Equivalently, and this is the source's statement: `K` is **dense** in the adeles with the
> archimedean place omitted, while it is **discrete** in the full adele ring. Therefore:
>
> **no argument built only out of finite-place valuations can ever conclude `x = 0`. An
> archimedean input — a SIZE bound — or an exact global evaluation is LOGICALLY REQUIRED in
> any proof of `harith`. A purely `p`-adic / valuation-theoretic mechanism cannot exist.****

**What this does to §14 A1's route list — and it is the sharpest structural statement the
program has about its own options.** The four live routes were: (1) shell descent [killed
R38], (2) exact algebraic evaluation at the dyadic rows, (3) the relative-norm identity, (4)
the counting frame (P). Strong approximation partitions them:

```text
   route                     kind                              admissible?
   ------------------------  --------------------------------  --------------------------
   the estimate route        archimedean size bound            YES — and it is 12.0004
                                                               bits short, capped at 1
   (2) exact evaluation      GLOBAL closed form, not a local   YES — this is why it is
                             condition                         ranked #2
   (3) relative-norm         a VALUATION identity at finite    NO — and this explains
       identity              places                            R16.2's "measured it loses"
                                                               structurally rather than
                                                               numerically
   (4) counting frame (P)    combinatorial/archimedean         YES, in principle
```

> **`[EXACT]` The route space has exactly two admissible kinds — archimedean size, or exact
> global evaluation — and **finite-place valuation arguments are ruled out in principle.**
> R16.2 measured that the relative-norm identity loses; R44 says it could not have won.
> Mode 12 acquires an adelic form: *the wall is made of estimates because an estimate (or a
> closed form) is the only legal instrument.***

### R44.3 Poisson summation, and the two normalisation constants placed

**Poisson summation is already ours, correctly named.** Finite Poisson summation over
`H ≤ G` is exactly R39.2's lemma (`Σ_{h∈H} f(h) ψ(h)^{-1} = |H| · Σ_{χ↦ψ} f̂(χ)`), and comb
duality is its indicator case. Tate's thesis is its adelic completion; the naming is
correct and nothing new follows. `[EXACT, not new]`

**The `√n`.** `F/√n` is unitary of order 4 — verified numerically at `n = 4,8,12,16,20`
(`|F² − n·parity| < 3·10^{−14}`, `|F⁴ − n²I| < 1.1·10^{−12}`). `√n` is precisely the
self-dual-measure normalisation (mass `n^{−1/2}` per point). `[EXACT, a normalisation fact
and not a mechanism.]`

**The `√π`, and this is a genuine placement.** `√π = Γ(1/2)` is the **archimedean local
factor** — the Gamma factor of Tate's local functional equation at a real place. So:

> **`[PLACEMENT]` The corpus's two normalisation constants are the two halves of one
> self-dual-measure story: `√n` at the finite level, `Γ(1/2) = √π` at `∞`. And this places
> the whole constant taxonomy: **the `p`-INDEPENDENT geometric constants (`B`, `D`, `63.5`,
> `16√π`) are archimedean/combinatorial; the `p`-DEPENDENT thermodynamic constants belong to
> the place `p`.** The measured `26/26` universality of the geometric constants is then, in
> Tate's framework, the triviality that an archimedean local factor cannot see `p` — so the
> frame **explains a measurement** rather than renaming it. (Pre-registration for R51/R54:
> that split is the load-bearing structure there, and it is adelic.)**

### R44.4 Pre-work for R45: the DFT multiplicities, measured

DEEP's `i`-section owes one falsifiable check. Computed exactly here by the trace method
(`m_k = ¼Σ_j tr(U^j) i^{−jk}`, `U = F/√n`), `n = 3..24`:

```text
   pattern, confirmed at every n:  m(+√n)  = ⌊n/4⌋ + 1
                                   m(+i√n) = ⌊(n+1)/4⌋      (classical McClellan–Parks)
                                   m(−√n)  = ⌊(n+2)/4⌋
                                   m(−i√n) = ⌊(n+3)/4⌋ − 1 + [n ≡ 0 mod 4] · 0
   e.g. n = 16 : (5, 4, 4, 3)      n = 20 : (6, 5, 5, 4)     Σ = n always
   at the prize, n = 2^20 ≡ 0 mod 4 : (262145, 262144, 262144, 262143)
```

> **`[MEASURED]` The classical DFT spectrum contains the **non-real** eigenvalues `±i√n`
> with **positive multiplicity for every `n ≥ 3`** (at the prize, `262144` and `262143`
> respectively). **Therefore a measured spectrum consisting of `±√n` ONLY is not the DFT
> matrix's spectrum** — it is the spectrum of a different, real-symmetric operator, and R45
> must identify which. Leading candidates: `F²/n = parity` (spectrum exactly `±1`), or a real
> cosine/ladder kernel. Flagged with the numbers in hand; adjudicated at R45.**

### R44.5 What changed

```text
   ADDED  [EXACT] the adelic restatement of the estimate route IS the product formula:
                  𝔭^M ∣ x ⟹ |Norm x| ≥ p^M, and the audit is its contrapositive
   ADDED  [EXACT] the bound is EXTREMAL (equality achieved in ℤ and ℤ[i]) — no p-adic slack
   ADDED  [EXACT] STRONG APPROXIMATION forbids a finite-place-only proof of harith:
                  finite divisibility conditions always have nonzero solutions
   ADDED  [EXACT] therefore the route space has exactly two admissible kinds — archimedean
                  size, or exact global evaluation — and valuation identities are ruled out
                  in principle; this explains R16.2's negative structurally
   ADDED  [EXACT] √n is the self-dual Haar normalisation (F/√n unitary of order 4, verified)
   ADDED  [PLACEMENT] √π = Γ(1/2) is the archimedean local factor; the corpus's
                  p-independent-vs-p-dependent constant taxonomy IS the adelic place split,
                  which EXPLAINS the measured 26/26 universality
   ADDED  MEASURED the DFT multiplicities: ±i√n present with positive multiplicity for all
                  n ≥ 3; at the prize (262145, 262144, 262144, 262143)
   CORRECTED      the seed's S = {2, p}: the place set is {2, p, ∞} and ∞ is where the open
                  content is — now with a proof that ∞ cannot be dropped
   not new        finite Poisson summation = comb duality = R39.2's lemma
```

**The finding, in one sentence.** The adelic frame does supply the restatement the seed
hoped for — harith's estimate route *is* the product formula, converting `p`-adic
divisibility into an archimedean size bound that is extremal and therefore slack-free — but
its real contribution is a **prohibition**: strong approximation says finitely many
finite-place conditions never force an element to vanish, so **every possible proof of harith
must contain either an archimedean size input or an exact global evaluation**, which retires
valuation-identity routes as a class and tells the program that the two survivors on its own
list are the only two kinds there are.


---

## R45 (task #86) — Langlands: the content is GL(1) and already spent; the i-answer VERIFIED at three levels, CORRECTED at one (the ladder kernel carries `+√n` only, not `±√n`), and EXTENDED (the fold discards exactly where `i` lives) (2026-07-29)

*Links fetched first: Wikipedia "Langlands program", plus the adele/Tate pages read for R44.
Checked by `experiments/r45_i_and_langlands.py`.*

### R45.0 Verdicts

```text
  item                                tag          verdict
  ----------------------------------  -----------  ----------------------------------
  Langlands for our object            [VOCAB]      it is the GL(1) case, i.e. class
                                                   field theory, i.e. exactly what R44
                                                   already used. Our Galois group is
                                                   (ℤ/n)^× — abelian by construction —
                                                   so there is no GL(n≥2) side
  automorphic forms                   KILLED       we own the LOCAL Weil representation
                                                   (the S/T structure) and no global
                                                   automorphic object: being automorphic
                                                   needs a quotient by an arithmetic
                                                   subgroup, and a finite group's is a
                                                   point
  DEEP i-level (a) "i as a point"     VERIFIED     i = ζ^{n/4} ∈ μ_n and i = g^{(p−1)/4}
                                                   in 𝔽_p; correct, and the two agree
  DEEP i-level (b) "i = √parity"      VERIFIED     and UPGRADED to an exact eigenspace
                                                   statement: the DFT's REAL eigenvalues
                                                   ±√n span exactly the EVEN sector, the
                                                   IMAGINARY ones ±i√n exactly the ODD
  the falsifiable item                RESOLVED     no conflict — and the resolution is a
                                                   theorem, F² = n·PARITY
  → and one CORRECTION                CORRECTED    the ladder kernel carries `+√n` with
                                                   MULTIPLICITY 2, not `±√n`. The banked
                                                   R15.4 sentence is wrong
  → and dim ker a = 2 is FORCED       [THM-shape]  by the covariance plus the classical
                                                   multiplicities: m₀ − m₃ = 2 at every
                                                   n ≡ 0 mod 4
  DEEP i-level (c) "epsilon factor    VERIFIED     and SIMPLIFIED: the anomaly scalar is
   at the place 2"                                 c = n^{3/2}·ζ₈ exactly
  DEEP i-level (d) "no dynamical i"   EXTENDED     now with a spectral mechanism: the
                                                   fold keeps EVEN = keeps exactly the
                                                   REAL part of the Fourier spectrum
```

### R45.1 Langlands: GL(1), and already spent

Source: *"The Langlands correspondence for GL(1, K) follows from (and is essentially
equivalent to) class field theory"*; the general programme relates Galois representations to
automorphic representations of reductive groups **over adeles**.

> **`[VOCAB]` Our Galois group is `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^×` — **abelian by construction**,
> because the domain is an evaluation set inside `𝔽_p^×` (R33.1's own point: an evaluation
> code lives on an abelian group). So the Langlands content available to this object is
> exactly the **abelian case = class field theory = Tate's thesis**, which R44 already used
> as its engine. There is no `GL(n ≥ 2)` side to reach, and no functoriality statement to
> make. **Zero new objects.**

**And the automorphic side is empty, for a structural reason.** The corpus does own a
Weil/metaplectic representation (R12.7's `⟨S, T⟩`, the `ℤ[ζ₈]` anomaly, the theta vectors).
In the Langlands frame that is the **local** Weil representation.

> **`[KILL]` To be *automorphic* a function must live on `G(𝔸)/G(ℚ)` or a comparable
> arithmetic quotient. Our group is **finite**; its arithmetic quotient is a point. So the
> theta vectors are **local** objects — lowest-weight vectors of a finite Weil representation
> — and there is no global automorphic form anywhere in this corpus, nor can there be
> without leaving the finite category. The metaplectic/theta language is correct and it is
> *local*; the "automorphic" half of the seed does not apply.**

### R45.2 The falsifiable item, resolved — and the resolution is a theorem

DEEP owed one concrete check: the classical multiplicities of the `i^k√n` DFT eigenvalues
against *"our measured `±√n` ladder-kernel spectrum"*. R44 measured the classical side
(`±i√n` present with positive multiplicity at every `n ≥ 3`). The two are **consistent**, and
the reason is one line of the corpus's own algebra:

```text
   F² = n·PARITY   ⟹   on any F-eigenvector,  λ² = n · (parity eigenvalue)
   ⟹   λ = ±√n   ⟺   the vector is EVEN
        λ = ±i√n  ⟺   the vector is ODD
```

> **`[EXACT]` The DFT's **real** eigenvalues span exactly the **even** sector and its
> **imaginary** eigenvalues exactly the **odd** sector, with
> `m(+√n) + m(−√n) = dim(even) = ⌊n/2⌋+1` and `m(+i√n) + m(−i√n) = dim(odd)` — verified at
> every `n = 3..24`. So DEEP's level (b) slogan "`i` is the square root of parity" is not a
> slogan: **the `i`-grading of the Fourier spectrum IS the parity grading**, and there was
> never a conflict to resolve. The measured kernel is even, so it cannot carry a non-real
> eigenvalue.**

### R45.3 The correction, and a measurement upgraded to a theorem

Two by-products, and the first is a genuine correction to a banked sentence.

**(i) The banked eigenvalue claim is wrong.** R15.4's ladder-kernel round records:
*"diagonalizing S on it hits both theorem-forced eigenvalues `±√n` exactly"*. Direct
computation says otherwise:

```text
   n =  8 : dim ker a = 2 , max|Fv − √n·v|/|v| = 1.4e−15 , max|Fv + √n·v|/|v| = 5.7e+00
   n = 16 : dim ker a = 2 , 3.1e−15 , 8.0e+00
   n = 32 : dim ker a = 2 , 2.8e−15 , 1.1e+01
   n = 64 : dim ker a = 2 , 2.0e−14 , 1.6e+01
```

> **`[CORRECTION]` Every vector of `ker a` satisfies `Fv = +√n·v` to `10^{−14}`. The ladder
> kernel lies **entirely in the `+√n` eigenspace**, i.e. `S` acts on it as `+√n·I` with
> multiplicity 2 — **not** as `diag(+√n, −√n)`. R15.4's sentence is corrected; every other
> statement in that round (dim 2, S-invariance, integer-coefficient eigenvectors, the graded
> index `2 − 0`) stands.**

**(ii) And `dim ker a = 2` is forced, not measured.** The covariance is exact:
`S a S^{−1} = −i·a` (residual `< 2.3·10^{−15}` at `n = 8,16,32`). Hence `a` maps the
eigenspace `E_k` (eigenvalue `√n·i^k`) **into `E_{k−1}`** — a lowering operator on the
four-fold `i`-grading. With the classical multiplicities for `n ≡ 0 mod 4`,
`(m₀,m₁,m₂,m₃) = (n/4+1, n/4, n/4, n/4−1)`:

> **`[THM-shape]` The only surjectivity defect in the cycle
> `E_0 → E_3 → E_2 → E_1 → E_0` is at `E_0 → E_3`, of size `m₀ − m₃ = 2` — **at every
> `n ≡ 0 mod 4`**, checked at `n = 4,8,12,16,20,24,32,64`. Therefore `dim ker a ≥ 2` is a
> theorem and the kernel sits in `E_0`, which is *why* the eigenvalue is `+√n` and why the
> kernel is even. The corpus's "dim ker(a) = 2, stable across n = 8, 16, 32" is upgraded
> from a stable measurement to a **consequence of the DFT multiplicity pattern**; equality
> (no defect elsewhere) remains measured.** For `n ≡ 2 mod 4` the defect is 1, and for odd
> `n` it is 1 — so the `2` is specific to the 2-power case, i.e. to us.

### R45.4 Levels (a), (c), (d): verified, simplified, extended

**(a) `i` as a domain point — verified.** `i = ζ^{n/4}` with `ζ = g^{(p−1)/n}` gives
`i = g^{(p−1)/4}`, and `4 ∣ n ∣ p−1`, so the two descriptions in DEEP agree and both are
correct. Nothing to change.

**(c) The epsilon-factor placement — verified and SIMPLIFIED.** The banked anomaly scalar is
`c = n·√(n/2)·(1+i)`. Since `(1+i)/√2 = ζ₈`:

> **`[EXACT, a simplification]` `c = n^{3/2}·ζ₈`, exactly.** Checked against the banked
> magnitudes: `|c| = 64 = 16^{3/2}` at `n = 16`, and `|c| = 181.019 = 128√2 = 32^{3/2}` at
> `n = 32`. The `ζ₈` form makes DEEP's level (c) exact: **a single 8th root of unity times
> the self-dual scale cubed is precisely the shape of a local epsilon factor / root number**
> — a normalised Gauss sum of prescribed absolute value times a root of unity in `ℚ(ζ₈)`,
> which is where quadratic-character epsilon factors at the place 2 live. Level (c)'s
> prediction is confirmed, and the constant is now in its natural form.

**(d) No dynamical `i` — extended with a mechanism.** R35 proved the absence; R45 supplies
the spectral reason:

> **`[EXACT]` The fold keeps the EVEN sector (`T*T = 2·P_even`), and by §R45.2 the even
> sector is exactly the span of the Fourier operator's **real** eigenvectors. So: **the
> machine has no dynamical `i` because the sector its dynamics preserves is precisely the one
> on which the Fourier operator's spectrum is real.** The absence is not an accident of the
> heat/Schrödinger choice — it is the same fact as R40's forced chirality, seen in the
> spectrum instead of the algebra: the fold keeps the only sector that is a function ring
> (R40) and that sector is the only one with real Fourier eigenvalues (R45).**

### R45.5 What changed

```text
   ADDED  [EXACT] the DFT's real eigenvalues span exactly the EVEN sector and its
                  imaginary ones exactly the ODD sector (verified n = 3..24) — "i is the
                  square root of parity" made an eigenspace identity
   ADDED  [THM-shape] S a S^{-1} = −i·a exactly ⟹ a: E_k → E_{k−1}; with the classical
                  multiplicities the defect m₀ − m₃ = 2 at every n ≡ 0 mod 4, so
                  dim ker a ≥ 2 is FORCED and ker a ⊆ E_{+√n}
   ADDED  [EXACT] c = n^{3/2}·ζ₈ — a simplification of the banked metaplectic anomaly, and
                  exactly the shape of a local epsilon factor
   ADDED  [EXACT] the mechanism for "no dynamical i": the fold's surviving sector is the
                  real-eigenvalue sector of F — the spectral twin of R40's forced chirality
   CORRECTED      R15.4: the ladder kernel carries +√n with multiplicity 2, NOT ±√n
                  (residual 1e-14 against +√n, 1.6e+01 against −√n at n = 64)
   VERIFIED       DEEP i-levels (a), (b), (c), (d) — all four stand, one simplified,
                  one extended, none retracted
   KILLED         a global automorphic side (a finite group's arithmetic quotient is a
                  point; our Weil representation is LOCAL)
   [VOCAB]        Langlands for this object = GL(1) = class field theory = R44's engine
```

**The finding, in one sentence.** Langlands adds no object — our Galois group is abelian by
construction, so its content is the GL(1) case the previous round already used, and the
metaplectic structure we own is local because a finite group has no arithmetic quotient to be
automorphic on — but the round's real work was the `i`-audit, which comes back with all four
levels standing, one banked sentence corrected (the ladder kernel carries `+√n` alone), one
measurement promoted to a theorem (`dim ker a = 2` is the DFT multiplicity defect `m₀ − m₃`),
one constant simplified to `n^{3/2}ζ₈`, and one new exact statement joining R40 to R45: **the
fold keeps the only sector that is a function ring, and that is exactly the sector where the
Fourier spectrum is real — which is why the machine has no `i` in its clock.**


---

## R46 (task #87) — τ = i is KILLED on a category point: this object has no moduli, so it has no τ; what survives is a fixed OBJECT (the code's enumerator, not the comb) and the group element `−I ↦ PARITY` — plus the anomaly's closed form extended to five `n` (2026-07-29)

*Links fetched first: Wikipedia "Theta function"; HMSS input read from
`notes/hmss_crystal_exploration.md`. Checked by `experiments/r46_theta_modular.py`.*

### R46.0 Verdicts

```text
  item                              tag         verdict
  --------------------------------  ----------  --------------------------------------
  "τ = i is the mirror's fixed      KILLED      CATEGORY ERROR. τ = i is a fixed point
   point, and our object is                     of the S-action on a MODULI SPACE (the
   pinned there"                                upper half-plane of elliptic curves).
                                                Our object is one fixed finite group
                                                with one fixed band: THERE IS NO τ.
                                                "What plays τ" answers "nothing does"
  → and the two readings that DO    KILLED      the enumerator ratio's MacWilliams
    have a parameter                            fixed points are REAL for every p
                                                (discriminant 4p > 0); the temperature
                                                reading is R35's already-killed Wick
                                                rotation
  what survives, correctly stated   [EXACT]     our code is a FIXED OBJECT of the
                                                duality (weightEnum_dual_eq_self), which
                                                is a self-duality — not a location in
                                                moduli. R41's correction applies: the
                                                fixed object is the CODE's enumerator,
                                                the comb is NOT self-dual
  the order-4 element               [EXACT]     `S² = n·PARITY` IS the Weil
                                                representation's image of −I ∈ SL₂(ℤ).
                                                DEEP's "same order-4" is right about
                                                the GROUP and says nothing about our
                                                object's position
  the fold as τ → 2τ (isogeny)      KILLED      the fold changes the LEVEL n → n/2, not
                                                the modular parameter; and the level map
                                                is already banked in better form
                                                (R39.2's pushforward)
  HMSS's perfect tensor as "the     RECAST      no referent (no τ). The real observation
   τ = i object per vertex"                     is the PARITY coincidence, and it is a
                                                shared ℤ/2 with two different referents
  the S/T relations                 VERIFIED    all four hold at n = 4, 8, 16, 32, 64,
                                                and R45's closed form c = n^{3/2}ζ₈ now
                                                has FIVE data points instead of two
```

### R46.1 The kill: there is no τ, and the two candidates that could have been τ are real

`τ = i` is the unique fixed point of `S : τ ↦ −1/τ` in the upper half-plane — the elliptic
point of order 2 in `PSL₂(ℤ)`, order 4 in `SL₂(ℤ)`. That is a statement about an **action on
a moduli space**: the upper half-plane parametrises elliptic curves, and `τ = i` is the curve
that is its own dual. R46's job was to say what plays `τ` for a finite code, and the answer
is structural:

> **`[KILL — category error]` `τ` is a coordinate on a **moduli space of objects**. Our object
> is **one** finite group with **one** band and **one** subgroup: the corpus has no family to
> move in and therefore no `τ`. The corpus does own a **representation** of the finite modular
> group on `ℂ[μ_n]` (`S`, `T_quad`, `(ST)³ = c·I`) — but a representation of `SL₂` on a vector
> space is not an action of `SL₂` on a parameter, and only the latter has fixed *points*.
> **"Our object is pinned at `τ = i`" conflates a fixed OBJECT with a fixed POINT.**

**And the two readings that do supply a parameter both give real fixed points.**

*(a) The enumerator ratio.* MacWilliams acts on `t = y/x` by `t ↦ (1−t)/(1+(p−1)t)`, an
involution. Fixed points solve `(p−1)t² + 2t − 1 = 0`, discriminant `4p > 0`:

| `p` | fixed points | non-real? |
|---|---|---|
| 2 | `+0.41421356 = √2−1`, `−2.41421356` | NO |
| 3 | `+0.36602540`, `−1.36602540` | NO |
| 97 | `+0.09375000`… | NO |
| `2^31−1` | `+0.00002155`… | NO |

> **`[EXACT]` The MacWilliams fixed point is `(√p − 1)/(p − 1)` — **real for every prime `p`**,
> because the discriminant is `4p`. At `p = 2` it is the classical self-dual-code value
> `√2 − 1`. There is no `i` anywhere in this reading.**

*(b) The temperature.* If `τ` were a complexified inverse temperature, `τ = i` is exactly the
Wick-rotated point — and R35 killed that: `β = log p` is **real** and already spent. `[KILL,
by an existing kill.]`

### R46.2 What survives, stated correctly

Two things survive, and both are already banked in other language; R46's contribution is to
say them without the moduli error.

> **`[EXACT]` (i) **Our code is a fixed OBJECT of the duality.** `weightEnum_dual_eq_self`
> (`Isodual.lean`) at rate 1/2 says the weight enumerator is MacWilliams-invariant. That is a
> self-duality of an object under an involution acting on a *category*, which is a perfectly
> good and perfectly banked property. **And R41's correction is load-bearing here: the fixed
> object is the CODE's weight enumerator, not the crystal comb** — comb self-duality would
> need `|H| = √n = 2^10`, and ours is `2^13`. R46 picks the code, as R41 required.**
>
> **`[EXACT]` (ii) **The order-4 element is `−I`.** In the Weil representation `−I ∈ SL₂(ℤ)`
> acts as the parity operator, and our `S² = n·PARITY` is exactly that image (verified to
> `1.2·10^{−13}` at `n = 4..64`). So DEEP's *"the same order-4 that grades the Fourier
> operator"* is **correct as a statement about the group element** — and it is a fact about
> `SL₂(ℤ)`'s structure, not about where our object sits. This is also R45's `λ² = n·(parity)`
> seen upstream.**

**The fold's modular name — killed and replaced.** The draft proposed `τ → 2τ` (index-2
isogeny), making the tower an isogeny ladder.

> **`[KILL]` The fold changes the **level** `n → n/2`, not the modular parameter: it maps
> `ℂ[μ_n] → ℂ[μ_{n/2}]`, i.e. it relates Weil representations of `SL₂(ℤ/n)` and
> `SL₂(ℤ/(n/2))`. Level maps and isogenies of `τ` are different operations, and the level map
> is **already banked in a sharper form** — R39.2's frequency-side pushforward, with its exact
> kernel (the odd sector). The proposed modular name is strictly weaker than what we have.**

**HMSS recast.** `notes/hmss_crystal_exploration.md` §5 offers "their perfect tensor is the
`τ = i` object at each vertex". With no `τ`, that has no referent. What is real is the
parity coincidence the same note found: HMSS's own reason for excluding `p = 2` is that
*"the p = 2 case would require a 3 index perfect tensor, but all perfect tensors have an even
number of indices by construction"*.

> **`[VOCAB, stated exactly so it is not mistaken for more]` Two `ℤ/2`s with **different
> referents** coincide numerically: HMSS's is a parity of TENSOR LEG COUNT (a combinatorial
> constraint on absolutely-maximally-entangled states); ours is a parity of the FUNCTION
> SPACE under the antipodal involution (`T*T = 2·P_even`). They are both `ℤ/2` and they are
> not the same `ℤ/2`. The observation is worth keeping as a pointer — the literature's
> obstruction at `p = 2` and our object's central grading are both about 2 — and it is not an
> identification.**

### R46.3 The S/T relations verified, and the anomaly's closed form gains three data points

With `S = ` DFT and `T_quad = diag(τ^{j²})`, `τ` a primitive `2n`-th root:

```text
     n |  |S² − n·P| |  |S⁴ − n²I| | |T^n − diag((−1)^j)| | |(ST)³ − n^{3/2}ζ₈·I|
     4 |    7.4e−16 |     5.9e−15 |             1.8e−15 |              7.5e−15
     8 |    5.6e−15 |     8.9e−14 |             3.8e−15 |              1.9e−14
    16 |    1.2e−14 |     3.8e−13 |             1.1e−14 |              1.1e−13
    32 |    7.2e−15 |     4.6e−13 |             1.1e−13 |              8.4e−13
    64 |    1.2e−13 |     1.6e−11 |             1.8e−13 |              5.3e−12
```

> **`[VERIFIED]` All four relations hold at five values of `n`. R12.7 had `(ST)³ = c·I` at
> `n = 16, 32` only, with `c` reported as a fitted closed form. **R45's `c = n^{3/2}ζ₈` now
> has five data points and was tested as a FORMULA rather than fitted to two** — which is the
> program's own ladder (prose < formula < theorem) advancing one rung on this constant.**

**On the "corrected-τ harness re-run" (SYNTHESIS §13's "one unpriced frame").** R46 does not
discharge it: the outstanding item is the *isotypic/finite-Zhu decomposition* of the census
count vectors in the theta eigenbasis, not the relations themselves. What R46 supplies is
that the relations are solid at five `n` with a formula for the anomaly, so any future harness
has a verified backdrop. The decomposition remains owed, and R45's correction (the ladder
kernel is in `E_{+√n}` alone, multiplicity 2) is a required input to it — the previous
harness would have looked for a `−√n` eigenvector that is not there.

### R46.4 What changed

```text
   ADDED  [EXACT] the MacWilliams fixed point on the enumerator ratio is (√p−1)/(p−1),
                  REAL for every p (discriminant 4p); √2−1 at p = 2
   ADDED  [EXACT] S² = n·PARITY IS the Weil representation's image of −I ∈ SL₂(ℤ)
   ADDED  VERIFIED the four S/T relations at n = 4, 8, 16, 32, 64, and c = n^{3/2}ζ₈ tested
                  as a formula at five n (was: fitted at two)
   ADDED  [EXACT] the fixed OBJECT is the code's weight enumerator, NOT the comb (R41)
   KILLED         "τ = i is the mirror's fixed point and our object is pinned there" —
                  category error: no moduli, hence no τ; fixed object ≠ fixed point
   KILLED         both candidate parameters (enumerator ratio: real fixed points;
                  temperature: R35's Wick rotation)
   KILLED         the fold as τ → 2τ (it is a LEVEL map, already banked as R39.2's
                  pushforward, which is strictly sharper)
   RECAST         HMSS's "τ = i object per vertex" → two different ℤ/2s that coincide
                  numerically; a pointer, not an identification
   NOTED          the corrected-τ harness re-run is NOT discharged, and R45's correction
                  is a required input to it
```

**The finding, in one sentence.** The `τ = i` candidate dies on the cleanest possible
distinction: `τ = i` is where an object sits in a *moduli space*, and this object has no
moduli — it is one group, one band, one subgroup — so what is true is the strictly weaker and
already-banked statement that the **code's weight enumerator is a fixed object of MacWilliams**
(the comb is not, per R41), while the only `i`-flavoured structure at the fixed point is the
group element `−I` acting as parity, which R45 had already reached from the spectrum; the
round's positive output is arithmetic bookkeeping — the metaplectic anomaly's closed form
`c = n^{3/2}ζ₈` now verified at five `n` as a formula rather than fitted at two.


---

## R47 (task #89) — the fundamental representation: the phrase is a PUN on two terms of art, the aspect inventory has just SHRUNK, and the one durable extension is that vacuum uniqueness provably cannot be proved by structure alone (2026-07-29)

*Adjudication of DEEP's orchestrator draft "The fundamental representation", point by point.
No bit-gain is claimed, so no script; every input is a banked theorem or a result from
R39–R46 of this queue.*

### R47.0 Verdicts

```text
  draft point                        tag          verdict
  ---------------------------------  -----------  ---------------------------------
  1. "the phrase is literal — it is  CORRECTED    PUN on two terms of art. "The
     Stone–von Neumann"                           fundamental representation" is the
                                                  DEFINING rep of a simple group;
                                                  SvN gives the UNIQUE irrep of a
                                                  given central character. Different
                                                  notions — and ours is the stronger
                                                  one, so the right word is UNIQUE
  2. the forcing argument            SHARPENED    one direction is now a theorem for
                                                  cyclic G (chain ⟺ prime-power ⟺
                                                  single-place, R43); the other
                                                  direction is not mathematics as
                                                  stated
  3. the aspect inventory            SHRUNK       three listed aspects died in this
                                                  queue: τ = i (R46, killed), the
                                                  adelic fragment (R44 — it is a
                                                  PROHIBITION, not an aspect), and
                                                  topological defects (R42, empty)
  4. self-reference closes the loop  CORRECTED    R39.5: no diagonal, and the prize is
                                                  DECIDABLE so it can never be
                                                  independent. The loop does not close
                                                  on the prize; Gödel II bites the
                                                  soundness statement only
  5. fundamentality-rigidity =       CORRECT      as a NAMING of harith (univ/Vacuum);
     harith                          but EMPTY    empty as a claim about fundamentality
  THE EXTENSION                      [EXACT]      by R44, any proof of vacuum
                                                  uniqueness needs an ARCHIMEDEAN
                                                  input or an exact evaluation — so
                                                  "the fundamental representation has
                                                  a unique vacuum" is provably NOT
                                                  provable by structure alone
```

### R47.1 Point 1: the phrase is a pun, and the correction strengthens the claim

*"The fundamental representation"* is a term of art: the **defining** (lowest-weight)
representation of a simple Lie group — the `n`-dimensional rep of `SU(n)`, and so on. It is
*distinguished*, not *unique*: `SU(n)` has infinitely many irreps. Stone–von Neumann says
something different in kind: the finite Heisenberg group has **exactly one** irreducible
representation of a given central character (`finrank_eq_of_irred`: dimension exactly `n`;
`exists_intertwiner`: any two realisations are uniquely isomorphic).

> **`[CORRECTION]` The draft's "the phrase is not a metaphor here — it is Stone–von Neumann"
> conflates two technical meanings. The honest sentence uses the word **UNIQUE**: *the crystal
> lives in the unique irreducible representation of the finite Heisenberg group with the given
> central character, and it is the distinguished stabilizer state inside it.* This is
> **stronger** than "fundamental" in the sense that matters (uniqueness, not
> distinguishedness) and weaker in the sense that it is not a highest-weight rep of a simple
> group — our group is not simple and has no weights. **Use "unique", not "fundamental", and
> the claim improves.****

### R47.2 Point 2: one direction of the invoice is now a theorem for cyclic domains

The draft's forcing argument is *"explicitness + FFT ⟺ subgroup ⟺ crystal"*, correctly tagged
`[ARGUMENT]` and correctly flagged in §14 B3(i) as needing *"an honest formal statement…
hard, possibly a paper-sized theorem"*. This queue moved one direction:

```text
   FFT on G  ⟹  a chain of subgroups with geometric index  ⟹  (for G cyclic)
       the divisor lattice is a CHAIN  ⟺  |G| is a prime power  ⟺  SINGLE-PLACE
       support in ℤ̂            [R43, and d0 is a number iff this holds — R43's antichain
                                computation is the converse witness]
```

> **`[SHARPENED]` For **cyclic** `G` the chain half of the invoice is a theorem, and R43
> supplies both directions of it (`d0` is a number iff `|G|` is a prime power; explicit
> antichains otherwise, smallest at `m = 12`). What remains an argument — and is not
> mathematics as stated — is the *outer* implication: *"any world that computes its own
> evolution efficiently and describes itself finitely is forced through chain-condition
> crystals."* That sentence quantifies over worlds, and R29's single-instance discipline
> applies to it as much as to `Λ_max`. **The invoice is a theorem about groups and an
> argument about worlds; the draft blends them.****

Independent evidence the draft cites — convergent engineering — gained a datum this queue:
R39.3's finding that the AIR instance is the *same species because `T` is a 2-power by
design*, i.e. the deployment side is not an independent sample. That **strengthens** the
convergence observation and **weakens** its evidential value simultaneously, and both should
be said.

### R47.3 Point 3: the aspect inventory has shrunk, and the shrinkage is the round's most useful output

The draft lists the aspects as *"theorem-level shadows"*. Three of them did not survive this
queue:

| listed aspect | status after R39–R46 |
|---|---|
| quantum registers (stabilizer) | **stands** — `Stabilizer.lean` |
| quantum kinematics (Weyl/SvN) | **stands**, with R47.1's wording fix |
| field vacua (`univ/Vacuum`, char 0) | **stands** |
| thermodynamics (one-boundary diagram, Model B) | **stands** |
| holography (fold network, exact-height filtration) | **stands**, and R43 adds that its two ends are Pontryagin dual |
| arithmetic ("the two-places adelic fragment") | **CORRECTED** — the place set is `{2, p, ∞}` (R42) and the adelic content is a **prohibition** (R44), not an aspect |
| duality (`τ = i`, MacWilliams-fixed) | **half KILLED** — `τ = i` is a category error (R46); the MacWilliams-fixed half stands and belongs to the CODE, not the comb (R41) |
| topological defects (implied by the census's `defect_touches_blocks`) | **EMPTY** — `π_k = 0` for `k ≥ 1` by discreteness (R42) |

> **`[SHRUNK]` The "one object, many shadows" argument is weaker than the draft states,
> because *several proposed shadows are empty or mislabelled*, and this queue found them by
> checking. The surviving theorem-level aspects are six, not eight, and one of the six is a
> prohibition rather than a picture. **The honest form of the argument is: the object has six
> exact faces and a growing list of frames that return empty — which is what a real object
> looks like, and is more persuasive than an inventory that only ever grows.****

### R47.4 Point 4: the loop does not close on the prize

The draft: *"A representation of reality that cannot represent its own verification is
incomplete; this one carries its own auditor. Its Gödel boundary is exactly the
vicious-circularity hazard already in the corpus."* R39.5 settled this:

> **`[CORRECTION]` Three separate facts, and the draft merges them. (i) The self-audit is
> real (R29's zkVM thread, and the von-Neumann architecture genuinely supplies logical
> self-reference — R39.5 granted the premise R29 denied). (ii) **Gödel II bites exactly one
> sentence — "this proof system is sound" — whose practical shadow is the circularity hazard,
> now theorem-certified and priced at 2× queries (R39.4).** (iii) The prize itself is
> **decidable**, hence `Σ₁` both ways, hence provable-if-true in Robinson arithmetic — so
> `Λ_max < 2^128` has **no Gödel boundary at all**. The loop closes on the machine's
> soundness and *not* on the mathematics; saying it closes on both is the error.**

### R47.5 Point 5, and the one durable extension

The draft's counterweight is right, and it is right in a way that makes it empty: *"vacuum
uniqueness at the working characteristic IS harith"* is `univ/Vacuum.lean`'s exact statement,
so "fundamentality is rigid iff harith" is a **naming of harith**. Whether uniqueness of a
vacuum makes anything *fundamental* is not a mathematical question and no theorem reaches it.
The draft says so; R47 agrees and adds nothing there.

**What R47 can add is a constraint on the claim, and it is exact.** R44 proved that any proof
of `harith` must contain an archimedean size input or an exact global evaluation, because
strong approximation makes finite-place divisibility conditions incapable of forcing
vanishing. Therefore:

> **`[EXACT — the extension]` "The fundamental representation admits no competing vacuum" is
> `harith`, and **`harith` is provably not provable by structure alone**: no argument built
> only from algebraic/valuation-theoretic constraints at finite places can establish it. Any
> demonstration that the crystal is the *only* vacuum must contain a SIZE estimate or a closed
> form. **So the metaphysical claim, reduced to mathematics, inherits an archimedean debt** —
> the uniqueness of the fundamental representation's vacuum is not an algebraic fact about the
> representation, and cannot be made into one.**

That is the sharpest thing this round produces: it converts "the metaphysical question and the
prize question are the same open statement" (the draft's line, correct) into "and that
statement provably requires an analytic ingredient", which is a real restriction on what any
future *argument* for fundamentality can look like.

### R47.6 What changed

```text
   ADDED  [EXACT] harith is provably not provable by structure alone (R44 applied to the
                  fundamentality claim) — the uniqueness of the vacuum carries an
                  archimedean debt
   ADDED  [SHARPENED] one direction of R33's invoice is a theorem for cyclic G
                  (chain ⟺ prime power ⟺ single-place, R43, with antichain converse)
   CORRECTED      "the fundamental representation" → "the UNIQUE representation": the draft
                  puns on two terms of art, and the correction strengthens the claim
   CORRECTED      the self-reference loop closes on the machine's SOUNDNESS, not on the
                  prize, which is decidable and has no Gödel boundary (R39.5)
   SHRUNK         the aspect inventory: eight listed → six surviving; τ = i killed (R46),
                  topological defects empty (R42), the adelic "aspect" is a prohibition (R44)
   AGREED         point 5's counterweight, verbatim: fundamentality-rigidity IS harith, and
                  that is a naming, not a metaphysics
```

**The finding, in one sentence.** The draft's strongest move survives with a better word —
the crystal lives in the **unique** representation the commutation relations allow, not the
"fundamental" one — its aspect-inventory argument is weaker than stated because this queue
just emptied three of the listed shadows, its self-reference loop closes on the machine's
soundness rather than on the mathematics, and its honest kernel gains one exact constraint:
**vacuum uniqueness is `harith`, and `harith` cannot be proved by structure alone, so no
purely algebraic argument for the representation's fundamentality can ever exist.**


---

## R48 (task #90) — the observer draft stress-tested: Step 1's "forced" has a hidden postulate (which our object happens to discharge), Step 2 is ARCHIMEDEAN and that is the same debt as harith's, and the Born-rule gap CLOSES as "not applicable" (2026-07-29)

*Adjudication of DEEP's "Quantum effects and the observer, from the crystal alone". The draft
asked for two things explicitly: a circularity stress-test on Step 3, and either a
counting-to-amplitude bridge or an explicit absence at Step 5. Both delivered.*

### R48.0 Verdicts

```text
  step                              tag          verdict
  --------------------------------  -----------  ----------------------------------
  1. noncommutativity forced        CORRECTED    the phase IS forced (UV = ζ^{-1}VU,
                                    then REPAIRED  a computation), but "forced, not
                                                 postulated" hides a postulate: that
                                                 MODULATION is an operation. For OUR
                                                 object the postulate is discharged
                                                 internally — the twist is structural
  2. combs = minimum-uncertainty    CORRECTED    Donoho–Stark is ARCHIMEDEAN: its
     states                                      proof uses ℓ¹/ℓ^∞ norms, which do not
                                                 exist over 𝔽_p. So Step 2 describes
                                                 the char-0 SHADOW, not the object at
                                                 its working characteristic — and R44
                                                 says why it must: it is a SIZE
                                                 statement
  3. measurement IS the dynamics    STRESS-      no circularity in the mathematics; a
                                    TESTED       scope limit in the physics. The
                                                 measurement problem is not solved,
                                                 it is ABSENT
  4. the observer's blind spot      COMPLETED    R35's complementary supports + R39.5's
                                                 decidability: observation provably
                                                 cannot reach those rows, and proof
                                                 provably can
  5. the Born rule                  CLOSED as    every configuration here is a SUBSET,
                                    NOT          so every state has UNIFORM amplitude
                                    APPLICABLE   and Born = counting IDENTICALLY. No
                                                 bridge is needed and none is possible:
                                                 the object has no Born-rule content
```

### R48.1 Step 1: the phase is forced, the operation is not — and our object supplies it anyway

The computation is immediate and the draft is right about it: with `(Vf)(x) = ζ^x f(x)` and
`(Uf)(x) = f(x−1)`, `UVf(x) = ζ^{x−1}f(x−1)` and `VUf(x) = ζ^x f(x−1)`, so
`UV = ζ^{−1}·VU`. The phase is not chosen.

> **`[CORRECTION]` But *"noncommutativity is forced, not postulated"* hides a postulate. A
> classical probabilistic system on `ℤ/n` has a domain and a Fourier dual too, and its
> observables — functions on `ℤ/n` — **commute**. The Fourier dual is a *tool* there, not an
> operation. What is forced is the conditional: **IF both the domain shift and the dual shift
> are operations of the system, THEN they cannot commute.** The postulate is that modulation
> is an operation.**
>
> **`[REPAIR, and it is internal — a better argument than the draft's]` For *our* object the
> postulate is discharged by the object itself: the twist (`Rigidity.twist`) is not an added
> observable, it is a **structural map already required by the fold recursion** — the exact
> bilinear convolution of `card_fiber_fold_recursion` is stated in terms of it. So modulation
> is an operation of this system because the *transfer* needs it. **Noncommutativity is forced
> for us, and the reason is the fold, not duality in the abstract.****

### R48.2 Step 2 is archimedean, and that is the same debt harith carries

The draft: *"The finite uncertainty principle (Donoho–Stark) says `|supp f|·|supp f̂| ≥ n`, and
its EQUALITY cases are exactly the (translated, modulated) subgroup-coset indicators — OUR
COMBS."*

> **`[CORRECTION]` The standard proof is `‖f̂‖_∞ ≤ ‖f‖_1 ≤ |supp f|·‖f‖_∞` and
> `‖f‖_∞ ≤ ‖f̂‖_1 ≤ |supp f̂|·‖f̂‖_∞`. **It uses `ℓ¹` and `ℓ^∞` norms, which do not exist over
> `𝔽_p`.** SYNTHESIS §2 already flags exactly this (*"the inequality half is non-algebraic
> (no norm over bare F)"*); the draft's Step 2 drops the flag. So "the crystal is precisely
> the set of minimum-uncertainty states of the finite world" is a statement about the
> **characteristic-zero shadow**, not about the object at its working characteristic.**
>
> **And R44 says why it *must* be archimedean, which turns the correction into a
> structural point:** the uncertainty principle is a **size** statement, and size statements
> live at `∞`. The MDS/Singleton bound — the algebraic statement available over `𝔽_p` — gives
> only the *interval*-spectrum case, and comb spectra are arithmetic progressions of step `d`,
> not intervals (a comb `1_H` has weight `d` against MDS's `n − n/d + 1`, so MDS does not
> apply and does not need to). **The same wall appears twice: the object's uncertainty
> principle and the object's rigidity statement both require the archimedean place.**

**The formalizer item the draft banked stands, with its scope corrected**: the equality
characterization is a `ℂ`-statement about the comb family, and `Isodual`'s already-banked
"comb family DFT-stable under `m ↔ n/m` [THM]" is the algebraic half that *does* transfer.

### R48.3 Step 3: no circularity in the mathematics, a scope limit in the physics

The draft's Step 3 says the measurement problem dissolves because the fold is the only
dynamics. Stress-test, as requested:

```text
   Is "there is no unitary clock" DERIVED or ASSUMED?
      DERIVED, from the fold: T*T = 2·P_even has a half-dimensional kernel, and unitaries
      do not (R35, machine-checked). Also derived: β = log p is REAL and already spent.
   Is "the fold is the only dynamics" DERIVED or CHOSEN?
      CHOSEN — it is the object's definition. Nothing forces a finite crystal to have no
      other evolution; we simply built one that does not.
```

> **`[STRESS-TESTED]` **There is no circularity**: the non-unitarity is a theorem about the
> fold, and the fold is a definition, so the argument is "definition ⟹ theorem", which is
> sound. **But the physics claim is scoped wrongly.** The measurement problem is not
> *dissolved*; it is **absent**, because the model lacks the second (unitary) evolution the
> problem is a conflict between. Real physics has that evolution and this model does not
> reproduce it. **Defensible: "this object has exactly one dynamics and it is dissipative,
> proven." Not defensible: "the measurement problem is solved."** The draft's own R49 entry
> lists this under DISSOLVED; it belongs under *not statable in the model*, which is the same
> category the R49 draft uses for other items and is the honest label.**

### R48.4 Step 4 completes, using this queue

R35: the band is the exact complement of the abelian-HSP measurement support, so the rows
where `harith` lives are rows a Fourier-sampling observer can never output. R39.5: the prize
is **decidable**, hence `Σ₁` both ways, hence provable-if-true in Robinson arithmetic.

> **`[EXACT — completed]` The two halves fit exactly: **observation provably cannot reach the
> open problem's rows, and proof provably can.** The draft's "which is arguably why it is
> open: it is the part of the object that observation cannot reach, only proof can" is upgraded
> from *arguably* to a pair of theorems — one about measurement supports, one about
> `Σ₁`-completeness.**

### R48.5 Step 5: the Born-rule gap closes as NOT APPLICABLE

The draft asks for a counting-to-amplitude bridge or an explicit absence. The honest answer is
neither: the gap does not exist, and the reason is a one-line audit of the object's state
space.

```text
   Every configuration in this corpus is a SUBSET  M ⊆ μ_n  (the census, the fibres, Λ_max,
   the crystal members, the sporadics). Its state is 1_M normalised: amplitude |M|^{−1/2} on
   M and 0 off M — UNIFORM. Hence |amplitude|² = 1/|M| on M and 0 off it, which IS the
   uniform counting measure on the support. And the comb family is closed under the fold
   (pushforward of 1_{aH} is 2·1_{image} if μ_2 ⊆ H, else 1_{image}), so the dynamics never
   leaves the uniform-amplitude regime.
```

> **`[CLOSED — not applicable]` **Born = counting, identically, on the whole of this object's
> state space.** There is nothing to derive: the object's states are exactly the equality
> locus of the Born rule and counting measure. So the flagged "Born-rule gap" is not a gap in
> the model — it is the observation that **the model contains no state on which the two
> differ.**
>
> **And the price must be stated, because it is the real content:** since no non-uniform
> amplitudes are representable, **the object has no Born-rule phenomenology to explain** — no
> interference between unequal amplitudes, no non-trivial probability structure beyond
> counting. The draft's Step 5 called this "the weakest step"; it is not weak, it is **empty**,
> and empty for a reason that also bounds the whole observer programme: *a model whose states
> are all uniform cannot be tested against the one quantum postulate that is about
> non-uniformity.***

### R48.6 What changed

```text
   ADDED  [EXACT] Born = counting identically on this object's entire state space (all
                  configurations are subsets ⟹ uniform amplitude; the fold preserves this)
                  ⟹ the Born-rule gap is NOT APPLICABLE, and the object has no Born-rule
                  content to explain
   ADDED  [EXACT] Donoho–Stark is ARCHIMEDEAN (its proof uses ℓ¹/ℓ^∞), so Step 2 describes
                  the char-0 shadow; MDS does not substitute (comb spectra are progressions,
                  not intervals) — the same archimedean debt harith carries (R44)
   ADDED  [REPAIR] noncommutativity is forced FOR US because the twist is structural to the
                   fold recursion — a stronger and internal argument
   ADDED  [EXACT — completed] Step 4: observation provably cannot reach the open rows (R35)
                  and proof provably can (R39.5)
   CORRECTED      Step 1's "forced, not postulated" (hidden postulate: modulation is an
                  operation); Step 3's category (the measurement problem is ABSENT, not
                  dissolved — the model lacks the conflict, it does not resolve it)
   NOTED          the formalizer's Donoho–Stark equality item stands with char-0 scope
```

**The finding, in one sentence.** The observer derivation survives with two labels corrected
and one gap closed the other way: noncommutativity is forced for *this* object because the
twist is structural to the fold (better than the draft's abstract-duality argument), the
minimum-uncertainty characterisation is an **archimedean** statement and therefore carries the
same debt as `harith` itself, the measurement problem is **absent** rather than dissolved, and
the Born rule needs no bridge because **every state in this corpus has uniform amplitude, so
Born and counting are identically equal** — which closes the flagged gap and simultaneously
bounds the programme, since a model with no non-uniform amplitudes has no Born-rule
phenomenology to account for.


---

## R49 (task #92) — the open-problems survey, re-adjudicated against R39–R48: three rows change category, one row is now SETTLED, one closes as NOT APPLICABLE, and the kill-list grows by two (2026-07-29)

*Adjudication of DEEP's "Open problems and paradoxes the model addresses". Every revision
below is forced by a result landed earlier in this queue, so this round adds no new
mathematics — it is the survey brought into line with what the rounds actually proved. That
is worth a round because the survey is the program's outward-facing claim sheet.*

### R49.0 The revised table

```text
  row                              draft category    R49 verdict
  -------------------------------  ----------------  -----------------------------------
  the measurement problem          DISSOLVED         → NOT STATABLE IN THE MODEL (R48.3):
                                                     the model lacks the conflicting
                                                     unitary evolution; it does not
                                                     resolve the conflict, it has none
  Loschmidt / arrow of time        DISSOLVED         STANDS, same caveat inherited: the
                                                     irreversibility is by construction
  UV divergences / renormalization EXACT ANALOGUE    STANDS, and STRENGTHENED — the
                                                     exact-height filtration is now
                                                     machine-checked (task #88,
                                                     FoldNetwork.lean: depth k iff
                                                     k ≤ v₂(r))
  wave-particle duality            THEOREM           STANDS, and UPGRADED: R43 makes the
                                                     two ends of the tower Pontryagin
                                                     DUAL, so the duality is a theorem
                                                     about limits, not only about levels
  why holography                   DEFINITIONAL      STANDS, and SHARPENED by R43: the
                                                     bulk/boundary relation IS
                                                     compact–discrete duality
  black-hole information           STRUCTURAL        STANDS (the d0/Page numerology stays
                                                     killed; R40 adds a SECOND numerology
                                                     kill at −4.33 bits)
  spin glass without geometry       MEASURED+DIAGNOSED STANDS
  why quasicrystals need continuum  THEOREM          STANDS, and R43 adds the sibling
                                                     statement: the solenoid is the
                                                     archimedean sibling of ℤ₂
  why crypto converged on the same  EXACT            STANDS, and R39.3 sharpens it: the
   primes                                            AIR instance is the same species
                                                     BECAUSE T is a 2-power by design,
                                                     so convergence is not independent
                                                     evidence
  why collision classes unclassified NOVELTY         STANDS (task #65 scan)
  the Born rule                    OUR GAP, named    → NOT APPLICABLE (R48.5): Born =
                                                     counting IDENTICALLY on this
                                                     object's whole state space
  the hierarchy of forces          PENDING R40       → RESOLVED (R40): NOT WELL-POSED —
                                                     every coefficient is 1 and the
                                                     flatness is forced; confinement is
                                                     real, cheap, and the wrong question
  unreasonable effectiveness       SPECULATION       STANDS as speculation, with R47.2's
                                                     correction: half the invoice is a
                                                     theorem for cyclic G, the other
                                                     half quantifies over worlds
  continuum vs discrete            REFRAMED,         → SETTLED (R43): dual(ℤ₂) = ⋃_k
                                   R43 pending        dual(μ_{2^k}), so the completion
                                                      adds NO Fourier mode. The model's
                                                      bet is a THEOREM
```

### R49.1 The three category changes, and why each is an improvement

**(a) The measurement problem: DISSOLVED → NOT STATABLE.** R48.3's stress test passed on the
mathematics and failed on the label. A paradox needs two conflicting evolutions; this model
has one, *proven* (`T*T = 2·P_even`, half-dimensional kernel; `β = log p` real). But "having
one" is a property of our definition, not a resolution of anyone's conflict.

> **`[CATEGORY CHANGE]` The row belongs with "quasicrystals are impossible" — statements the
> model makes *true by structure*, not paradoxes it *resolves*. The defensible sentence is:
> *this object has exactly one dynamics and it is dissipative, proven; the measurement
> problem cannot be posed in it.* **Claiming more invites exactly the criticism the program
> spends its discipline avoiding.****

**(b) The Born rule: OUR GAP → NOT APPLICABLE.** R48.5: every configuration here is a
subset, so every state has uniform amplitude, so `|amplitude|² =` counting measure on the
support **identically**, and the fold preserves the comb family.

> **`[CATEGORY CHANGE]` This is not a gap being closed; it is a gap being **dissolved by
> audit** — with the price stated: the object has no Born-rule phenomenology to explain,
> because non-uniform amplitudes are not representable in it. **Moving it out of "OUR GAP"
> is an honesty gain in both directions**: we owe no derivation, and we can claim no
> derivation.**

**(c) The hierarchy of forces: PENDING → NOT WELL-POSED.** R40: `H(M) = Σ_{r≤q}|1̂_M(r)|²`
gives every band row coefficient exactly `1`, and the flat-shell requirement says the flatness
is *forced*; the only ratio in the object is the `1:1` of `capacity = agr + BulkHamiltonian`.
And the pre-registered numerology died at `−4.33` bits after search.

> **`[CATEGORY CHANGE]` The row moves from "reframed, pending" to a **closed negative**: the
> question is not answered wrongly, it cannot be asked. What the round *did* find — confinement
> as the MDS bound improved by a factor 2 for non-negative coefficients, a char-0 theorem via
> R38's own descent, annealed-dead by 979 kilobits at the prize — belongs in **MODELED
> EXACTLY**, as a new row.**

### R49.2 The row that is now SETTLED, and it is the survey's best outcome

The draft's *"Continuum vs discrete spacetime. [REFRAMED, R43 pending] … The reframed question:
does anything physical live ONLY in the completion? The model's bet is no."*

> **`[SETTLED]` `dual(ℤ₂) = ℤ(2^∞) = ⋃_k dual(μ_{2^k})` — the honest completion's character
> group is exactly the union of the finite ones, so **the completion introduces no new Fourier
> mode**, and since every statement in this corpus is character-theoretic, nothing can live
> only in the completion. **The bet is a theorem.** Two riders: the completion is `ℤ₂`, not the
> solenoid (the seed was wrong by one functor); and the *solenoid* completion WOULD add modes
> (`dual = ℤ[1/2]`, dyadic fractions), so the wrong completion is exactly the one that would
> have manufactured phantom structure. Scope: "no new mode", not "no new topology" —
> connectivity and Haar-measure phenomena of `ℤ₂` have no finite shadow and are also not
> statements this corpus makes.**

### R49.3 Two additions to the kill-list

The draft's final section is "What we explicitly do NOT explain". Two entries join it, both
earned in this queue:

```text
   ADD  We do not explain the FORCE HIERARCHY, and the reason is structural, not empirical:
        the object has no free couplings (every band coefficient is 1, forced) and the only
        ratio it contains is 1:1. Any coupling-ratio match found on our constant pool is
        worth −4.33 bits after search (R40) — the second Page-range kill, after d0's −0.49.
   ADD  We do not — and provably CANNOT — prove vacuum uniqueness by structure alone. By
        R44's strong-approximation prohibition, any proof of harith needs an archimedean size
        input or an exact global evaluation; valuation identities at finite places are ruled
        out as a CLASS (which is why R16.2's relative-norm identity "measured it loses" — it
        could not have won). So the fundamentality claim carries an archimedean debt (R47.5).
```

And one existing kill-list entry gains its sharpest form: *"No complexity floor (R29)"* now
reads **no complexity floor and no independence hazard** — the prize is decidable, hence `Σ₁`
both ways, hence provable-if-true in Robinson arithmetic (R39.5). **A single fixed finite
instance admits neither a complexity lower bound nor an independence result, and the whole
difficulty is proof LENGTH.**

### R49.4 What changed

```text
   CATEGORY  the measurement problem : DISSOLVED → NOT STATABLE IN THE MODEL
   CATEGORY  the Born rule           : OUR GAP → NOT APPLICABLE (dissolved by audit)
   CATEGORY  the force hierarchy      : PENDING → NOT WELL-POSED (closed negative)
   SETTLED   continuum vs discrete    : the model's bet is a THEOREM (R43)
   NEW ROW   confinement as the MDS bound improved by 2 for non-negative coefficients —
             char-0 theorem, measured clean in char p at 12 cells, annealed-dead by
             979 461.5 bits at the prize (MODELED EXACTLY)
   STRENGTHENED  UV/renormalization (exact-height filtration now machine-checked, #88);
                 wave–particle duality and holography (R43's compact–discrete duality);
                 convergent crypto (R39.3 — and the sharpening REDUCES its evidential value)
   KILL-LIST +2  no force hierarchy (structural, plus a −4.33-bit numerology kill);
                 vacuum uniqueness is provably not provable by structure alone
   KILL-LIST sharpened  "no complexity floor" → "no complexity floor AND no independence
                 hazard"; the difficulty is proof LENGTH
```

**The finding, in one sentence.** The survey holds up, and the corrections all run the same
way — three rows move *out* of the flattering category (a paradox we dissolve, a gap we owe, a
question we might yet answer) into precise ones (a paradox we cannot state, a gap that does not
exist, a question that is not well-posed), one row is promoted from a *bet* to a *theorem*
(nothing lives only in the continuum), and the kill-list grows by two — which is the shape of
an honest claim sheet: **the exact rows get sharper and the aspirational rows get retired.**



---

## R50 (task #93) — the particle dictionary: the model has NO FERMIONS, so every matter row dies on one banked theorem; what survives is a purely bosonic spectrum whose mass ladder is the exact inverse of the ramification ladder (2026-07-29)

*Adjudication of DEEP's orchestrator draft "The particle dictionary". Links fetched first:
Wikipedia "Bosonization", "Higgs mechanism", "Gauge boson" (R40 already fetched "Color
confinement" and "Weak interaction"). Arithmetic in `experiments/r50_particle_dictionary.py`
(five cells, exact integer + exact cyclotomic, stdlib only). Inputs used as given per the
handoff: R45's corrected ladder eigenvalue (`+√n`, multiplicity 2), R40's parity and
`harith_conf` results, R42's `e₂(l) = 2^{19−l}`, R43's antichain, R48.5's uniform amplitudes.*

### R50.0 Verdicts

```text
  draft row                      tag          verdict
  -----------------------------  -----------  ------------------------------------------
  Fermions [EXACT]               KILLED       THE ROUND'S FINDING. "Pauli exclusion is the
                                              definition of the configuration space"
                                              conflates HARD-CORE exclusion (multiplicity
                                              ≤ 1, a counting constraint) with FERMI
                                              statistics (an exchange SIGN). Every state
                                              here is 1_M normalised — non-negative
                                              (R48.5) — and the banked odd-sector
                                              vanishing says no antisymmetric lift exists.
                                              The model is hard-core BOSONIC throughout
  → and the row was load-bearing  CASCADE     with no fermions there are no quarks and no
                                              leptons, so the hadron and neutrino rows lose
                                              their constituents and the photon loses the
                                              thing a gauge boson is defined to act on
  Newton identities = bosonization [VOCAB]    a LEVEL SHIFT: in the boson–fermion
                                              correspondence p_r is an OPERATOR on Fock
                                              space; here it is a COORDINATE on
                                              configuration space. And the draft merges two
                                              different maps — occupation↔modes is the DFT
                                              (linear, banked), Newton relates power sums to
                                              the LOCATOR (nonlinear)
  → but one exact by-product      [EXACT]     admissibility ALONE makes the map
                                              nondegenerate: p ≡ 1 mod n ⟹ p > n > q, so
                                              1..q are invertible mod p at EVERY instance
  → and its honest scope           [EXACT]     it inverts in the SPARSE regime (|M| = t ≤ q
                                              is determined by p_1..p_t) and its band-regime
                                              fibres ARE the prize. "Bosonization" names the
                                              problem, it does not attack it
  mass = gcd spectrum             CORRECTED    rowEnergy is a function of (r, A, B); the
                                   + EXTENDED  mode-dependence factorises off as gcd(r,n)
                                               and the configuration-dependence as 2t. NEW:
                                               m_l · e₂(l) = φ(n) = 2^19 identically at all
                                               13 shells — the mass ladder is the EXACT
                                               INVERSE of R42's ramification ladder
  → and the band version's defect  [EXACT]     m_l · g_l = q/2 at l = 0..11 and 2·(q/2) at
                                               l = 12; the cause is that the pattern
                                               g_l = q/2^{l+1} would need g_12 = ½ — the
                                               band's deepest shell is HALF-OCCUPIED. Third
                                               independent appearance of the l = 12 defect
  hadrons = confined blocks        SPLIT       the MECHANISM stands (R40's harith_conf); the
                                               NUMBER is wrong. Minimal singlet size is
                                               min{d : d ∣ m, d > q} (22 cells, exhaustive)
                                               = 8192 at the prize
  → and a forced consequence       [EXACT]     under the chain condition minimal singlets
                                               are 2-POWERS, so BARYONS (3 constituents) are
                                               IMPOSSIBLE; a 3-element singlet occurs
                                               exactly when 3 ∣ m and q = 2. Constituent
                                               number = a residue characteristic of a place
  Higgs = amplitude mode           KILLED      three independent reasons, any one fatal:
                                               no continuous broken symmetry (discrete
                                               vacuum manifold, R42) ⟹ no phase, hence no
                                               amplitude; the order parameter is CONSERVED
                                               (Model B) ⟹ no k = 0 oscillation; and no
                                               non-uniform amplitude is representable (R48.5)
  → what survives                  [EXACT]     a Higgs MECHANISM (the gap exists because the
                                               condensate does) with NO Higgs BOSON
  photon = free angular sector     KILLED      both candidates. (ii) double-books the central
                                               U(1), already spent as ħ = 2π/n; (i) is a
                                               Galois MULTIPLET (2048 states, energy 2t > 0),
                                               i.e. a degenerate level, not a force carrier
  → and a second double-booking    CORRECTED   R54's draft books 2π/n a THIRD time as "the
                                               bare U(1) coupling". Only the ħ reading is
                                               standard; the coupling reading is withdrawn
  neutrino = the odd sector        REPAIRED     the draft's own tension is resolved and the
                                   then VOCAB  resolution has a referent: R39 identified the
                                               odd sector as EXACTLY the AIR constraint
                                               sector at blowup 2, so it is radially sterile
                                               and boundary-ACTIVE. But a mode annihilated
                                               inside one tick does not propagate, and
                                               neutrinos do — the name stays vocabulary
```

### R50.1 The row that fails, and it is the one the draft tagged `[EXACT]`

Source, verbatim: *"A gauge boson is a bosonic elementary particle that acts as the force
carrier for elementary fermions."* The dictionary's whole matter column rests on its
fermion row, and the fermion row is wrong.

The draft: *"The elementary objects are domain points with exclusion built in: our census
objects are SETS (multiplicity ≤ 1). Pauli exclusion is not imposed — it is the definition
of the configuration space."*

> **`[KILL]` Two different things are being merged. **Hard-core exclusion** is a constraint
> on *occupation numbers* (`n_x ∈ {0,1}`) and is indeed definitional here. **Fermi
> statistics** is a property of the *state vector*: exchanging two occupied sites must flip a
> sign. Our states carry no sign. Every configuration in this corpus is a subset `M ⊆ μ_n`
> whose state is `1_M/√|M|` — entries in `{0, |M|^{−1/2}}`, **non-negative** (R48.5's audit,
> banked). A non-negative vector cannot be antisymmetric. **`multiplicity ≤ 1` buys hard-core
> BOSONS, not fermions.****

And this is not a new fact needing a new check — the corpus proved it in another coordinate
system a week earlier and did not connect it: `notes/spin_statistics_no_fermionic_sector.md`
shows the odd component of the governing exponential sum is **identically zero**
(`S(−u,v) = S(u,v)` because `−1 ∈ μ_n`), so *"the irreducibility of `D₃` is not a technical
nuisance — it is the statistics"*. The fold's `ℤ/2`-grading is a **parity grading of
functions**, not an exchange grading of particles: R40 proved the even sector is the one that
is a function ring and R45 proved it is the one with real Fourier eigenvalues — both
statements are about *which half of `F[μ_n]` survives a fold*, and neither is about swapping
two occupied points.

> **`[EXACT]` **The model has no fermionic sector, at three levels: the configuration space
> (non-negative amplitudes), the analytic object (odd component identically 0), and the
> composites (blocks are exact composite bosons, `(−1)^D = +1`, banked).** The right label for
> the elementary objects is **hard-core bosons**, and the right label for the whole dictionary
> is **a bosonic spectrum**.**

**The cascade, stated once so the later sections are not re-litigating it.** With no
fermions: there are no quarks for the hadron row to confine, no leptons for the neutrino row
to be, and — by the source's own definition — nothing for a gauge boson to carry force
between. Sections R50.4, R50.6 and R50.7 therefore adjudicate what those rows *do* contain,
not whether the particle names apply; the names are gone at R50.1.

### R50.2 Bosonization: two different maps, a level shift, and one exact by-product

**Source first.** Bosonization *"is a mathematical procedure by which a system of interacting
fermions in (1+1) dimensions can be transformed to a system of massless, non-interacting
bosons"*, and *"this principle is only valid in one-dimensional systems"*. Our domain is one
dimensional (R41.2: **one** circle with `2^20` points, twenty scales — the tower is a flag,
not a product), so the dimension hypothesis is the one hypothesis we satisfy.

**The draft merges two maps.** It says *"occupation … and modes … and the map between them is
NEWTON'S IDENTITIES"*. There are three descriptions of a configuration, not two:

```text
   occupation      1_M ∈ {0,1}^n                       the set
   modes           p_r(M) = Σ_{a∈M} a^r = 1̂_M(r)       the syndrome        [banked, LINEAR]
   locator         e_k(M) = coefficients of ∏(X−a)      the error locator   [Locator.lean]
```

> **`[CORRECTION]` `occupation ↔ modes` is the **DFT** — `p_r(M) = 1̂_M(r)` is SYNTHESIS §2's
> first banked identity, and it is **linear**. **Newton's identities relate `p` to `e`**, i.e.
> modes ↔ locator, and they are **nonlinear**; in coding terms that step is
> Berlekamp–Massey/Prony, not the Fourier transform. Both maps are real and the draft names
> the wrong one.**

**And the analogy is a level shift, which is why it cannot be a tool.** In the boson–fermion
correspondence `p_r` is an **operator** on Fock space (the current `Σ_i ψ_i ψ*_{i+r}`); here
`p_r` is a **coordinate** on a finite configuration space. `[VOCAB]`. The sharper statement is
that the identification, taken seriously, returns the program's own open problem:

```text
   D(i)   all n modes r = 0..n−1      M ↦ (p_0,…,p_{n−1})   INJECTIVE on subsets
                                      (= the DFT; 256/256 signatures at n = 8, p = 17)
   D(ii)  sparse: |M| = t ≤ q         p_1..p_t determine M among size-t sets   TRUE, t = 1,2,3
   D(iii) band only: r = 1..q         225 signatures for 256 subsets, max fibre 4 —
                                      and the maximal fibre is {∅, μ_4, gμ_4, μ_8}: THE
                                      CRYSTAL FAMILY
```

> **`[EXACT]` The bosonization map is **bijective at full mode count** (it is the DFT) and
> **invertible in the sparse regime** (`t ≤ q` modes recover a `t`-set). Its fibres over the
> band `r = 1..q` are exactly the list-decoding fibres, and at `n = 8` the maximal fibre *is*
> the comb family. **So "the map between occupation and modes is bosonization" is a
> restatement of the syndrome map, whose fibre sizes are `Λ_max`. The frame names the prize;
> it supplies nothing to attack it with — and the smallest cell already shows the crystal
> sitting in the maximal fibre.****

**The one by-product that is exact, forced, and new.** Newton's identities carry the factor
`k` (`k·e_k = Σ_{i<k}(−1)^i e_i p_{k−i}`), so inverting them needs `1,…,q` invertible in the
coefficient field.

> **`[EXACT]` **Admissibility alone guarantees it.** `p ≡ 1 mod n` with `p` prime forces
> `p ≥ n+1 > n > q` for any band inside the domain, so every `k ≤ q` is invertible mod `p` at
> **every instance of the family** — no cell can fail, and the check is a one-line consequence
> of the domain condition rather than a numerical accident (verified at `v = 4, 8, 16, 20`
> against the least admissible prime in each case). **The condition that makes the crystal
> exist is the same condition that makes its bosonization nondegenerate.**

### R50.3 The mass ladder is the exact inverse of the ramification ladder

**First, a correction of type.** `NormBound.rowEnergy n r A B` is a function of the *row* and
the *configuration*. R35.2 gives `rowEnergy(r) ≤ gcd(r,n)·2t` with equality at block
configurations, and `rowEnergy_coprime` gives `= 2t` exactly at the 2048 coprime rows.

> **`[CORRECTED]` So "mass = the gcd spectrum" is right about the mode-dependence and silent
> about the rest: **the mass FACTORISES**, `m = gcd(r,n) · 2t`, into a **mode label**
> `gcd(r,n) = 2^{v₂(r)}` and a **configuration weight** `2t`. Both factors are exact at the two
> ends (coprime rows: `gcd = 1`; block configurations: equality in the bound). The draft's
> `m_r ∝ 2^{v₂(r)}` is the mode factor, correctly identified, with the proportionality constant
> named.**

**And now the new identity.** Put the mass ladder next to R42.1's ramification ladder
`e₂(l) = φ(n/2^l) = 2^{19−l}` (the number of conjugates of the shell-`l` dyadic row, = the
ramification degree of the place 2 in that row's cyclotomic subfield):

```text
   l :  0      1      2   …    10     11     12
  m_l :  1      2      4   …  1024   2048   4096          (= gcd(r,n) at r = 2^l)
  e₂  : 524288 262144 131072 … 512   256    128          (= φ(n/2^l))
  ---------------------------------------------------------------------------
  m_l · e₂(l) = 2^19 = φ(n)   at EVERY one of the 13 shells, no exceptions
```

> **`[EXACT]` **`m_l · e₂(l) = φ(n)` identically, `l = 0..12`: the mass ladder is the exact
> multiplicative inverse of the ramification ladder.** Heavy modes are the tamely ramified
> ones; light modes are the wildly ramified ones. This is R42.1's *"the estimate is worst
> exactly where the arithmetic is TAMEST"* with its mechanism supplied: **depth removes
> ramification and adds mass at exactly the same rate**, because both are powers of 2 with
> opposite signs of exponent and the total is pinned by `φ(n)`. It is defect-free, which the
> band-count identity of R42.2 is not.**

**Why the band version has a defect, resolved.** The band multiplicities are
`g_l = #{r ≤ q : v₂(r) = l}` (`= dyadicMult(q,l)`), and `m_l·g_l = q/2 = 2048` at
`l = 0..11` but `= 4096` at `l = 12`.

> **`[EXACT]` The pattern is `g_l = q/2^{l+1}`, which at `l = 12` demands `g_12 = ½`. **The
> band's deepest shell is HALF-OCCUPIED** — `r = 4096` is in the band and its next odd
> multiple `3·4096 = 12288` is not — so the count rounds `½ ↑ 1` and the sum rule doubles.
> This is the same single defect as R42.2's `e₂(12) = 128` against `256·g_12`, and the same
> place R37 collected its `+1` bit; **the third independent appearance, and the first with a
> stated cause: it is a rounding artifact of the band window, not an arithmetic fact.** Note
> the honest scope: `l = 11` is *also* band-truncated (`3·2048 = 6144 > q`) yet shows no
> defect, because there `m_l = 2048 = q/2` makes the product right by coincidence — so the
> defect is specific to the last shell, and the `l = 11` singleton orbit is a different
> phenomenon (R38.5).**

**Priced against physics, once.** Thirteen levels spaced by powers of 2 span a ratio `2^12`;
the observed fermion mass range spans `~10^12`. No match is claimed, and by R50.1 there are no
fermions to match. **Bit-gain toward the prize: 0.0000** — the identity's value is internal
(it explains R42's defect), not evidential.

### R50.4 Hadrons: the confinement mechanism stands, the constituent NUMBER is forced, and 3 is impossible here

R40 banked the mechanism: `harith_conf` says no nonempty band-neutral `S` has `|S| < D`, i.e.
*no colour-neutral singlet smaller than a block* — the MDS/Singleton bound `q+1` improved to
`2q` for non-negative coefficients, a char-0 theorem via R38's descent, 0 counterexamples in
12 exhaustive char-`p` cells. R50 does not re-derive it. What R50 measures is the **size**.

Exhaustive char-0 search (cyclotomic-polynomial divisibility, so exact), 22 cells:

```text
   minimal |S| with Σ_{a∈S} ζ_m^{ra} = 0 for all r = 1..q   =   min{ d : d ∣ m , d > q }
   confirmed in 22/22 cells (m = 6..36, q = 1..4), no exceptions
```

| `m` | `q` | min singlet | | `m` | `q` | min singlet |
|---|---|---|---|---|---|---|
| 8 | 2 | 4 | | 12 | 2 | **3** |
| 16 | 4 | 8 | | 6 | 2 | **3** |
| 32 | 4 | 8 | | 9, 15, 18, 24 | 2 | **3** |
| 12 | 4 | 6 | | 30 | 4 | 5 |

> **`[EXACT]` Under the **chain condition** (`m` a 2-power) the minimal singlet is
> `d0(q) =` the least 2-power exceeding `q` — **always a power of 2**, hence `8192` at the
> prize. So the dictionary's minimal composite has **8192 constituents**, and "hadron" is the
> wrong noun: physical hadrons have 2 or 3. The correct noun is R40's own — the **minimal
> neutral cluster** — and its size is an instance parameter.**
>
> **`[EXACT — and this is the forced consequence]` A **3-constituent** minimal singlet exists
> **exactly** when `3 ∣ m` and `q = 2` (all six witnesses found have `3 ∣ m`; none has
> `q ≠ 2`). Since the chain condition forces `m` to be a prime power, **baryon-like singlets
> are impossible in any chain-condition instance** and require a domain with a place at 3.
> **The number of constituents of a minimal composite is a residue characteristic of a place
> of the domain** — so R43's antichain (`m = 12, q = 2` → scales `{3,4}`) is exactly the
> smallest instance with mesons *and* baryons in one domain. This is the first time R43's
> multi-place structure has produced a statement about the object's composites rather than
> about `d0`'s type.**

`harith_conf` is unaffected and its char-`p` status is unchanged; the above is char-0
combinatorics about sizes, and the annealed margin `−979 461.5` bits (R40.2) still says the
whole angle is cheap.

### R50.5 Higgs: the mechanism is there, the boson is not

Source, verbatim: *"the field must have a phase (also referred to as 'to be charged'). In order
for a scalar field Φ to have a phase, it must be complex"*; the vacuum manifold is *"the circle
of points where the magnitude of ϕ is Φ"*; and *"Spontaneously broken continuous symmetries
(normally) produce massless excitations."* An amplitude ("Higgs") mode is the **radial**
direction of that circle. Three independent facts of this object each remove it:

```text
   (1) the vacuum manifold is FINITE and DISCRETE — C(127,64) members, π_k = 0 for k ≥ 1
       (R42.4). There is no circle of minima, hence no radial direction, hence no
       amplitude/phase split, hence also NO GOLDSTONE MODE
   (2) the order parameter is CONSERVED (Model B, banked) — a conserved density has no
       k = 0 oscillation at all; its fluctuations are diffusive
   (3) no non-uniform amplitude is REPRESENTABLE (R48.5): every state is 1_M normalised,
       so an "amplitude fluctuation" has no state to be
```

> **`[KILL]` **The Higgs boson of this model does not exist**, and the kill is triple —
> geometric (no continuous symmetry to break), dynamical (conserved order parameter), and
> kinematic (no non-uniform states). The draft's *"Condensed-matter physics calls the amplitude
> oscillation of an order parameter the Higgs mode — literally"* is true of a complex order
> parameter with a `U(1)`; ours is a **real, conserved, discretely-valued** condensate
> fraction.**
>
> **`[EXACT — what survives]` The **mechanism** survives intact and is banked: the gap exists
> *because* the condensate exists (the anchoring gap; the support gap of the condensed-matter
> face). So the honest sentence is **"a Higgs mechanism without a Higgs boson"** — mass
> generation by condensation, with no amplitude excitation to quantise. And the vev row of
> DEEP's constants map (*"Higgs vev ↔ condensate fraction 63/63.5"*) is unaffected: a vev is
> a value, not a mode.**

### R50.6 Photon: both candidates die, and one constant is booked three times

**Candidate (ii), the central `U(1)`.** DEEP's constants map already assigns it: *"Planck
constant ħ | the Weyl commutator phase `2π/n`"* — which is the standard reading (the
noncommutativity parameter `θ` of the quantum/fuzzy torus, `UV = e^{2πi/n}VU`, is the object
that plays `ħ`).

> **`[KILL]` The central `U(1)` is **already spent**. Assigning it to the photon as well is a
> double-booking of one number in one model. And there is a third booking: R54's draft says
> *"The model's bare `U(1)` coupling is forced: the elementary Weyl commutator phase `2π/n`"*.
> **One phase cannot be `ħ`, the photon, and the coupling.** Only the `ħ` reading has a
> standard referent; **the coupling reading is withdrawn** (a gauge coupling is the phase of a
> Wilson line per unit flux, not the commutator of the two Weyl generators), which weakens
> R54's row (c) — the *log running* argument there does not depend on it and stands.**

**Candidate (i), the 2048 coprime rows.** They are the Galois orbit of row 1, with
`rowEnergy = 2t` exactly (`rowEnergy_coprime`) and `gcd = 1` — the lightest rung of R50.3's
ladder.

> **`[KILL]` A single Galois orbit with exactly equal energies is a **degenerate level** — a
> symmetry multiplet — and R40.3 already settled that Galois is a *symmetry*, not an
> interaction: *"a symmetry has no coupling and cannot be one side of a hierarchy"*. Three
> further mismatches, each fatal on its own: the sector is **not massless** (`2t > 0`; the only
> zero mode is `r = 0`, which is `|M|` = the conserved charge, excluded from the band); it has
> **2048 states**, not 2 polarisations; and the source defines a gauge boson as *"the force
> carrier for elementary fermions"* — **R50.1 removed the fermions.** There is no connection,
> no local gauge symmetry (R40.5: one interaction, one symmetry, every coefficient `1`), and
> hence no gauge field.**
>
> **`[VERDICT]` **The model has no photon.** What it has is a flat 2048-fold degenerate lowest
> mass level, which is a statement about the Galois action and is banked as such.**

### R50.7 Neutrino: the tension is real, the repair has a theorem behind it, and the name still does not fit

The draft flags its own problem: *"'killed by the fold' may be too sterile"*, and proposes
boundary-only interaction. That proposal has an exact referent this queue produced.

> **`[REPAIR]` The odd sector is **not** sterile. R39.7: *at blowup 2 the constraint sector =
> the ODD sector R35's fold discards.* So the anti-symmetric half is precisely where a STARK's
> **AIR constraints** live — it carries the computation's constraint content, is invisible to
> the radial channel, and is exactly what boundary verification reads. The draft's guessed
> resolution ("interacts only at the boundary") is the right one and it is a theorem-adjacent
> statement, not a hope. Add R45's spectral coordinate: the odd sector is the span of the
> Fourier operator's **imaginary** eigenvectors (`±i√n`), and R40's algebraic one: it is the
> sector that is **not a function ring** (no unit). One sector, four exact descriptions.**
>
> **`[VOCAB]` The particle name still does not fit, for a reason the repair sharpens: this
> sector is annihilated **within one tick** (`T*T = 2·P_even`, R35). A mode with a lifetime of
> less than one fold does not propagate; neutrinos cross galaxies. And by R50.1 there is no
> lepton to be. Keep the exact content, drop the noun.**

Consistency check with R45's correction, since the handoff flagged it as a required input: the
ladder kernel sits in `E_{+√n}` with multiplicity 2 (R45.3), i.e. **in the even sector** — so
the ladder excitations are on the surviving side and are *not* in the "neutrino" sector. Had
the kernel carried `−√n` as R15.4 originally recorded, it would still be even; had it carried
`±i√n` it would have been odd and this section would contradict R45.2. It does not.

### R50.8 What changed

```text
   ADDED  [EXACT] the model has NO FERMIONIC SECTOR, at three levels: non-negative
                  amplitudes (R48.5), the odd component of the governing sum identically 0
                  (banked note), composites are exact bosons ((−1)^D = +1). multiplicity ≤ 1
                  is HARD-CORE exclusion, not Fermi statistics
   ADDED  [EXACT] m_l · e₂(l) = φ(n) = 2^19 identically at all 13 shells — the mass ladder
                  is the exact multiplicative INVERSE of R42's ramification ladder; heavy
                  = tamely ramified, which supplies the mechanism for R42.1's observation
   ADDED  [EXACT] the band sum rule m_l · g_l = q/2 and its UNIQUE defect at l = 12, with
                  the cause named: the pattern demands g_12 = ½, so the band's deepest
                  shell is HALF-OCCUPIED and the count rounds up. Third appearance of the
                  l = 12 defect, first with a cause
   ADDED  [EXACT] minimal band-neutral singlet size = min{d : d ∣ m, d > q}, exhaustive in
                  22 cells; 2-power under the chain condition (8192 at the prize)
   ADDED  [EXACT] 3-constituent singlets exist exactly when 3 ∣ m and q = 2 ⟹ BARYONS ARE
                  IMPOSSIBLE in any chain-condition instance; constituent number is a
                  residue characteristic of a place (first composite-level consequence of
                  R43's antichain)
   ADDED  [EXACT] admissibility alone makes Newton's identities invertible: p ≡ 1 mod n ⟹
                  p > n > q, so 1..q are invertible mod p at every instance
   ADDED  [EXACT] the bosonization map is bijective at full mode count (= the DFT) and
                  invertible in the sparse regime (t ≤ q modes recover a t-set); its
                  band-regime fibres ARE Λ_max, and at n = 8 the maximal fibre is the comb
                  family. The frame names the prize and supplies no attack
   ADDED  [EXACT] rowEnergy factorises: mass = gcd(r,n) · 2t = (mode label)(configuration
                  weight), exact at both ends
   KILLED         the fermion row (the draft's only [EXACT]-tagged matter row)
   KILLED         Higgs = amplitude mode, on three independent grounds; what survives is a
                  Higgs MECHANISM with no Higgs BOSON
   KILLED         both photon candidates; the model has no photon (no connection, no local
                  gauge symmetry, and by R50.1 no fermions for a carrier to serve)
   CORRECTED      "occupation ↔ modes = Newton's identities": that map is the DFT (linear,
                  banked); Newton relates modes ↔ LOCATOR (nonlinear = Berlekamp–Massey)
   CORRECTED      2π/n is booked three times (ħ, photon, bare U(1) coupling) — only the ħ
                  reading has a referent; the coupling reading is WITHDRAWN (weakens R54's
                  row (c) premise; the log-running argument itself stands)
   CORRECTED      "hadron" as a noun: the object is the minimal neutral cluster and its size
                  is 8192 at the prize
   REPAIRED       the neutrino tension: the odd sector is R39's AIR CONSTRAINT sector at
                  blowup 2 — radially sterile, boundary-active — with the name kept [VOCAB]
   [VOCAB]        bosonization: a level shift (operator vs coordinate); the 1-D hypothesis
                  is the one hypothesis we satisfy (R41.2: one circle, twenty scales)
```

**The finding, in one sentence.** The particle dictionary has exactly one row tagged `[EXACT]`
in the matter column and that row is the one that fails — `multiplicity ≤ 1` is hard-core
exclusion, not Fermi statistics, and this object provably has **no fermionic sector** (its
states are non-negative, its governing sum's odd part vanishes identically, its composites are
exact bosons) — so the quark, lepton and force-carrier rows lose their referents at once; what
is left is a purely bosonic spectrum, and it is sharper than the draft: the mass ladder is the
**exact multiplicative inverse of the ramification ladder** (`m_l·e₂(l) = φ(n)` at all 13
shells, which explains why the estimate is worst where the arithmetic is tamest), the band's
version of that sum rule has its one defect at `l = 12` because **the band's deepest shell is
half-occupied** (third sighting, first cause), the minimal neutral cluster has `min{d ∣ m,
d > q}` constituents so **baryon-sized singlets require a place at 3** and are impossible under
the chain condition, and the Higgs and photon rows close as *mechanism without boson* and *no
photon at all*.


---

## R51 (task #94) — the dark sector as accounting artifacts: dark matter's premise died at R50, dark energy has the WRONG SIGN, the cosmic coincidence is `1/c` (exact iff `p` is a Fermat prime), and the constant taxonomy DERIVES R54's form restriction (2026-07-29)

*Adjudication of DEEP's "Dark matter, dark energy, and the universe prime" under the user's
recorded steer (artifacts first, exotic entries only as fallback; dark energy DEMOTED, the `Λ`
rows non-load-bearing) and pre-registered correction (a) (the place set is `{2, p, ∞}`; the
constant taxonomy is the adelic place split). Arithmetic in `experiments/r51_dark_sector.py`.*

### R51.0 Verdicts

```text
  draft item                        tag         verdict
  --------------------------------  ----------  ------------------------------------------
  dark matter = the dyadic sector   PREMISE     the draft derives it from "the modes that
                                    GONE        do NOT couple to the photon" — and R50.6
                                                killed the photon. With no photon there is
                                                no coupling for anything to lack
  → the artifact reading             PRICED AT   the honest statement survives and is worth
    (user steer, adopted)            ZERO        nothing quantitatively: the model's
                                                structureless fraction is 1 to a MILLION
                                                bits (1 − 2^{−1048396}) against the
                                                measured 0.84. Ratio dark:visible is
                                                2^1048396 : 1 vs 5.5 : 1
  → and "dark" is misattributed      CORRECTED   the corpus's one exact invisibility theorem
                                                (R35's HSP measurement-support
                                                complementarity) is about the WHOLE band,
                                                not its dyadic part
  → pick / merge / kill              KILLED      the two candidates (dyadic MODES, sporadic
                                    BOTH        CONFIGURATIONS) live at different levels
                                                and neither is dark matter
  dark energy = the n/2 capacity     KILLED,     not merely demoted: THE SIGN IS WRONG. The
   term                              structurally model's only dynamical radial flow
                                                CONTRACTS (n → n/2 per tick, arrow fixed by
                                                dissipation), and Λ drives accelerated
                                                EXPANSION. No free parameter can flip it
  → what n/2 actually is             [EXACT]     an additive state-independent normalisation
                                                in a conservation law — a constant of
                                                integration, not an energy density
  "Λ small = square-root             KILLED      it invokes exactly the mechanism the
   cancellation"                                 program GATED: at the prize |μ_n| = 2^20 vs
                                                √p = 2^128, so the Weil scale is 108 bits
                                                WORSE than trivial and never binds. And
                                                ε* = p^{−1/2} is the BIRTHDAY scale (banked
                                                as √|F|), not a cancellation scale
  Λ·S ≈ 1 "FORCED by both being      CORRECTED   Λ·S = n/p = 1/c EXACTLY, where p = 1 + c·n.
   powers of the same p"                         Not forced — EQUIVALENT to the cofactor
                                                being O(1). And Λ·S = 1 exactly iff c = 1
                                                iff p is a FERMAT prime: v ∈ {1,2,4,8,16}
                                                only. At v = 405, Λ·S = 1/24
  the universe prime is a CLASS      SHARPENED   sharper than the draft: every p-dependent
                                                constant in the corpus is a function of
                                                log p ALONE, so the PRIME IS UNOBSERVABLE
                                                in the model — the datum is one real number
  the constant taxonomy             [EXACT]     THE ROUND'S POSITIVE RESULT. Correction (a)
                                                applied: every constant factors as
                                                (dyadic) × (rational in log p) × (Γ/π), i.e.
                                                as a product of LOCAL FACTORS at {2, p, ∞} —
                                                which IS R54's form restriction, so the
                                                restriction is DERIVED, not observed
  self-verification / fine-tuning    ALREADY     the same world-quantifying argument R47.2
   as observer selection             ADJUDICATED already ruled not-mathematics-as-stated
```

### R51.1 The dark-matter row loses its premise, and the artifact reading prices at zero

**The premise.** The draft: *"In the particle dictionary the photon is the free angular sector
(coprime rows). The modes that do NOT couple to it are the high-`v₂` (dyadic) modes … angularly
DARK."* R50.6 killed both photon candidates — the central `U(1)` is already spent as `ħ`, and
the coprime rows are a Galois multiplet with `rowEnergy = 2t > 0` and no connection anywhere in
the model.

> **`[PREMISE GONE]` "Dark" means *does not couple to the electromagnetic field*. This model has
> no electromagnetic field, so nothing in it can be dark in that sense. The row cannot be
> repaired by choosing the other photon candidate, because both are gone.**

**The artifact reading, adopted per the steer, and priced.** What survives without the photon is
the measured statement: the sporadic (non-block) fraction dominates the state count while the
extremal structure is crystalline. Quantified at the prize radius:

```text
   configurations at the prize radius   log₂ C(2^20, 520192)  =  1 048 519.5195
   the anchored crystalline family      log₂ C(127, 64)       =        123.1711
   model structured fraction                                  =  2^{−1 048 396.3}
   model dark:visible ratio                                   =  2^{1 048 396} : 1
   OBSERVED dark:visible (Ω_c : Ω_b)                          =           5.5 : 1
```

> **`[PRICED AT ZERO]` The model's structureless fraction is `1` to a million bits; the measured
> dark fraction of matter is `0.84`. **There is no quantitative identification and there cannot
> be one** — the model's answer is not 0.84-shaped, it is 1-shaped. And the qualitative residue
> ("entropy is dominated by structureless configurations while the extremal ones are ordered")
> is a property of *every* statistical model with a small ordered sector; it discriminates
> nothing. The user's steer is confirmed by arithmetic: the dark-matter entry is bookkeeping,
> and the bookkeeping is uninformative.**

**And one correction inside the artifact reading.** The draft calls the dyadic sector
"angularly dark — visible only through the radial/bulk channel".

> **`[CORRECTED]` The corpus has exactly one *theorem* about invisibility, and it is R35's: the
> band `R` is the exact complement of the abelian-HSP measurement support (`R ∩ H^⊥ = ∅`), so
> **the rows a Fourier-sampling observer can never output are the whole band, not its dyadic
> part.** The dyadic sub-sector's peculiarity is different and already named: singleton Galois
> orbits at `l = 11, 12` (R38.5), i.e. no *angular averaging*, which is a statement about
> available estimates, not about visibility. Two distinct facts; the draft merges them and
> assigns the theorem to the wrong sector.**

**Pick, merge, or kill — the draft's own instruction.** The two candidates are *dyadic modes*
(objects in `Ĝ`, indexed by `r`) and *sporadic configurations* (objects in `2^{μ_n}`, indexed by
`M`). `[KILL both]`: they are not the same kind of object, no map between them is proposed, and
neither is dark matter. What each *is* remains banked (R35.2's stratification; the census's
`sporadic_frac → 1`).

### R51.2 Dark energy: the sign is wrong, which is stronger than demoted

The user's steer demotes dark energy. The arithmetic goes further, and it is worth stating
because a demotion invites later revival.

```text
   the model's radial dynamics :  fold, n → n/2, ONE tick per shell, 20 ticks total
   its arrow of time           :  fixed by dissipation (T*T = 2·P_even, half-dim kernel);
                                  R52's "time is v₂" makes the tick count the clock
   ⟹ the model's spatial extent HALVES per tick — a monotone CONTRACTION
   a cosmological constant     :  drives accelerated EXPANSION
```

> **`[KILLED, structurally]` The model's one dynamical radial flow runs the wrong way, and there
> is no free parameter to flip it: the fold is `x ↦ x²` and its direction is the direction in
> which the map is defined. Reading the tower upward (R43's `lim→ = ℤ(2^∞)`) is a *duality*, not
> a dynamics — R43 was explicit that the boundary colimit is the dual object, not a time
> evolution. **So the model does not have a demoted dark-energy candidate; it has none.**
> Recorded so the row cannot be revived by a later section that forgets the arrow.**
>
> **`[EXACT — what the `n/2` term is]` In `capacity = agr + BulkHamiltonian` with
> `capacity = n/2 + |Both|`, the `n/2` is a state-independent additive constant in an exact
> accounting identity — **a constant of integration**. Calling it a vacuum energy density
> requires a volume, a density and a stress tensor, none of which exist here. The identity
> itself is machine-checked and untouched.**

**And the smallness argument dies on the program's own gate.** The draft: *"The model's small
parameter is `ε* = 2^{−128} = p^{−1/2}`: the square-root cancellation scale (Weil/GM) of the
universe prime … 'the cosmological constant is small' and 'character sums exhibit square-root
cancellation' are the same sentence."*

> **`[KILL]` Two errors, and the second is self-inflicted. (i) `ε* = p^{−1/2}` is banked as the
> **BIRTHDAY** scale — SYNTHESIS §1: *"The budget is the square root of the field … the prize
> asks whether a ball can hold the birthday number of `F`"* — not as a cancellation scale.
> (ii) The Weil/square-root scale is the one scale this program has *proved* never binds:
> SYNTHESIS §3's **108-bit gate**, `|μ_n| = 2^20` against `√p = 2^128`, *"trivial beats Weil;
> all analytic seeds gated"*. **So the explanation invokes a mechanism the corpus proved
> vacuous, to explain a smallness that is a definition** (`Λ = p^{−1}` is small because `p` is
> large, and `p`'s size is an input via `log₂p = n/q`). Zero content, and the specific decoration
> chosen is the inapplicable one.**

### R51.3 The cosmic coincidence, computed: `Λ·S = 1/c`, and it is exact only at Fermat primes

The draft asserts *"the cosmic coincidence `Λ·S ≈ 1` (in-model FORCED: both are powers of the
same `p`)"*. With the map's own assignments `Λ = p^{−1}`, `S = n`, and admissibility
`p = 1 + c·n`:

```text
   Λ · S  =  n/p  =  n/(1 + c·n)  =  1/c   exactly (to the precision n ≫ 1)

     v      least admissible c        Λ·S       log₂(Λ·S)
     8              1                 1/1        0.0000     ← Fermat prime 257
    16              1                 1/1        0.0000     ← Fermat prime 65537
    20              7                 1/7       −2.8074
    32             18                 1/18      −4.1699
    64             12                 1/12      −3.5850
   128             21                 1/21      −4.3923
   202            135                 1/135     −7.0768
   405             24                 1/24      −4.5850     ← R53's p = 3·2^408+1 = 1+24·2^405
```

> **`[CORRECTION, exact]` The coincidence is **not forced**. `Λ·S = 1/c` is an identity, and
> `c > 1` for almost every admissible instance, so `Λ·S ≈ 1` is **equivalent to the cofactor
> being `O(1)`** — i.e. to `p` being a least-admissible, Proth-shaped prime. Sharper:
> **`Λ·S = 1` EXACTLY iff `c = 1` iff `p = 2^v + 1` is a FERMAT prime**, which happens at
> `v ∈ {1,2,4,8,16}` and (conjecturally) nowhere else. So in this model the cosmic coincidence
> can be exact only on domains of at most `2^16` points, and at cosmological scale it is off by
> the cofactor — `1/24` at `v = 405`, which is R53's own prime read as a coincidence defect.
> **The draft's `FORCED` is withdrawn and replaced by an identity plus an arithmetic condition
> on the prime.****

This also pre-empts R53's flagged curiosity: the "least-prime excess" and the coincidence defect
are the *same* number `c`, so they are one item, not two, and R53 should price them jointly.

### R51.4 The round's positive result: the constant taxonomy IS the three-place split, and it DERIVES R54's form restriction

Correction (a) says the place set is `{2, p, ∞}` and the taxonomy is the adelic place split
(R44.3 placed two of the three: `√n` finite, `√π = Γ(1/2)` archimedean). Carrying it out on the
whole pool:

| constant | value | place 2 | place `p` | place `∞` |
|---|---|---|---|---|
| `n`, `q`, `D`, `B`, `d0`, `v`, `e₂(l)` | `2^20`… | powers of 2 | — | — |
| `63.5 = (B−1)/2` | 63.5 | dyadic rational | — | — |
| `log₂p` | 256 | — | `log₂p` | — |
| `T = 1/log p` | 0.0056355 | — | `1/log p` | — |
| `ε* = p^{−1/2}` | `2^{−128}` | — | `p^{−1/2}` | — |
| budget `q·log₂p` | `2^20` | `2^12` | `log₂p` | — |
| `16√π` | 28.3593 | `2^4` | — | `Γ(1/2)` |
| sliver `1 + ½log₂(πB/2)` | 4.82575 | `B = 2^7` | — | `π` (Gamma) |

Checked numerically: `16√π = 2^4·Γ(1/2)` and `= 2√(πB/2)` at `B = 128`, both to `10^{−12}`.

> **`[EXACT]` **Every constant in the corpus's pool is a product of local factors at the three
> places**: a dyadic rational at 2, a rational function of `log p` at `p`, and a `Γ`/`π`-type
> factor at `∞`. Two constants are genuinely *mixed* and both mix exactly two places — the
> budget (`2 × p`) and `16√π` (`2 × ∞`) — and no constant needs a factor outside the three.
>
> **The consequence is the round's real output.** R54's draft states as its *"genuine
> falsifiable content"* a **FORM RESTRICTION**: *"dyadic rationals …, ratios involving `log₂p`
> …, and small closed-form algebraic-transcendental constants (`16√π = √(256π)`)"*. That is not
> three empirical categories — **it is the list of local factors at `{2, p, ∞}`, and the
> restriction is therefore DERIVED from the place structure R42/R44 established, not observed on
> a pool.** Upgrade for R54: the form restriction is a *theorem-shaped* statement about the
> problem's places, so its falsifier sharpens to *"a fundamental dimensionless constant that does
> not factor over the three places"*, and the model's own constants are a check of it rather than
> its evidence.**

**And this explains the measured `26/26` universality one level deeper than R44 did.** R44 said
an archimedean local factor cannot see `p`. The three-place version says more: the geometric
constants are **place-2** factors, and the reason they are `p`-independent is that they are local
at a *different place*. Universality is not a measurement about primes; it is the definition of
locality, and the census verified it 26 times.

### R51.5 The prime is unobservable: only `log₂p` enters

The draft's *"our universe prime is any `p ≡ 1 mod 2^20` of exactly 256 bits — the class, not an
individual"* is right and understated. Evaluating every `p`-dependent constant of the corpus at
four admissible primes `p ≡ 1 mod 2^20` (7340033, 13631489, 23068673, 26214401):

```text
   T = 1/log p , ε* = p^{−1/2} , budget = q·log₂p , the sliver's 2^128 target
   — every one is a function of  log p  ALONE
   and no structural constant (n, q, D, B, d0, dyadicMult, 13 shells, crystal fraction,
   63.5, 16√π) appears in the list at all
```

> **`[EXACT]` **The prime is unobservable in the model**: nothing in the corpus distinguishes two
> admissible primes of the same size. The "universe prime" is not a class of primes carrying
> structural information — it is **one real number, `log₂p = 256`**, and the class is the fibre
> of the map `p ↦ log₂p` over it. This is the strongest form of the draft's point and it makes
> the R53 computation's status precise: exhibiting the least admissible prime pins a
> *representative*, and by this statement the representative carries no model content beyond its
> size (which R53's own scope note already says — now with a reason).**

**On the self-verification/fine-tuning argument.** The draft closes with *"a universe that
verifies itself sits at the point where verification has exactly zero slack; the 'fine-tuning
problem' is observer-selection by self-verification"*, tagged `[ARGUMENT]`.

> **`[ALREADY ADJUDICATED]` This is R33's invoice quantified over worlds, and R47.2 ruled on it:
> *"That sentence quantifies over worlds, and R29's single-instance discipline applies to it as
> much as to `Λ_max`."* No new verdict; the tag `[ARGUMENT]` is correct and the argument is not
> mathematics as stated. What *is* a theorem is the tuning identity `q·log₂p = n` itself, now
> resolved into thirteen per-shell parts (R42.2).**

### R51.6 What changed

```text
   ADDED  [EXACT] the constant taxonomy IS the three-place split {2, p, ∞}: every constant
                  factors as (dyadic) × (rational in log p) × (Γ/π), with exactly two mixed
                  constants (the budget: 2×p; 16√π = 2^4·Γ(1/2): 2×∞) and none needing a
                  fourth kind — so R54's FORM RESTRICTION is DERIVED, not observed
   ADDED  [EXACT] 26/26 p-universality = the geometric constants are local at the place 2, so
                  their p-independence is the definition of locality (one level deeper than
                  R44.3's archimedean version)
   ADDED  [EXACT] Λ·S = n/p = 1/c exactly, where p = 1 + c·n: the cosmic coincidence is a
                  SMALLNESS CONDITION ON THE COFACTOR, not forced
   ADDED  [EXACT] Λ·S = 1 exactly ⟺ c = 1 ⟺ p is a FERMAT prime ⟺ v ∈ {1,2,4,8,16} — the
                  coincidence can be exact only on domains of ≤ 2^16 points; 1/24 at v = 405
   ADDED  [EXACT] every p-dependent constant is a function of log p ALONE, so the PRIME IS
                  UNOBSERVABLE: the universe-prime datum is one real number, log₂p = 256
   ADDED  MEASURED the model's structureless fraction at the prize radius is 1 − 2^{−1048396}
                  against the observed dark:visible 5.5 : 1 — the dark-matter identification
                  is not merely unproven, it is the wrong SHAPE
   KILLED         dark matter as an entry: its premise ("does not couple to the photon") died
                  with R50.6's photon; both candidates killed, at different levels
   KILLED         dark energy as an entry: THE SIGN IS WRONG (the model's radial dynamics
                  contracts, one halving per tick, arrow fixed by dissipation) — stronger than
                  the user's demotion, and recorded so the row cannot be revived
   KILLED         "Λ is small by square-root cancellation": ε* is the BIRTHDAY scale (banked),
                  and the Weil scale is the program's own 108-bit gate — 108 bits worse than
                  trivial, never binds
   CORRECTED      "angularly dark": the corpus's one invisibility theorem (R35's HSP support
                  complementarity) is about the WHOLE band, not the dyadic sub-sector; the
                  dyadic peculiarity is singleton Galois orbits, an estimate fact
   CORRECTED      the n/2 capacity term is a constant of integration in an accounting
                  identity, not an energy density (no volume, no density, no stress tensor)
   NOTED          R51.3 pre-empts R53: the "least-prime excess" and the coincidence defect are
                  the SAME cofactor c and must be priced once, not twice
```

**The finding, in one sentence.** The dark sector adjudicates as the user steered — artifacts, not
substance — and the artifacts price at zero in both directions: dark matter loses its premise the
moment R50 killed the photon, and its surviving accounting reading gives a structureless fraction
of `1` to a million bits against a measured `0.84`, while dark energy is not demoted but
**eliminated by sign**, since the model's only radial dynamics contracts one halving per tick and
a cosmological constant must expand; the `Λ·S ≈ 1` coincidence turns out to be the exact identity
`Λ·S = 1/c` — equal to `1` precisely at Fermat primes, hence only for `v ≤ 16` — and the smallness
story invokes the one scale this program proved vacuous (`√p`, 108 bits worse than trivial);
what the round *gains* is on the other side of the ledger: applying correction (a) to the whole
constant pool shows every constant is a product of local factors at `{2, p, ∞}`, with exactly two
mixed constants and none outside the three places, so **R54's form restriction is not a pattern
noticed in a pool — it is the adelic place structure of the problem**, and the prime itself is
unobservable, the entire arithmetic input being the single real number `log₂p`.


---

## R52 (task #95) — time and causality: the "causal diamond" is a PAST CONE (and it is FREE from the landed filtration module), the cones are ultrametric so the model has NO COMMON PAST, determinism and expansion are mutually exclusive, and the Landauer cost of the whole machine is exactly `q` (2026-07-29)

*Adjudication of DEEP's "Time, entropy, causality — and whether spacetime is emergent". The
handoff flagged the causal-diamond claim as the round's sharpest item and asked for a
formalization verdict against `FoldNetwork.lean` (`FOLDNETWORK.FILTRATION.THM`, whose author
fenced causal diamonds as not-free). Arithmetic in `experiments/r52_time_causality.py`.*

### R52.0 Verdicts

```text
  draft item                        tag          verdict
  --------------------------------  -----------  -----------------------------------------
  "the causal diamond of x after k  CORRECTED    it is a PAST CONE, not a diamond. Forward
   ticks is exactly x·μ_{2^k}"      to EXACT     the fold is DETERMINISTIC (the k-tick
                                                 future of a point is ONE point), backward
                                                 it is 2^k-to-one. J⁺ is a point, so every
                                                 diamond degenerates to its past cone.
                                                 The coset statement itself is EXACT
  → and the formalization verdict    FREE         the fence was right about diamonds and
                                                 unnecessary for the corrected statement:
                                                 the k-tick past cone IS the fibre of
                                                 `powPt k`, which is what `DepthSector k`
                                                 is DEFINED by. A ~3-lemma addendum, no
                                                 new mathematics
  → NEW: the cones are ULTRAMETRIC   [EXACT]     any two cones are nested or disjoint, never
                                                 partially overlapping (0 violations, all
                                                 127 cones at n = 2^6) ⟹ distinct
                                                 SIMULTANEOUS events have DISJOINT pasts at
                                                 every depth. THE MODEL HAS NO COMMON PAST:
                                                 no common-cause structure, and no horizon
                                                 problem to solve
  "two time-like flows"             CORRECTED    there is ONE clock. R35.1 already ruled the
                                                 twist/shift a SYMMETRY — "no generator, no
                                                 evolution, no time" — and it is a
                                                 permutation with no monotone invariant.
                                                 Removing the alternative strengthens the
                                                 draft's own conclusion
  the arrow, and R51's sign kill    [EXACT]      ONE structural fact with three symptoms:
                                    — THE        futures always MERGE (root μ_1 at tick v),
                                    FINDING      pasts are disjoint, and the extent
                                                 CONTRACTS. The model's causal structure is
                                                 the TIME-REVERSE of cosmology's, and the
                                                 dichotomy is forced: the expanding reading
                                                 is the INVERSE of a function (1-to-2,
                                                 branching), so the model can have
                                                 DETERMINISM or EXPANSION, never both
  entropy: half the dimensions per  [EXACT]      arithmetic confirmed (surviving n/2^k,
   tick                                          discarded n(1−2^{−k}), monotone, quantized)
  "Landauer cost per tick is the    DELIVERED    THE TOTAL LANDAUER COST OF THE MACHINE IS
   candidate exact bridge"          [EXACT]      EXACTLY q — n bits at T·ln2 = 1/log₂p is
                                                 n/log₂p = q by the Schwarzschild identity,
                                                 and q is E, the energy of ONE sporadic
                                                 excitation. Eighth appearance of the
                                                 identity, first in energetic units
  → and it fires for exactly one     [EXACT]     n bits (subsets — R48.5's audit) gives q;
    register convention                          n·log₂p bits (F_p-symbols) gives n and the
                                                 identity plays no role. The identity
                                                 selects the corpus's own state space
  "time is v₂; place 2 is time,     SHARPENED    with correction (a) there are THREE places
   place p is temperature"                       and the third has a role: ∞ carries SIZE
                                                 (energy). The Euclidean character is not
                                                 "no i" but "two distinct places of one
                                                 global field, with no isomorphism"
  "r influences shell k iff 2^k | r" [THM]       already machine-checked
                                                 (`monomial_mem_depthSector_iff`); the draft
                                                 lists it as formalizable, it is formalized.
                                                 "Exists for exactly v₂(r) ticks" checked
                                                 and CORRECT (no off-by-one)
  "space is fundamental, time        CORRECTED    there is NO SPACETIME to be half-emergent.
   emergent — spacetime is half-                 R41.2: the tower is a FLAG, not a product;
   emergent"                                     a filtration is not a factor. The object is
                                                 a FILTERED GROUP — no product, no signature,
                                                 no metric on a product
  Galois spacelike / fold timelike  [VOCAB]      coherent, and the "no superluminal motion"
                                                 line is definitional (nothing crosses
                                                 shells except the map that crosses shells)
```

### R52.1 The sharpest item: it is a past cone, the coset claim is exact, and the formalization is free

**The computation, at `n = 2^6`, exhaustive.** Writing `μ_n` additively as `ℤ/n`, the `k`-fold
map is `x ↦ 2^k x` and:

```text
   k-tick PAST of a point   =  { y : y^{2^k} = x^{2^k} }  =  x·μ_{2^k}   size 2^k    ✓ all x, k
   k-tick FUTURE of a point =  { x^{2^k} }                               size 1      ✓ all x, k
   127 distinct cones; partial overlaps (nested-or-disjoint failures):   0
   distinct simultaneous events with intersecting pasts:                 0
```

> **`[EXACT]` The coset statement is right: **the `k`-tick past cone of a point is exactly the
> coset `x·μ_{2^k}`**, i.e. the fibre of the `2^k`-power map. **But "diamond" is the wrong
> word.** A causal diamond `J⁺(p) ∩ J⁻(q)` needs both cones nontrivial; here the fold is a
> *function*, so the future of a point is a single point and every diamond degenerates to its
> past cone. Use **past cone** (or: fibre), and the claim is exact and free of hedging.**

**And the new content is what the cones *cannot* do.** They are ultrametric balls: the cosets
of `μ_{2^k}` nest as `k` grows and partition `μ_n` at each `k`.

> **`[EXACT]` **Any two cones are nested or disjoint — never partially overlapping** (0
> violations over all 127 cones at `n = 2^6`, and the reason is that `{μ_{2^k}}` is a chain of
> subgroups, i.e. R33's chain condition). Consequence: **two distinct events on the same time
> slice have DISJOINT pasts, at every depth.** In Lorentzian causality any two spacelike events
> share a common past if you go back far enough; here they never do. **So the model has no
> common-cause structure, and correspondingly no horizon problem** — it has nothing to explain,
> because it has no correlations between causally separated regions to explain. The causal
> structure is the tree/ultrametric one (consistent with `notes/bruhat_tits_holography_scan.md`),
> not a Lorentzian one: no signature, no partial overlap, light "cones" are balls.**

**The formalization verdict the handoff asked for.**

> **`[FREE — the fence was right and is no longer needed]` `FoldNetwork.lean` already contains
> the object: `powPt k` is the `2^k`-power map on the domain and `DepthSector k` is *defined* as
> the functions constant on its fibres. So **the corrected statement — "the `k`-tick past cone
> of `x` is the fibre of `powPt k` through `x`, and it is a coset of `μ_{2^k}`" — is a naming
> lemma over existing definitions**, not a scope extension. What the author correctly fenced was
> *causal diamonds*, and R52 has now shown diamonds degenerate, so the fenced object does not
> exist and nothing is owed on it. **Concrete recommendation, ≤ 3 lemmas:** (i) the fibre of
> `powPt k` through `x` is `x·μ_{2^k}` and has cardinality `2^k`; (ii) two such fibres are equal
> or disjoint (the point-side twin of `depthSector_antitone`); (iii) the fibres at depth `k`
> refine those at depth `k+1`. Naming: `pastCone` is a physics word — prefer `powFibre`, with
> the causal reading recorded in the module docstring only.**

### R52.2 One clock, and the finding: determinism XOR expansion

**The draft's first clock does not exist.** R35.1: *"The shift `M ↦ g^s·M` **is** unitary (a
permutation of `μ_n`) … But stationarity is a **symmetry** statement … There is no generator, no
evolution, no time."* Measured again here for completeness: shifts by `1, 3, 7` on `ℤ/32` are
bijections with zero kernel at every step, so they carry no monotone; the fold accumulates
kernel `16, 24, 28, 30, 31` over five ticks.

> **`[CORRECTION]` **The model has ONE clock, the fold.** The draft's "two time-like flows" is
> one flow and one symmetry, and the symmetry was already ruled out as a dynamics. This
> *strengthens* the draft's conclusion — physical time is the fold — by removing the alternative
> instead of choosing between two.**

**And now the finding, which subsumes R51's sign kill.** The fold direction has three properties
at once, and all three point the same way:

```text
   futures MERGE      : every pair of events has a common future; all events reach μ_1 at tick v
   pasts are DISJOINT : distinct simultaneous events never shared anything
   extent CONTRACTS   : n → n/2 per tick (R51.2)
```

> **`[EXACT — one fact, three symptoms]` **The model's causal structure is the time-reverse of
> cosmology's.** Cosmology has a common past (one origin), diverging futures, and expansion; this
> model has disjoint pasts, a common future (one terminus), and contraction. R51 killed the
> dark-energy row on the third symptom alone; R52 shows the other two are the same fact.
>
> **And the trade-off is forced, which is the part that matters.** Reading the tower the
> cosmological way — fanning *out* from `μ_1` — is available as a *set* statement, but the map in
> that direction is the **inverse of a function**: 2-to-1 backward means 1-to-2 forward, i.e.
> branching, non-deterministic, no unique successor. **So the model can have a deterministic
> evolution or an expanding extent, never both**, and the corpus's choice (the dissipative fold,
> which is where the quantized second law lives) is the deterministic one. *The quantized second
> law and cosmological expansion select opposite arrows in this model.* That is a structural
> limitation, stated once, and it should be quoted wherever the model is compared to cosmology.**

### R52.3 The Landauer bridge, delivered: the machine's total cost is exactly `q`

DEEP flagged *"Landauer cost per tick at `T = 1/log p` is the candidate exact bridge"*. It closes,
and the closure is the Schwarzschild identity in energetic units.

Inputs, both banked: `BOLTZMANN.TEMPERATURE.IS.LOG.P` (`β = log p` real, `T = 1/log p`, energy
`E` counts *accidental* band agreements, `E = q` for a sporadic pair, the crystal is the `E = 0`
ground state) and R48.5's audit (every configuration is a **subset**, so the boundary register
is `n` **bits**).

```text
   Landauer energy per bit erased   =  k_B T ln 2  =  ln2 / ln p  =  1 / log₂p  =  1/256
   bits the tower erases            =  n − 1  (dimension n down to 1)
   total cost                       =  (n−1)/log₂p  =  4095.996094  =  q − 1/256
   total cost for n bits            =  n/log₂p      =  4096         =  q   EXACTLY
```

> **`[EXACT]` **The total Landauer cost of running the machine to completion is exactly `q`** —
> the band width — and `q` is precisely `E`, the energy of a **single sporadic excitation**. So
> the Schwarzschild identity `q·log₂p = n` is the statement *"erasing the boundary register costs
> one sporadic quantum"*, and the residue `1/256` is the one dimension the tower never erases (the
> constant function, the `μ_1` root). **Eighth appearance of the identity, and the first in
> energetic units.**
>
> **And it fires for exactly one register convention, which is a consistency check rather than a
> choice:** if the register were `n` `F_p`-symbols (`n·log₂p` bits) the cost would be `n` and the
> identity would play no role. It is `n` bits because configurations are subsets — **R48.5's
> audit, which was produced for an unrelated purpose (the Born rule), is the input that makes the
> thermodynamic bridge exact.** Two independent sections of the programme meeting on one number.**

The rest of the entropy paragraph checks out as arithmetic and is not new: surviving dimension
`n/2^k`, discarded `n(1 − 2^{−k})`, monotone and quantized, second law = kernels accumulate,
crystal = the sector that survives all ticks (`crystal_eq_stationary`, banked).

### R52.4 Two places, three places: what `∞` is doing in the clock

The draft's *"place 2 is time, place p is temperature"* is a good dictionary and correction (a)
completes it.

> **`[SHARPENED]` The place set is `{2, p, ∞}` (R42.3/R44), so the dictionary has three entries:
> **2 = time** (the filtration index, `v₂`), **`p` = temperature** (`T = 1/log p`, real, already
> spent), **`∞` = size/energy** (the archimedean norm — the place where `NormBound`'s audit lives
> and fails). That is exactly the triple a thermodynamics needs, one datum per place.
>
> **And it re-explains the Euclidean character better than "no `i`" does.** A Wick rotation is an
> analytic continuation identifying a time variable with an inverse temperature. Here time and
> temperature are **local data at two different places of one global field**, and there is no
> isomorphism between `ℚ_2` and `ℚ_p` to continue along. **So the model is Euclidean not because
> it happens to lack a dynamical `i` (R35/R45's spectral account) but because its clock and its
> thermometer live at different places** — which is the same fact in the adelic coordinate, and
> the sharper form of the draft's line.**

### R52.5 There is no spacetime, so it cannot be half-emergent

The draft: *"space is the group; everything temporal and causal is the group's 2-adic shadow …
spacetime is half-emergent."*

> **`[CORRECTION]` R41.2 settled the geometry: *"The domain is ONE circle with `2^20` points, not
> a product of 20 circles … The tower is a FLAG in a cyclic group, not a decomposition"*, and it
> warned explicitly that *"several sections of DEEP use dimensional language about the tower"*.
> This is one of them. **A filtration is not a factor**: the object is a **filtered group**, and
> there is no product `space × time`, hence no signature, no metric on a product, and nothing for
> "emergent spacetime" to be a statement about. The defensible sentence: *the domain is a group
> with a distinguished chain of subgroups; "time" is the chain index and "causality" is the chain's
> refinement order.* Everything else in the paragraph — metric = the tower ultrametric, bulk = the
> `ℤ₂` completion (R43), geometry-from-tensor-networks as an isometric TTN — is already banked and
> is unaffected.**

For the same reason "the speed of light is one halving per tick" is a *units convention* (the
constants map says so: `c ≡ 1` in tower units), not a derived constant; and "the Galois action is
spacelike" is `[VOCAB]` over R36's theorem that `v₂` is Galois-invariant.

### R52.6 What changed

```text
   ADDED  [EXACT] the k-tick PAST CONE of a point is exactly the coset x·μ_{2^k} = the fibre
                  of the 2^k-power map (exhaustive at n = 2^6); the FUTURE is a single point,
                  so the object is a cone and every "diamond" degenerates
   ADDED  [EXACT] the cones are ULTRAMETRIC BALLS: nested or disjoint, never partial (0
                  violations) ⟹ distinct simultaneous events have DISJOINT pasts at every
                  depth ⟹ NO COMMON PAST, no common-cause structure, no horizon problem
   ADDED  [EXACT — the finding] futures merge, pasts are disjoint, extent contracts: ONE fact,
                  three symptoms — the model's causal structure is the TIME-REVERSE of
                  cosmology's, and the trade-off is forced (the expanding reading is the
                  inverse of a function): DETERMINISM XOR EXPANSION
   ADDED  [EXACT] the total Landauer cost of running the machine is exactly q = E, the energy
                  of one sporadic excitation — the Schwarzschild identity in energetic units
                  (eighth appearance, first energetic), closing DEEP's flagged bridge
   ADDED  [EXACT] and it fires for exactly one register convention (n bits, i.e. subsets —
                  R48.5's audit), so an audit produced for the Born rule is the input that
                  makes the thermodynamic bridge exact
   ADDED  [SHARPENED] the three-place clock: 2 = time, p = temperature, ∞ = size/energy; the
                  Euclidean character is "clock and thermometer live at different places",
                  which is stronger than "no dynamical i"
   ADDED  FREE    the formalization verdict: the past-cone statement is a ≤3-lemma naming
                  addendum over FoldNetwork's existing powPt/DepthSector (fibre = coset;
                  fibres equal-or-disjoint; depth-k fibres refine depth-(k+1)); the author's
                  "causal diamonds not free" fence was correct and is now moot, since diamonds
                  degenerate. Naming advice: powFibre, not pastCone
   CORRECTED      "two time-like flows" → ONE clock (R35.1 already ruled the shift a symmetry;
                  measured here: permutations carry no monotone)
   CORRECTED      "spacetime is half-emergent" → there is NO spacetime: a filtration is not a
                  factor (R41.2), the object is a FILTERED GROUP, no product and no signature
   CORRECTED      "causal diamond" → PAST CONE (the coset claim itself is exact)
   VERIFIED       "a mode exists for exactly v₂(r) ticks" — correct, no off-by-one; and
                  "r influences shell k iff 2^k | r" is already machine-checked
                  (monomial_mem_depthSector_iff), not merely formalizable
   [VOCAB]        Galois spacelike / fold timelike; c = 1 as a units convention
```

**The finding, in one sentence.** The round's flagged item survives with its word replaced and its
content sharpened: the `k`-tick **past cone** of a point is exactly the coset `x·μ_{2^k}` — the
fibre of the `2^k`-power map, hence **free** from the already-landed filtration module, and the
formalizer's "causal diamonds not free" fence turns out to have fenced an object that does not
exist, since the fold is a function and its future cones are points; what is genuinely new is what
the cones *cannot* do — they are ultrametric balls, so **distinct simultaneous events have
disjoint pasts at every depth and the model has no common past at all**, which together with
merging futures and contracting extent shows that the model's causal structure is the
**time-reverse of cosmology's** and that the choice is forced (**determinism XOR expansion**,
because the expanding reading is the inverse of a function); and the round closes DEEP's flagged
Landauer bridge exactly — **the total cost of running the machine is `q`, the energy of one
sporadic excitation** — with the identity firing precisely because the boundary register is `n`
bits, which is the audit R48 produced for the Born rule.


---

## R53 (task #96) — the cosmological instance: reproduced and now CERTIFIED (Proth, witness `a = 11`), the three "canonical" facts are ONE arithmetic event, and the Λ-excess numerology dies on instability — the "excess" is `log₂3 + (408 − v)`, a linear function of a freely chosen input (2026-07-29)

*Verification of DEEP's "Instantiating a code crystal over the cosmological constants" and of
`experiments/r53_universe_prime.py`. New arithmetic in `experiments/r53_verify_and_price.py`
(five cells). R51.3 pre-registered the joint pricing: the least-prime excess and the `Λ·S`
coincidence defect are the SAME cofactor `c` and must be priced once.*

### R53.0 Verdicts

```text
  item                              tag          verdict
  --------------------------------  -----------  -----------------------------------------
  the computation reproduces        VERIFIED     least c: 135 (v = 202), 48 (v = 404),
                                                 24 (v = 405); p = 1 + 24·2^405 =
                                                 3·2^408 + 1, 124 digits, log₂p =
                                                 409.584963, v₂(p−1) = 408 — every figure
                                                 in the draft confirmed
  primality                         UPGRADED     the original script reports PRP. Proth's
                                    to CERTIFIED theorem APPLIES (k = 3 odd, k < 2^408) and
                                                 the witness a = 11 satisfies
                                                 a^{(p−1)/2} ≡ −1 (mod p): **p IS PRIME**,
                                                 with a certificate, not a probable-prime
                                                 test
  "canonical in a way we did not    KILLED       the draft reports ONE arithmetic event —
   ask for": same prime at 404 and                c = 24 = 3·2^3 — as THREE independent-
   405, 2-part overshoots to 408,                 sounding facts. c even ⟺ p ≡ 1 mod 2^{v+1}
   three spare shells                             ⟺ the same prime serves v and v+1 ⟺ the
                                                 2-part overshoots. One fact, priced once
  → and the search was 5 long        MEASURED     of c = 1..24, nineteen are killed by a
                                                 prime < 100; the REAL candidates are
                                                 {3, 11, 15, 21, 24}, so c = 24 was the
                                                 FIFTH candidate tested. A 5-trial search
                                                 finding a prime is unremarkable
  the Λ-excess numerology           KILLED,      the claimed "Linnik-type least-prime
   (R53's pre-registered kill)      DECISIVELY   excess" equals log₂c = log₂3 + (408 − v)
                                                 identically for v = 403..408 (one prime
                                                 serves the whole window), so the 4.585-bit
                                                 "explanation" is a LINEAR function of the
                                                 freely chosen v: it is 1.585 bits at
                                                 v = 408 and 6.585 at v = 403
  → and the input is not pinned      MEASURED     mean |jump| in the "excess" per unit change
                                                 of v is 1.308 bits, max 5.235; the physical
                                                 input (10^122, one significant digit) is
                                                 uncertain by several units. The input
                                                 uncertainty exceeds the effect explained
  the area law log₂S = 2×doublings  PRICED AT    three separate deductions: (i) the model
                                    ZERO OR      forces log₂S = TOTAL ticks (factor 1), and
                                    BELOW        the factor 2 requires positing elapsed =
                                                 v/2, a free choice set to ½; (ii) the
                                                 measured ratio is 2.003, i.e. S ∝ R² =
                                                 textbook area law; (iii) THE SIGN: doublings
                                                 are expansion, ticks are contraction (R52)
  Λ·S ≈ 1 forced                    ALREADY      R51.3: Λ·S = n/p = 1/c exactly, = 1 iff p is
                                    CORRECTED    a Fermat prime; 1/24 here. Not forced
  the instance's honest value       CONFIRMED    exactly what the draft's own scope note says
                                    + SHARPENED  — existence at cosmological scale, now with
                                                 a certificate — and R51.5 explains why it
                                                 can be no more (the prime is unobservable;
                                                 only log₂p enters). Sharpening: by the
                                                 model's own logic the canonical instance is
                                                 v = 408, not 405
```

### R53.1 Reproduced, and the prime is now certified rather than probable

Every number in the draft checks:

```text
   v = 202 : least c = 135 , p = 1 + 135·2^202 , log₂p = 209.076816 , 63 digits
   v = 404 : least c =  48 , p = 1 +  48·2^404 , log₂p = 409.584963 , 124 digits
   v = 405 : least c =  24 , p = 1 +  24·2^405 , log₂p = 409.584963 , 124 digits
   → the SAME prime at 404 and 405, and it is 3·2^408 + 1 exactly (checked)
   → v₂(p−1) = 408 , odd part 3 , supports crystals up to n = 2^408 , 3 spare shells
```

**And the primality upgrade, which is the round's one clean deliverable.** The original script
uses Miller–Rabin with 40 random rounds and honestly labels the output PRP. That is unnecessary:

> **`[CERTIFIED]` `p = 3·2^408 + 1` has Proth form `k·2^m + 1` with `k = 3` odd and
> `k = 3 < 2^408 = 2^m`, so **Proth's theorem applies**: `p` is prime iff some `a` satisfies
> `a^{(p−1)/2} ≡ −1 (mod p)`. **Witness: `a = 11`**, verified exactly
> (`11^{(p−1)/2} mod p = p − 1`). This is a *proof* of primality — the sufficient direction of
> Proth needs no hypothesis beyond `k < 2^m`, and the converse holds because any quadratic
> non-residue works. Cross-check: `2^{p−1} ≡ 1 (mod p)`. **The cosmological instance is now an
> exhibited object with a certificate, not a probabilistic claim** — which is the right standard
> for anything this corpus banks, and it is cheap (one modular exponentiation).**

The Proth form is itself forced rather than lucky: any least prime `≡ 1 mod 2^v` is `1 + c·2^v`,
and if `c` is small it is Proth by construction. The draft's remark that the prime "is a Proth
prime" is therefore a consequence of *searching for the least one*, not a property discovered.

### R53.2 The three "canonical" facts are one event, and the search was five candidates long

The draft: *"the instantiation is CANONICAL in a way we did not ask for: the least admissible
prime for the entropy-scale domain is a Proth prime whose 2-part overshoots to 408, giving three
spare shells."*

> **`[KILL]` **Three reported facts are one arithmetic event: `c = 24 = 3·2^3`.** The chain is
> immediate: `c` even `⟺ p ≡ 1 mod 2^{v+1}` `⟺` the same prime serves `v` and `v+1` `⟺` the
> 2-part "overshoots" `⟺` there are spare shells, and the number of spare shells is exactly
> `v₂(c) = 3`. Reporting them separately triples the apparent surprise of a single number.**

And the number is not surprising. Sieving `c = 1..24` at `v = 405` by primes below 100:

```text
   killed by a small prime : 19 of 24   (c = 1,2,4,5,6,7,8,9,10,12,13,14,16,17,18,19,20,22,23)
   REAL candidates         : {3, 11, 15, 21, 24}        — five
   ⟹ c = 24 was the FIFTH candidate actually tested
```

> **`[MEASURED]` The effective search length was **five**. A five-trial search over numbers of
> `~410` bits (where the prime density among sieve survivors is of order `1/ln p ≈ 1/284`, so a
> hit at trial 5 is early but entirely ordinary) finding a prime is not evidence of anything, and
> `v₂(24) = 3` is one of a handful of possible outcomes. **Priced at ≤ 0 bits**, by the same
> Page-range discipline that killed `d0`-in-the-Page-range (`−0.49`, R35) and the coupling-ratio
> pool (`−4.33`, R40). Third application of the test, and the first to a *structural* rather than
> a numerical coincidence.**

### R53.3 The Λ-excess numerology, killed on instability — and the kill is decisive

The draft's flagged item: *"the model's `Λ = p^{−1} = 2^{−409.6}` vs the holographic
`1/S = 2^{−405}` differ by exactly the least-prime excess … in this frame, 'why is `Λ` not
exactly `1/S`' would have an arithmetic answer: the Linnik-type least-prime excess of the
progression `1 mod 2^v`."*

Computing the least `c` for `v = 396..412`:

```text
     v  :  396  397  398  399  400  401  402  403  404  405  406  407  408  409  410  411  412
   c    :   42   21   57  194   97  333  192   96   48   24   12    6    3  113   63   66   33
  log₂c : 5.39 4.39 5.83 7.60 6.60 8.38 7.59 6.59 5.59 4.59 3.59 2.59 1.59 6.82 5.98 6.04 5.04
```

> **`[KILLED, decisively]` Look at `v = 403..408`: the "excess" falls by **exactly one bit per
> unit of `v`**, because **one prime serves the whole window** — `c = 3·2^{408−v}`, so
> `log₂c = log₂3 + (408 − v)`. **The claimed explanation of the 4.585-bit gap is therefore the
> identity `408 − 405 + log₂3`, i.e. a restatement of which `v` was chosen.** Pick `v = 408` and
> the "excess" is `1.585` bits; pick `v = 403` and it is `6.585`. An explanation that can be
> dialled to any value by an input the data does not pin is not an explanation.
>
> **And the data does not pin it.** The mean `|jump|` in the excess for a one-unit change in `v`
> is `1.308` bits (max `5.235`, at `v = 409` where the window ends), while the physical input
> `S ≈ 10^{122}` is quoted to **one significant digit**, so `v` is uncertain by several units.
> **The input uncertainty of the explanans exceeds the effect to be explained.** The draft
> pre-registered this item as "expected dead"; it is dead, and the mechanism of death is worth
> keeping because it is reusable: *before pricing a numerical coincidence, vary the least-pinned
> input by one unit.***

**And the joint pricing R51.3 demanded is now discharged.** `Λ·S = 1/c` (R51.3) and "the
least-prime excess" are the same `log₂c`; the coincidence defect and the excess are one number.
There is exactly one arithmetic fact in this neighbourhood — `c = 24` — and it has now been
priced once, at zero.

### R53.4 The area-law row: a free choice, a textbook identity, and the wrong sign

Three independent deductions, and each one alone empties the row:

```text
   (i)  the model forces log₂S = v = TOTAL ticks (S_max = boundary dimension = n; v ticks).
        The draft's 405 = 2 × 202.5 needs elapsed doublings = v/2 — the universe exactly
        HALFWAY down its tower. That is a free parameter set to ½, and the constants map
        states it as such ("age … | radial depth v/2 via the area law").
   (ii) the measured ratio is log₂(10^122)/log₂(8.1·10^60) = 405.28/202.33 = 2.0030 —
        i.e. S ∝ R², which is the area law itself, i.e. the statement "S is an area".
        The model does not predict it; the model is TOLD it, by the row's own construction.
   (iii) THE SIGN. Doublings are EXPANSION; ticks are CONTRACTION (R52.2: futures merge,
        pasts are disjoint, extent halves per tick). Mapping 202 doublings onto 202 ticks
        reads the arrow backwards.
```

> **`[PRICED AT ZERO OR BELOW]` The draft's own honest note — *"the model does not discover them,
> it is STRUCTURALLY COMPATIBLE with them … Evidential weight of the match: low"* — is correct,
> and R53 lowers it further: the structural compatibility is purchased with one free choice
> (halfway), the content is a textbook identity, and the direction is wrong. **The row should be
> stated as: the model can be *fitted* to the area law by choosing the elapsed fraction, and the
> fit runs against the model's own arrow.** That is a negative, and R55 should carry it.**

### R53.5 What the instance is actually worth — and the canonical instance is `v = 408`

> **`[CONFIRMED, with a sharpening]` The instance's value is exactly what the draft's scope note
> claims and no more: **an existence demonstration at cosmological scale, now with a primality
> certificate.** R51.5 explains the ceiling: every `p`-dependent constant of the corpus is a
> function of `log p` alone, so *the prime is unobservable* — exhibiting the least one pins a
> representative that carries no model content beyond its size.
>
> **The sharpening:** by the model's *own* selection principle (least admissible prime, maximal
> domain) the distinguished instance is **`v = 408`**, not `405` — there `c = 3` is odd and
> minimal, the domain uses all of the prime's 2-part with zero spare shells, and `Λ·S = 1/3`.
> The choice of `v = 405` comes from the physical input `log₂S ≈ 405`, i.e. from outside the
> model, which is precisely why the leftover `3` shells looked like a discovery. **One prime,
> `3·2^408+1`; its natural domain is `2^408`; the cosmological reading is a fit of that object
> to an external number.****

### R53.6 What changed

```text
   ADDED  CERTIFIED p = 3·2^408 + 1 is PRIME by Proth's theorem (k = 3 odd, k < 2^408),
                  witness a = 11 with a^{(p−1)/2} ≡ −1 mod p; cross-checked 2^{p−1} ≡ 1.
                  Upgrades the draft's PRP to a certificate at the cost of one modexp
   ADDED  VERIFIED every figure of the draft: least c = 135/48/24 at v = 202/404/405,
                  p = 3·2^408+1, 124 digits, log₂p = 409.584963, v₂(p−1) = 408
   ADDED  [EXACT] the "excess" is log₂c = log₂3 + (408 − v) identically for v = 403..408
                  (one prime serves the window), so it is a LINEAR function of a freely
                  chosen input: 1.585 bits at v = 408, 6.585 at v = 403
   ADDED  MEASURED mean |jump| in the excess per unit v = 1.308 bits (max 5.235) against a
                  physical input quoted to ONE significant digit — the input uncertainty of
                  the explanans exceeds the effect explained
   ADDED  MEASURED the search was 5 candidates long (19 of c = 1..24 die to primes < 100;
                  real candidates {3,11,15,21,24}) — the "canonical" flavour prices at ≤ 0
   ADDED  [EXACT] the three "canonical" facts are ONE event, c = 24 = 3·2^3: c even ⟺ the
                  same prime serves v and v+1 ⟺ the 2-part overshoots ⟺ v₂(c) spare shells
   ADDED  [SHARPENED] by the model's own selection principle the canonical instance is
                  v = 408 (c = 3 odd, zero spare shells, Λ·S = 1/3); v = 405 is an external
                  input, which is why the spare shells looked like a discovery
   ADDED  [METHOD] a reusable pricing rule the round produced: before pricing a numerical
                  coincidence, vary the least-pinned input by ONE unit and measure the swing
   KILLED         the Λ-excess numerology (pre-registered as expected dead; dead on
                  instability, which is stronger than dead on search-space size)
   KILLED         "canonical in a way we did not ask for" (one event reported as three)
   PRICED AT ZERO the area-law row: one free choice (halfway down the tower), a textbook
                  identity (S ∝ R², ratio measured 2.0030), and the WRONG SIGN (R52)
   NOT NEW        Λ·S ≈ 1 was already corrected at R51.3 to the identity Λ·S = 1/c
```

**The finding, in one sentence.** The cosmological instance verifies in every digit and gains the
one thing it was missing — `p = 3·2^408 + 1` is now **certified prime by Proth's theorem with the
explicit witness `a = 11`**, not merely probable — and everything else in the section prices at
zero or below: the three "canonical" facts are one arithmetic event (`c = 24 = 3·2^3`) found after
an effective search of **five** candidates, the area-law match costs a free parameter (that the
universe is exactly halfway down its tower), restates the textbook `S ∝ R²`, and runs against the
model's own contracting arrow, and the flagged `Λ`-excess numerology dies decisively rather than
merely as expected: the "excess" is `log₂3 + (408 − v)` throughout `v = 403..408`, so it is a
linear function of an input the data pins only to one significant digit — **the explanation can be
dialled to any value, and the uncertainty in its input is larger than the discrepancy it claims to
explain**; what survives is an existence statement with a certificate, whose natural domain is
`2^408` rather than the externally-imposed `2^405`.


---

## R54 (task #97) — the validation table, priced row by row: there is NO load-bearing row (flatness is a fit under one reading and a tautology under the other), the form restriction is DERIVED but VACUOUS as stated and currently UNFALSIFIABLE, and the hunt for a new forced quantitative output returns NO — with a characterization of why (2026-07-29)

*Assembly and pricing of DEEP's "The fine-structure constant, and the validation program", "The
constants map", and the three-tier plan's Tier 2. The brief designated the flatness row
load-bearing and the dark-energy rows not; the arithmetic overturns the first designation and
confirms the second. Inputs: R50 (no photon, no fermions, the `2π/n` withdrawal), R51 (the
three-place derivation of the form restriction; the prime is unobservable), R52 (units, the arrow),
R53 (the area-law row is a negative). New arithmetic in `experiments/r54_validation_table.py`.*

### R54.0 The revised table

```text
  row                              draft tag        R54 verdict and price
  -------------------------------  ---------------  ---------------------------------------
  speed of light c                 EXACT            UNITS CONVENTION (the map says so:
                                                    "c ≡ 1 in tower units"). 0 bits
  Planck constant ħ = 2π/n         EXACT            STANDS as a dictionary entry — the
                                                    quantum-torus noncommutativity parameter.
                                                    Dimensional, so not a prediction. 0 bits
  Newton constant G                EXACT (defl.)    STANDS as deflation (4G ≡ 1 is a unit
                                                    choice). 0 bits
  temperature T = 1/log p          EXACT            STANDS, banked
                                                    (BOLTZMANN.TEMPERATURE.IS.LOG.P), and R52
                                                    adds the Landauer total = q. Internal
  Planck length / time             FRAME            0 bits, correctly tagged
  de Sitter entropy S_dS ↔ n       RECIPE           an INPUT. 0 bits
  age in doublings ↔ v/2           RECIPE           → NEGATIVE (R53.4): needs a free
                                                    parameter (halfway down the tower), the
                                                    content is the textbook S ∝ R² (measured
                                                    ratio 2.0030), and THE SIGN IS WRONG
  **flatness Ω = 1.000 ± 0.001**   **CANDIDATE —    **→ 0 BITS UNDER EITHER READING, and the
                                   the best row**   two readings exhaust the options: q free
                                                    ⟹ the row is a FIT; q := n/log₂p (the
                                                    counting-cone grid index) ⟹ the row is a
                                                    TAUTOLOGY. THE TABLE HAS NO LOAD-BEARING
                                                    ROW**
  cosmological constant Λ ↔ p^-1   CANDIDATE        DEAD (R51.2: wrong sign; R51.3:
                                                    Λ·S = 1/c, not forced)
  vacuum scale √Λ ↔ ε*             CANDIDATE        DEAD (R51.2: ε* is the BIRTHDAY scale;
                                                    the Weil scale is the 108-bit gate)
  fine structure α                 VERDICT          the "α is not fundamental" verdict STANDS
                                                    (and is mainstream); the "bare U(1)
                                                    coupling = 2π/n" clause is WITHDRAWN
                                                    (R50.6: triple-booking of one phase)
  particle mass ladder             THM / BOUND      STANDS and STRENGTHENED (R50.3:
                                                    m_l·e₂(l) = φ(n) at all 13 shells), but
                                                    there is NOTHING TO COMPARE IT TO —
                                                    R50.1: the model has no fermions
  Higgs vev ↔ 63/63.5              CANDIDATE        the VEV row stands (a value); the Higgs
                                                    BOSON does not (R50.5, three kills)
  gravitational anomaly c mod 8    EXACT-ADJACENT   STANDS; c = n^{3/2}ζ₈ verified at five n
                                                    (R45/R46). R55's item
  entropy production ½ per tick    EXACT            STANDS, internal; R52 adds the exact
                                                    Landauer total = q
  Ω_Λ ≈ 0.68                       UNMATCHED        correctly refused, and UPGRADED: by R51
                                                    there is no Λ column left to match
  16√π (model side)                UNMATCHED        the hunt ran and returned NOTHING; R54.4
                                                    characterizes why
  --- the draft's items (a)–(f) ---
  (a) area law                     ✓ compatible     → NEGATIVE (R53.4)
  (b) Λ·S ≈ 1 forced               ✓ compatible     → CORRECTED to Λ·S = 1/c (R51.3); dead
  (c) log running of couplings     ✓ compatible     → VACUOUS: R40.5 proved the model has NO
                                                    free couplings (every band coefficient is
                                                    exactly 1, forced) and R50.6 withdrew the
                                                    one candidate. What remains is the
                                                    DEFINITION "shell k = k halvings"
  (d) FORM RESTRICTION             "the genuine     → DERIVED (R51.4, it IS the {2,p,∞} place
                                   falsifiable     split) but VACUOUS AS STATED (every
                                   content"        measured constant is a dyadic rational to
                                                    within its error bars) and, once repaired
                                                    with a height bound, currently
                                                    UNFALSIFIABLE — no eligible constant exists
  (e) the universe-prime instance  ✓ existence      CERTIFIED (R53.1, Proth, witness a = 11)
  (f) killed / quarantined         —                confirmed, and the list grew by three
                                                    (Λ-excess, "canonical overshoot", the
                                                    coupling row)
```

### R54.1 The designated load-bearing row: zero bits under either reading

The brief and the draft both make flatness the table's one falsifiable comparison: *"physics
measures `Ω = 1.000 ± 0.001` and the model forces the tuning ratio to be exactly 1"*. The word
doing the work is **forces**. It fails, and it fails in two different ways that happen to give the
same price.

**Reading (i): `q` is an independent input.** The model's admissibility conditions are `q < D`,
`D ∣ n`, and `n ∣ p−1` (R33/R43). **Neither condition relates `q` to `log₂p`.** So the ratio
`q·log₂p/n` is a free positive real, exhibited:

```text
   v = 20 , q = 1024 , log₂p = 256  →  ratio 0.25
   v = 20 , q = 2048 , log₂p = 256  →  ratio 0.50
   v = 20 , q = 4096 , log₂p = 256  →  ratio 1.00     ← the prize
   v = 20 , q = 8192 , log₂p = 512  →  ratio 4.00
```

> Under this reading the model does not force `Ω = 1`; it **admits** `Ω = 1`, and the prize
> instance **has** it. A model with a free parameter reproducing a measurement is a **fit**.

**Reading (ii): `q` is the counting cone's grid index.** SYNTHESIS §1: *"`2^{256·4095} < C(2^20,
520192) < 2^{256·4096}`, one grid step wide, upper end an exact fit (`256·4096 = n`)"*. The grid
step is `log₂p` and the cone's ceiling is `2^n` (because `C(n,m) ≤ 2^n` always), so the number of
steps is `n/log₂p` — i.e. **`q = n/log₂p` by construction**, and the ratio is identically 1.

> Under this reading the identity is a **tautology**, and a measured `1.000 ± 0.001` against a
> tautology is worth nothing either.

> **`[EXACT — 0 bits, and the readings exhaust the options]` **The table has no load-bearing
> row.** The brief's designation is overturned: flatness is a fit if `q` is free and a tautology
> if `q` is defined, and there is no third possibility. The "self-verification selects zero slack"
> argument that would turn reading (i) into a prediction is R33's invoice quantified over worlds,
> which **R47.2 already ruled not mathematics as stated** — so it cannot be borrowed here.
>
> **Scope, so R42 is not damaged.** What is (near-)tautological is the *global* identity
> `q·log₂p = n`. R42.2's resolution of it into **thirteen per-shell identities**
> `e₂(l) = log₂p·dyadicMult(q,l)` with a unique defect at `l = 12` is **not** definitional — the
> ramification degrees `e₂(l) = 2^{19−l}` come from cyclotomic arithmetic, not from the grid — and
> that is where the identity's real content lives. The eight "appearances" of the identity are
> appearances of a definition; the *one* resolution of it is a result.**

### R54.2 The form restriction: derived, vacuous as stated, and repairable

**Derived.** R51.4 established it: every constant of the corpus factors as
`(dyadic) × (rational in log p) × (Γ/π)`, which is the list of local factors at `{2, p, ∞}`, so the
restriction is the adelic place structure rather than a pattern observed in a pool. That is an
upgrade and it stands.

**Vacuous as stated.** The draft's categories include "dyadic rationals" with no height bound.

```text
   α^{−1} = 137.035999206 ± 1.1e−10   =  147141283741 / 2^30   (within error bars)
   m_p/m_e = 1836.152673426 ± 3.2e−8  =   30805530011 / 2^24
   sin²θ_W = 0.23122 ± 4e−5           =           947 / 2^12
```

> **`[CORRECTION]` **Every measured constant is a dyadic rational to within its error bars**, at
> modest denominator. So "the constant must be a dyadic rational" excludes nothing and the
> restriction as written is vacuous. **It has content only with a HEIGHT BOUND**, and the corpus
> supplies one empirically: auditing the *multiplicative* pool (`n, q, D, B, d0, log₂p, budget,
> (B−1)/2, 10.5, c, 16, 2^128`), **every odd prime that appears is `2^k ± 1`** — the odd parts are
> exactly `{1, 3, 7, 127}` = `{1, 2+1, 2^3−1, 2^7−1}`, heights `≤ 127`. Fermat/Mersenne shapes,
> which is what a single-place-at-2 object should produce (R43's "single-place support").
>
> **Honest scope, stated so this is not overclaimed:** the audit is of the multiplicative
> constants. Counts and exponents (`v = 20`, `13` shells) and bit figures (`4.83`, `9.4943`,
> `12.0004`, `56.49`, `123.171`) live on the **additive** side — they are logarithms of pool
> members — so their own factorisations (`20 = 4·5`, `13` prime) say nothing about the
> multiplicative form and are excluded. **The repaired restriction: every multiplicative constant
> of the model has odd part a product of small `2^k ± 1` integers.** That is falsifiable, and it
> excludes all three targets above.**

**And it is currently unfalsifiable.** The restriction's own falsifier is *"a provably
fundamental, provably non-running dimensionless constant NOT of this form"*. Auditing the
candidates:

| constant | why | eligible? |
|---|---|---|
| `α`, `sin²θ_W`, `m_p/m_e` | **run** (α: 1/137 → 1/127.9 at `M_Z`) | no |
| `Ω_Λ, Ω_c, Ω_b`, `η_B` | cosmological / epoch-dependent / mechanism-dependent | no |
| spacetime dimension 4 | integer, non-running | **yes** — and `4 = 2^2`, **passes** |
| generations 3 | integer, non-running | **yes** — and `3 = 2+1`, **passes** |
| gauge ranks 1, 2, 3 | integers, non-running | **yes**, all pass |

> **`[EXACT]` **Every measured NON-INTEGER dimensionless constant either runs or is
> epoch-dependent, so none is eligible; and every eligible constant is a small integer, which
> both the vacuous and the repaired restriction admit.** So the model's designated "genuine
> falsifiable content" is **not wrong — untested, with no eligible test in sight.** That is a
> sharper and more honest status report than "the model's genuine falsifiable content", and it is
> the correct thing to write in a paper.**

### R54.3 The one row that the draft's own logic kills: log running

The draft's row (c): *"Any coupling that changes linearly per shell therefore runs LOGARITHMICALLY
in scale — which is exactly QFT's one-loop behavior. The model does not choose this; it has no
other option."*

> **`[VACUOUS]` R40.5 is decisive: *"the model has **no free couplings** … every band row
> coefficient is exactly 1, and the flat-shell requirement is the statement that this flatness is
> forced … The only coupling ratio the model contains is `1 : 1`."* And R50.6 withdrew the one
> candidate coupling (`2π/n`, already spent as `ħ`). **A statement about how a coupling would run
> in a model that has no couplings has no referent.** What survives is the definition *"shell `k`
> is `k` halvings, so the radial coordinate is a logarithm of scale"* — true, and definitional.
> The row must be restated as `[DEFINITIONAL]` and removed from the compatible-with-measurement
> column.**

### R54.4 The hunt: NO new forced quantitative output — and the reason is a characterization

The brief asked for one new forced quantitative output that physics has measured and the model has
not looked at, *or* a clean statement that none exists. The answer is the second, and it comes with
a reason rather than a shrug.

**First, the output space is characterized.** Imposing the tuning as a condition (`log₂p = n/q`),
**two integers `(v, log₂q)` generate the entire pool** — `n = 2^v`, `q`, `log₂p = 2^v/q`,
`D = d0(q)`, `B = n/D`, `(B−1)/2`, `16√π = 2√(πB/2)`, `ε* = 2^{−n/2q}`, `T = 1/(ln2 · n/q)`. So
every dimensionless output is a fixed function of two integers, valued in the ring generated by
`2^ℤ`, `{3,7,127}^ℤ`, `π^{ℤ/2}` and `(log p)^{±1}`.

**Second, that ring misses every measured constant — a pre-registered test with real power.**

```text
   pool: 2^a (|a| ≤ 24) · h^b (h ∈ {1,3,7,127}, |b| ≤ 2) · π^{e/2} (|e| ≤ 4)
   N = 4409 distinct values spanning 39.8 bits;  window: relative 1e−4 (2.885e−4 bits)
   P(pool hits a given target by chance) = 0.0319

   target            best value      rel. error    verdict
   α^{−1}            136.42404       4.466e−3      miss
   m_p/m_e           1838.2805       1.159e−3      miss
   sin²θ_W           0.23131885      4.275e−4      miss   (nearest miss; and it RUNS)
   Ω_Λ               0.68722339      2.434e−3      miss
   Ω_c/Ω_b           5.4816627       2.242e−3      miss
   η_B               1.0097e−6       1.65e+3       miss
```

> **`[EXACT — the honest close, with an asymmetric price]` The test is **asymmetric and that is the
> point**: the form restriction predicts the model must *not* manufacture measured constants, so a
> HIT would have cost the model **−4.97 bits** and the observed MISS confirms it by only
> **+0.047 bits** (since a miss was 97% likely a priori). **So: no new forced quantitative output
> exists, the model passes the test it could have failed, and the confirmation is worth about a
> twentieth of a bit.** The reason is structural, not a failure of search: **the model's output ring
> and the measured dimensionless constants are disjoint sets, which is exactly what the form
> restriction asserts — the model is simultaneously CONSISTENT and UNINFORMATIVE, by
> construction.****

This is the fourth application of the Page-range discipline (`d0`: `−0.49`, R35; couplings:
`−4.33`, R40; the least-prime "overshoot": `≤ 0`, R53; here: `+0.047`), and the first where the
pre-registered value of a hit is *negative for the model* — which is the shape a genuine negative
prediction has.

### R54.5 What the validation status actually is, in one paragraph fit for a paper

> **The model post-dicts nothing it has not been told, forbids a class of constants (now derived
> from the place structure rather than observed, but currently with no eligible test), and predicts
> no measured number. Its two rows that looked like comparisons — flatness and the area law — are
> respectively a fit-or-tautology and a fit with the wrong sign. Its remaining "EXACT" rows are
> unit conventions (`c`, `G`), dictionary entries for dimensional quantities (`ħ`, `T`), or internal
> theorems with no measured partner (the mass ladder — and by R50.1 there are no fermions for it to
> be a ladder of). **The honest claim is therefore not "the model is validated by cosmology" but
> "the model is a mathematical object with a machine-checked internal map, whose contact with
> measured physics is currently zero bits in both directions."** That is a defensible sentence, and
> it is the one SYNTHESIS §13 already writes about the program's realistic outcomes.**

### R54.6 What changed

```text
   ADDED  [EXACT] the flatness row is 0 bits under EITHER reading of q, and the two readings
                  exhaust the options: q free (admissibility never relates q to log₂p —
                  ratios 0.25/0.5/1/4 exhibited) ⟹ a FIT; q := n/log₂p (the counting-cone
                  grid index, SYNTHESIS §1) ⟹ a TAUTOLOGY. THE TABLE HAS NO LOAD-BEARING ROW
   ADDED  [SCOPE] the GLOBAL Schwarzschild identity is definitional under reading (ii); R42.2's
                  thirteen per-shell identities are NOT, and that is where its content lives
   ADDED  [CORRECTION] the form restriction is VACUOUS as stated: α^{−1}, m_p/m_e and sin²θ_W
                  are all dyadic rationals within their error bars (147141283741/2^30 etc.)
   ADDED  [MEASURED] the repaired restriction, with the height bound the corpus actually
                  satisfies: every odd prime in the MULTIPLICATIVE pool is 2^k ± 1 — odd parts
                  exactly {1, 3, 7, 127} — with counts/exponents/bit-figures excluded as
                  additive-side data
   ADDED  [EXACT] the restriction is currently UNFALSIFIABLE: every measured non-integer
                  dimensionless constant runs or is epoch-dependent (ineligible), and every
                  eligible constant is a small integer that passes (4 = 2^2, 3 = 2+1)
   ADDED  [EXACT] the output space is characterized: TWO integers (v, log₂q) generate the whole
                  pool, valued in the ring ⟨2^ℤ, {3,7,127}^ℤ, π^{ℤ/2}, (log p)^{±1}⟩
   ADDED  [MEASURED] the hunt: a 4409-value pre-registered pool MISSES all six measured
                  dimensionless constants at relative 1e−4 (nearest miss sin²θ_W, 4.3e−4);
                  asymmetric price — a hit would have cost the model −4.97 bits, the miss
                  confirms it by +0.047. NO new forced quantitative output exists, and the
                  reason is that the two sets are disjoint by construction
   KILLED         row (c), log running: VACUOUS — R40.5 proved there are no free couplings and
                  R50.6 withdrew the one candidate; what remains is the definition "shell k =
                  k halvings"
   CORRECTED      the α row: the "bare U(1) coupling = 2π/n" clause is withdrawn (R50.6);
                  the "α is not fundamental" verdict stands and is mainstream
   CORRECTED      the mass-ladder row: strengthened internally (R50.3) and with NOTHING to
                  compare against, since the model has no fermions (R50.1)
   CONFIRMED      the dark-energy/Λ rows are non-load-bearing (user steer) — and R51 removed
                  the column entirely, so the Ω_Λ refusal is now "nothing to match"
   CONFIRMED      the area-law row as a NEGATIVE (R53.4) and the universe-prime row as
                  CERTIFIED existence (R53.1)
   ADDED  [PAPER] the one-paragraph validation status of R54.5, written to be quotable
```

**The finding, in one sentence.** The validation table, priced row by row, has **no load-bearing
row**: the designated one — flatness — is worth zero bits under either of the only two readings of
`q` (a fit if `q` is free, since admissibility never relates `q` to `log₂p`, and a tautology if `q`
is the counting cone's grid index, in which case `q = n/log₂p` by construction), the area-law row
is a fit with the wrong sign, the log-running row is vacuous because R40 proved the model has no
couplings and R50 withdrew the only candidate, and the `Λ` rows are gone; what survives is the form
restriction, which R51 upgraded from a pattern to a consequence of the `{2, p, ∞}` place split but
which is **vacuous as stated** (every measured constant is a dyadic rational inside its error bars),
is repairable with the height bound the corpus actually satisfies (**every odd prime in the
multiplicative pool is `2^k ± 1`**), and is at present **unfalsifiable**, since every eligible
constant is a small integer that passes; and the hunt for one new forced quantitative output returns
**no**, with a characterization instead of a shrug — **two integers generate every constant the model
has, and the ring they generate is disjoint from the measured constants at relative `10^{−4}`**, a
test with `+17` bits of pre-registered power whose asymmetric outcome is that a hit would have cost
the model five bits and the miss confirms it by a twentieth of one.


---

## R55 (task #98) — gravity: the framing anomaly's exponent is the SIGNATURE mod 8 of a finite quadratic form (`σ = 1`, two independent routes, eight `n`), the mode-blind/state-dependent tension dissolves because the loss is RELATIONAL, and background independence is NOT the (G,R,H) theory's to give (2026-07-29)

*Adjudication of DEEP's "Gravity and general relativity in the model". The brief named the
topological-gravity item strongest, asked for the mode-blind vs state-dependent tension to be
resolved, and assigned background independence to the universal theory. Links fetched first:
Wikipedia "Chern–Simons theory" — which turns out to contain **no** framing-anomaly formula, and
that absence is load-bearing below. Arithmetic in `experiments/r55_gravity.py`. Inputs: R45's
tested `c = n^{3/2}ζ₈`, R52's arrow and cone results, R51.2's no-stress-tensor point.*

### R55.0 Verdicts

```text
  draft item                        tag          verdict
  --------------------------------  -----------  -----------------------------------------
  topological gravity + ζ₈ framing  UPGRADED     THE ROUND'S RESULT. The anomaly's exponent
   anomaly (the brief's "strongest") to a NAMED   is computed two independent ways and both
                                    INVARIANT    give 1: (i) the normalised modular anomaly
                                                 ((S/√n)T)³ = ζ₈^1·I at n = 4,8,16,32,64
                                                 (residual ≤ 3.1e−14); (ii) MILGRAM's
                                                 formula on the finite quadratic form
                                                 q(j) = j²/(2n) gives σ ≡ 1 mod 8 at
                                                 n = 4…1024. So the ζ₈ is not a fitted
                                                 phase — it is the SIGNATURE mod 8
  → "= c mod 8", the CS reading      [VOCAB],     the fetched Chern–Simons page contains NO
                                    UNSOURCED    framing-anomaly formula, so there is no
                                                 sourced definition to price against. Per
                                                 mode-12 discipline the central-charge
                                                 conversion is NOT claimed
  no gravitational waves / no        STANDS       correct given R21's empty bulk; and the
   gravitons                                      2+1-D comparison is [VOCAB] (the fetched
                                                 page does confirm CS is a TQFT "without
                                                 metric requirements")
  mode-blind map vs state-dependent  RESOLVED     the tension is a level confusion and it
   loss (the brief's request)                     dissolves on Bulk.lean's own signature:
                                                 BulkHamiltonian takes TWO arguments
                                                 (f, c), so the loss is RELATIONAL, not a
                                                 function of a state. Connection universal,
                                                 comparison state-dependent — which is what
                                                 curvature is about. Law re-verified 8/8
  "the Einstein equation analogue"   DOWNGRADED   a SCALAR accounting identity with no
                                                 indices, no metric and no stress tensor
                                                 (R51.2). Keep "the bulk conservation law"
                                                 [THM]; drop "Einstein equation"
  mode 12 = the equivalence-         KILLED       quantifier error: mode 12 is about OUR
   principle mode                                 ESTIMATES, the equivalence principle is
                                                 about NATURE. Conflating an estimate's
                                                 blindness with an object's property is the
                                                 exact error R39.6 corrected in R38.8
  Schwarzschild = zero-slack         DOWNGRADED   R54.1: the global identity is a fit or a
   saturation                                     tautology depending on how q is read; what
                                                 has content is R42.2's per-shell resolution
  black-hole entropy, 4G ≡ 1         STANDS       deflationary and correct; and R52 sharpens
                                                 it: S_max = n BITS because configurations
                                                 are subsets, so S = A with coefficient 1
  geodesics on a tree                [EXACT],     verified: cone-merge depth = v − v₂(x−y),
                                    trivial      0 violations; the metric IS the 2-adic
                                                 ultrametric and geodesics are unique
  singularities resolved             STANDS,      the terminus μ_1 is in the FUTURE (R52), so
                                    RE-ORIENTED  the resolved singularity is a regular Big
                                                 CRUNCH, not a Big Bang
  background independence at the     KILLED       NOT the (G,R,H) theory's to give: what the
   (G,R,H) level                                  general theory buys is isomorphism-
                                                 invariance, which every mathematical theory
                                                 has. GR's content is that the METRIC IS
                                                 DYNAMICAL, and there is no metric degree of
                                                 freedom here (R52: no spacetime, a filtered
                                                 group). The honest negative STANDS undischarged
```

### R55.1 The strongest item, upgraded: the anomaly's exponent is a signature

R45 simplified the banked metaplectic anomaly to `c = n^{3/2}·ζ₈` and R46 tested it as a formula at
five `n`. The gravity draft reads the `ζ₈` as a framing anomaly. R55's job was to make that exact,
and the exactness available is better than the reading asked for.

**Route (i): the normalised modular anomaly.** Recomputed from scratch with `S = DFT/√n` (unitary)
and `T = diag(τ^{j²})`, `τ` a primitive `2n`-th root:

```text
      n :   4        8        16       32       64
   |((S/√n)T)³|  = 1.00000000 at every n
   arg / (2π/8)  = 1.000000   at every n        residual vs c·I ≤ 3.12e−14
```

**Route (ii): Milgram's formula, which supplies the NAME.** For a finite quadratic form `q` on a
finite abelian group `A`, `Σ_{x∈A} e(q(x)) = √|A|·e(σ/8)` with `σ` the **signature mod 8**. Our form
is `q(j) = j²/(2n)` on `ℤ/n` — exactly the form `T_quad` implements:

```text
      n :  4    8    16   32   64   128  256  1024
   |G|/√n = 1.000000000 at every n
   σ mod 8 =  1    1    1    1    1    1    1    1
```

> **`[EXACT — upgraded from a fitted phase to a named invariant]` **The metaplectic anomaly's
> `ζ₈`-exponent is the SIGNATURE mod 8 of the finite quadratic form `q(j) = j²/(2n)`, and it equals
> `1`** — obtained two independent ways (the modular relation at five `n`; Milgram's Gauss sum at
> eight `n`, up to `n = 1024`) which agree exactly. So the corpus's `ζ₈` is not a numerological
> phase and not merely "an 8th root of unity": **it is `σ = 1`**, a classified invariant of a
> quadratic module, and the reason the anomaly lives in `ℤ[ζ₈]` is Milgram's `mod 8`. This is the
> third rung of the program's own ladder (prose < formula < theorem) for this constant: R12.7 fitted
> it at two `n`, R45 gave the formula, R46 tested it at five, **R55 identifies what it is.****

**And the reading the draft wanted is NOT claimed, on purpose.** The draft says the anomaly is *"a
framing anomaly (`c mod 8`), the Chern–Simons/TQFT fingerprint"*.

> **`[VOCAB, unsourced — and the absence is the finding]` The Wikipedia Chern–Simons page was
> fetched this round and **contains no framing-anomaly formula, no central charge, and no
> `exp(2πic/24)`**. Under mode-12 discipline (price from a formula or theorem, never from prose) the
> conversion `ζ₈ ↦ c mod 24` therefore has **no sourced definition available to this round** and is
> not claimed. What the page does supply is the topological character (a TQFT "without metric
> requirements"), which supports the *qualitative* item — no local degrees of freedom — and nothing
> quantitative. **The honest statement: the anomaly is `σ = 1` (established); calling `σ` a central
> charge requires a source this round did not obtain.** Flagged as a cheap, well-posed follow-up:
> one fetch of a CS/TQFT framing-anomaly source would either land the identification or kill it.**

### R55.2 The tension the brief asked about: the loss is relational, and that is what dissolves it

The draft asserts both *"universality of gravitation = mode-blindness of the fold"* and *"CURVATURE
= the failure of lossless transport across a fold step = BulkHamiltonian"*. Read naively these
conflict: how can a mode-blind map have a state-dependent loss?

**The resolution is in `Bulk.lean`'s signature, and it is decisive.**
`BulkHamiltonian D hv f c = #{y : f and c disagree at BOTH points of the fibre over y}` — **two
arguments**. Re-verified here (`n = 16`, ternary alphabet, 8 random pairs): the law
`BulkHamiltonian + agr = n/2 + |Both|` holds `8/8`, with `agr` ranging `0..6` and the loss `2..8`
over pairs.

> **`[RESOLVED]` **There is no tension, because the two statements are about different objects.**
> The **map** is one fixed operator that reads no labels — that is the mode-blindness. The **loss is
> not a function of a state at all**: it is a functional of a *pair*, distance-like. In relativistic
> language the state-independent object is the **connection** and the state-dependent one is the
> **failure of two things to be transported together** — which is exactly what curvature and
> holonomy are *about*. **So the draft's phrase "curvature = the failure of lossless transport"
> survives verbatim and is the correct reading; what fails is the implicit one-state version of it**,
> and any future statement must keep both arguments. (This also explains why `BulkHamiltonian = 0`
> iff every antipodal fibre contains an agreement — a *relative* flatness condition, not an
> intrinsic one.)**

**And the Einstein-equation name must go.** The law is a scalar identity: no indices, no metric, no
stress tensor (R51.2 established the last point when killing the `Λ`-term reading).

> **`[DOWNGRADED]` Keep `[THM]` for *"capacity = agreement + loss"*, drop *"the Einstein equation
> analogue"*. A conservation law is not a field equation, and claiming tensorial content the object
> does not have is precisely the kind of row R54 spent a round deleting.**

**And "mode 12 IS the equivalence-principle mode" is a quantifier error.** Mode 12 says
`GM/QM ≈ 1` so *our estimates* cannot separate crystal from gas. The equivalence principle says
*nature* does not distinguish composition.

> **`[KILL]` One is a limitation of the instrument, the other a property of the object. R39.6
> corrected exactly this promotion in R38.8 (*"A positive annealed count means the mean-based method
> is silent, not that the truth is different"*), and the same correction applies here. The
> equivalence-principle *reading of the fold* — one operator, no labels — is fine and is R55.2's
> first sentence; **the reading of mode 12 is not.****

### R55.3 Background independence: not the universal theory's to give

The draft: *"If a background-independent formulation exists it would live at the (G,R,H)
classification level (the theory over ALL domains), not within one instance — R55 to assess."*
Assessed:

> **`[KILL]` **What the (G,R,H) level supplies is isomorphism-invariance: theorems about the triple
> that do not depend on a presentation. Every mathematical theory has that.** GR's background
> independence is a different and much stronger statement: **the metric is a dynamical variable**,
> and solutions are equivalence classes of *metrics* under diffeomorphism. In this model there is no
> metric degree of freedom to be dynamical — R52.5: the object is a **filtered group**, not a
> spacetime, and the filtration is canonical (the chain `μ_{2^k}` is unique in a cyclic 2-group). So
> quantifying over domains changes *which fixed background* one works over; it does not make any
> background dynamical. **The honest negative stands, undischarged, and it should be recorded as
> undischargeable at this level rather than deferred to a future theory.****

A sharper way to say the same thing, and it is the round's second-best line: **the filtration is
canonical, so there is nothing to be diffeomorphism-invariant *under*.** Where GR has a gauge group
acting on geometries, this object has a *unique* geometry and its symmetry group (Galois ×
block-groupoid, R55/R40) acts *within* it. That is the structural reason the analogue is absent, and
it is a theorem about cyclic 2-groups rather than a gap in our development.

### R55.4 The rows that stand, briefly, and one that R54 already moved

* **No gravitational waves, no gravitons.** Correct: R21/FoldTrans's empty interior means no
  propagating bulk degrees of freedom. The 2+1-D comparison is `[VOCAB]` and the fetched page
  supports only the qualitative "topological, no metric requirements".
* **Black-hole entropy, `4G ≡ 1`.** Deflationary and right, and R52 sharpens it: `S_max = n`
  **bits** precisely because every configuration is a subset (R48.5), so `S = A` with coefficient
  exactly 1 and there is no `1/4` to explain away — the model *has no independent `G`*, which is a
  statement about units, correctly tagged.
* **Geodesics.** Verified: the cone-merge depth is `v − v₂(x−y)` with 0 violations over all pairs at
  `n = 32`, so the bulk metric *is* the 2-adic ultrametric and the geodesic through the meet is
  unique. `[EXACT]`, and trivial — "free fall is the fold path" has nothing to vary.
* **Singularities resolved by finiteness.** Stands, **re-oriented**: `μ_1` is the *terminus of time*
  (R52.2), so the model's resolved singularity is a regular **Big Crunch**, not a Big Bang. Anything
  written about "the singularity" must say which end.
* **Schwarzschild = zero-slack saturation.** Already downgraded at R54.1: the global identity is a
  fit or a tautology depending on how `q` is read, and R42.2's thirteen per-shell identities are
  where the content is. R55 does not re-litigate it.

### R55.5 What changed

```text
   ADDED  [EXACT] the metaplectic anomaly's ζ₈-exponent IS the SIGNATURE mod 8 of the finite
                  quadratic form q(j) = j²/(2n), and it equals 1 — two independent routes:
                  ((S/√n)T)³ = ζ₈^1·I at n = 4..64 (residual ≤ 3.1e−14) and Milgram's Gauss
                  sum at n = 4..1024. Third rung of the ladder for this constant: fitted (R12.7)
                  → formula (R45) → tested (R46) → IDENTIFIED (R55)
   ADDED  [RESOLVED] the mode-blind/state-dependent tension is a level confusion:
                  BulkHamiltonian(f, c) takes TWO arguments, so the loss is RELATIONAL. Map =
                  connection (universal); loss = failure to co-transport (state-dependent) —
                  which is what curvature is about. Law re-verified 8/8 at n = 16
   ADDED  [EXACT] the bulk metric IS the 2-adic ultrametric: cone-merge depth = v − v₂(x−y),
                  0 violations over all pairs at n = 32; geodesics unique by the tree property
   ADDED  [EXACT] background independence is UNDISCHARGEABLE at the (G,R,H) level, and the
                  reason is a theorem about cyclic 2-groups: THE FILTRATION IS CANONICAL, so
                  there is nothing to be diffeomorphism-invariant under. What the general theory
                  buys is isomorphism-invariance, which every mathematical theory has
   ADDED  [RE-ORIENTED] the resolved singularity is a regular Big CRUNCH: μ_1 is the terminus of
                  time (R52.2), not the origin
   KILLED         "mode 12 IS the equivalence-principle mode" — quantifier error (an estimate's
                  blindness vs an object's property); same correction as R39.6 on R38.8
   KILLED         background independence as a deliverable of the universal theory
   DOWNGRADED     "the Einstein equation analogue" → "the bulk conservation law" [THM]: a scalar
                  identity with no indices, no metric, no stress tensor (R51.2)
   NOT CLAIMED    the Chern–Simons central-charge conversion (ζ₈ ↦ c mod 24): the fetched CS page
                  has NO framing-anomaly formula, so under mode-12 discipline there is nothing to
                  price against. Cheap well-posed follow-up: one sourced fetch decides it
   STANDS         no gravitational waves/gravitons (empty bulk); 4G ≡ 1 as units, sharpened by
                  R52's n-bit register (S = A with coefficient 1)
```

**The finding, in one sentence.** The brief's designated strongest item pays off, and it pays off as
arithmetic rather than as a physics name: the `ζ₈` in the metaplectic anomaly **is the signature mod
8 of the finite quadratic form `q(j) = j²/(2n)`, and that signature is `1`** — established twice
independently (the normalised modular relation `((S/√n)T)³ = ζ₈` at five `n`, and Milgram's Gauss
sum at eight `n` up to `1024`), which turns a constant the corpus had *fitted*, then *formulated*,
then *tested*, into one it can now **name**; the framing-anomaly reading itself is left unclaimed
because the fetched Chern–Simons source contains no framing-anomaly formula and the program does not
price from prose; the mode-blind/state-dependent tension the brief asked about dissolves the moment
one reads `Bulk.lean`'s signature — **the loss takes two arguments, so it is relational, exactly as
curvature is** — while the "Einstein equation" name goes (a scalar identity has no tensor content)
and "mode 12 is the equivalence-principle mode" dies on the same quantifier error the program has
already corrected once; and background independence turns out **not** to be the universal theory's
to give: the `μ_{2^k}` chain is *canonical*, so there is nothing for a diffeomorphism group to act
on, and the honest negative is not deferred but permanent.


---

## R56 (task #99) — p-adic Hodge theory CANNOT reach our wall (it compares p to p; our tension is p to ∞), the theory that DOES is height theory and the corpus has been running it since 2026-07-21, and the fold's true name is the LUBIN–TATE `[2]`, not Serre–Tate (2026-07-29)

*Adjudication of DEEP's Tier 3 ("the period-comparison route") and its p-adic-Teichmüller second
seed. Links fetched first: Wikipedia "p-adic Hodge theory" and "Formal group law" (Lubin–Tate
section). Standing rule "grep notes/ before external sweeps" applied and it decided the round.
Arithmetic in `experiments/r56_padic_hodge_teichmuller.py`. Correction (d) is the round's hinge: the
failing place is `∞`.*

### R56.0 Verdicts

```text
  item                              tag          verdict
  --------------------------------  -----------  -----------------------------------------
  "does Fontaine machinery          KILLED,      NO, and the reason is one sentence: p-adic
   recognize the mode-12 wall?"     structurally Hodge theory compares "algebraic de Rham
                                                 cohomology and p-adic étale cohomology"
                                                 (verbatim) — BOTH at the place p. Every
                                                 period ring B_dR, B_crys, B_st is p-adic;
                                                 the fetched page contains NO archimedean
                                                 place anywhere. Our tension is p vs ∞
  → and even if it applied           [EXACT]      it would have nothing to improve: the
                                                 p-adic side is already a THEOREM
                                                 (pow_dvd_sepRes_twistPoly_dyadic) and
                                                 EXTREMAL (R42.3/R44.1: the smallest nonzero
                                                 multiple of p^M has absolute value exactly
                                                 p^M). Zero slack to trade
  → the REDIRECT, and the round's    ALREADY      the mature theory whose job IS comparing
    finding                          OWNED        finite-place divisibility with archimedean
                                                 size is HEIGHT THEORY (Mahler measure,
                                                 resultant heights, Liouville/Roth). And
                                                 `notes/heights_and_the_window.md`
                                                 (2026-07-21) already names it: "the fifth
                                                 source of inequality is height theory —
                                                 archimedean size against p-adic
                                                 divisibility", with a §9 re-audit verdict
                                                 PROMOTE TO THM. Tier 3's question was
                                                 answered affirmatively eight days earlier,
                                                 under a different name
  "the fold IS the canonical         CORRECT,     the claim SURVIVES and gets its right
   Frobenius lift"                   RENAMED      name: e(T) = (1+T)²−1 = 2T+T² satisfies
                                                 both source conditions verbatim
                                                 (e = pT + higher; e ≡ T^p mod p at p = 2),
                                                 so it is a LUBIN–TATE lift of Frobenius on
                                                 the formal multiplicative group over ℤ₂,
                                                 restricting to x ↦ x² on the 2^v-torsion
  → but NOT of the working field      [EXACT]      x ↦ x^p is the IDENTITY on μ_n whenever
                                                 n ∣ p−1 (verified at six (n,p) cells;
                                                 R43.4's ord_{2^k}(p) = 1). The fold is no
                                                 Frobenius of F_p
  → and NOT a lift of a group map     [EXACT]      μ_{2^k} is INFINITESIMAL in char 2
                                                 (x^{2^k}−1 = (x−1)^{2^k}), so there is no
                                                 char-2 group of 2-power roots of unity to
                                                 be a lift OF. The lift exists at the level
                                                 of FORMAL groups only
  Serre–Tate as the standard          KILLED       Serre–Tate's content is the CHOICE of lift
                                                 among a MODULI of lifts; G_m has a canonical
                                                 unique lift, so there is no choice. Third
                                                 appearance of "this object has no moduli"
  p-adic Teichmüller (Mochizuki)      KILLED,      it requires a HYPERBOLIC curve. Our domain
                                    structurally sits in G_m = P¹∖{0,∞}, χ = 2−2g−#punct = 0
                                                 — the excluded borderline case. No
                                                 indigenous bundles, no objects, nothing
  "time evolution = iterated          EXACT with   correct once scoped: it is a statement
   Frobenius at the place 2"          A SCOPE      about the place-2 structure of the DOMAIN,
                                                 not about the arithmetic of the coefficient
                                                 field, where Frobenius is the identity
```

### R56.1 The kill: p-adic Hodge theory compares the wrong pair of places

Source, verbatim: the theory compares *"algebraic de Rham cohomology and p-adic étale cohomology"*
for schemes over *p-adic local fields*; `B_dR` is *"a filtered ring … to compare de Rham and étale
cohomology"*; `B_cris` carries *"`G_K`-action, a 'Frobenius' `φ`, and a filtration"*; `B_st` adds
*"a 'monodromy operator' `N`"*. And the fetched page's own summary of the place structure: **"There
are NO archimedean places or absolute values mentioned anywhere in this article. The theory
exclusively concerns p-adic (non-archimedean) local fields and their Galois representations."**

Now correction (d), which the handoff supplied as an input: R42.3 and R44 established that
`NormBound`'s audit is a **three-place** product-formula argument, `{2, p, ∞}`, in which the
`p`-adic side is a theorem, the place 2 supplies the multiplicity *count*, and **`∞` is the place
that fails**.

> **`[KILL, structurally]` **p-adic Hodge theory compares `p` to `p`. Our tension is `p` to `∞`.**
> The machinery is not merely unhelpful here — it is a comparison of the wrong pair, and no amount
> of crystalline/semistable refinement changes which places its period rings live at. The Tier 3
> dichotomy therefore resolves on the negative branch, and it resolves in one sentence rather than
> in a survey.
>
> **And the second kill makes the first moot.** Even granting the frame, there would be nothing to
> gain: the `p`-adic side of the audit is *already* a machine-checked theorem and is **extremal** —
> R42.3 measured that the smallest nonzero multiple of `p^M` has absolute value exactly `p^M`
> (checked at four `(p,M)`), and R44.1 restated it in Tate's own currency: **no slack anywhere on
> the `p`-adic side to trade.** A better `p`-adic tool would improve a step that has no room in it.**

Named casualties, for the record: crystalline comparison, Ax–Sen–Tate, almost purity — all
`[KILLED]` as routes, all for the same one reason.

### R56.2 The redirect, and the round's finding: the corpus already answered Tier 3's question

Tier 3's question is good: *"if the model is right that it is ONE object seen at two places, then
mature mathematics should RECOGNIZE the mode-12 wall."* The candidate it names is wrong; the
question's answer is **yes**, and the corpus supplied it eight days before the question was asked.

**The theory whose subject matter is exactly "finite-place divisibility against archimedean size"
is height theory** — Mahler measure, resultant heights, and the Liouville/Roth family of
size-versus-divisibility arguments. R42.3 already used the right word (*"the audit is a
Liouville-type argument with three places"*). And `notes/heights_and_the_window.md` (2026-07-21)
opens with exactly Tier 3's thesis:

> *"The candidate thesis of this note: **the fifth source of inequality is height theory** —
> archimedean size against p-adic divisibility — the one mechanism that never consumed Galois
> rigidity and therefore never lost it to the rank collapse."*

and its §9 independent re-audit records **"OVERALL VERDICT: PROMOTE TO THM (threshold statement
survives verbatim; four sub-claims corrected, none load-bearing)"**, with the mechanism run through
three independent slicings (frequency-side, prime-side, Galois-orbit-side) and the open front
narrowed to *"a single number: the exponent `2/γ` against the deployed `2..4`."*

> **`[FINDING — Tier 3 is already discharged, affirmatively, by existing work]` The validation
> question "does mature mathematics recognize our wall as a comparison problem?" has the answer
> **yes: it is a height problem**, and the corpus has been running that mathematics as its *fifth
> source of inequality* since 2026-07-21, with a THM-promoted threshold statement and a named open
> exponent. **So Tier 3 does not need a new route; it needs to point at the route the program
> already owns.** The value of this round is therefore a redirect plus a deletion: delete the
> p-adic Hodge branch (wrong pair of places), and record that the "deep-mathematical consistency"
> tier is *satisfied* — by Mahler measure and resultants, not by Fontaine.**
>
> Consistency check, and it is exact: R44's prohibition says every proof of `harith` needs an
> archimedean size input or an exact global evaluation. **Height theory is precisely the
> archimedean-size-input class.** So the prohibition and the fifth source agree — the only legal
> instrument and the mechanism family the corpus converged on are the same thing, reached
> independently from strong approximation (R44) and from the window dichotomy
> (`heights_and_the_window.md`).**

### R56.3 The fold's true name: Lubin–Tate `[2]`, with two corrections of scope

The draft's second seed: *"canonical Frobenius liftings are its central objects, and **our fold IS
the canonical lift of the 2-Frobenius on the multiplicative group** … time evolution = iterated
Frobenius at the place 2."*

**It is correct, and the source supplies the exact standard.** Wikipedia "Formal group law",
verbatim: a Lubin–Tate `e` may be *"any power series such that `e(x) = px +` higher-degree terms
and `e(x) = x^p mod p`"*, and *"All the group laws for different choices of `e` satisfying these
conditions are strictly isomorphic."* Checked at `p = 2` for the multiplicative formal group:

```text
   e(T) = (1+T)² − 1 = 2T + T²
   condition 1  e = pT + higher, p = 2 :  linear coefficient 2            ✓
   condition 2  e ≡ T^p (mod p), p = 2 :  e mod 2 = T²                   ✓
   restriction to the 2^v-torsion (T = x−1, 1 + e(T) = (1+T)² = x²) :
       the fold x ↦ x², i.e. j ↦ 2j on ℤ/2^v                             ✓ (v = 3,4,5)
```

> **`[EXACT, renamed]` **The fold is the Lubin–Tate endomorphism `[2]` of the formal
> multiplicative group over `ℤ₂`, and `[2]` is a lift of Frobenius in exactly the source's sense.**
> DEEP's claim stands. Two corrections of record, both load-bearing:
>
> **(i) The standard is LUBIN–TATE, not SERRE–TATE.** Serre–Tate theory is about *ordinary abelian
> varieties* and its content is the **choice** of canonical lift among a moduli of lifts. `G_m` is
> not an abelian variety and has a canonical *unique* lift — no moduli, no choice, nothing for
> Serre–Tate coordinates to coordinatize. **Third appearance of "this object has no moduli"**
> (R46: no `τ`; R47.3: the aspect inventory; here: no Serre–Tate coordinate), and by now the
> pattern is worth stating as a rule: *any frame whose content is a choice within a moduli space
> is empty for this object.*
>
> **(ii) The lift lives at the place 2, and the crystal's coefficients live at the place `p`.**
> Verified at six cells: `x ↦ x^p` is the **identity** on `μ_n` whenever `n ∣ p−1`, which is
> R43.4's theorem (`ord_{2^k}(p) = 1` at every level, "totally split at every shell by
> construction"). So the fold is **not any Frobenius of the working field.** And it is not the lift
> of a *group* map either: `μ_{2^k}` is **infinitesimal in char 2** (`x^{2^k} − 1 = (x−1)^{2^k}`,
> so `μ_{2^k}(F̄_2) = {1}`), so there is no char-2 group of 2-power roots of unity to lift. The
> lift is a statement about **formal** groups, and only there.
>
> **So "time evolution = iterated Frobenius at the place 2" is exact with a scope:** it describes
> the place-2 structure of the **domain** (the tower, i.e. R43.1's exponent projections whose limit
> is `ℤ₂`), and says nothing about the arithmetic of the field the code is written over — where
> Frobenius does nothing at all. The clock does get a proper name, and the name is `[2]`.**

### R56.4 p-adic Teichmüller: killed on the Euler characteristic

Mochizuki's theory concerns *hyperbolic* curves.

```text
   P¹                     g = 0, 0 punctures :  χ =  2   hyperbolic: no
   G_m = P¹∖{0,∞}         g = 0, 2 punctures :  χ =  0   hyperbolic: NO — the borderline
   P¹∖{0,1,∞}             g = 0, 3 punctures :  χ = −1   hyperbolic: yes
   genus-2 curve          g = 2, 0 punctures :  χ = −2   hyperbolic: yes
```

> **`[KILL, structurally]` `μ_n` sits inside `G_m = P¹∖{0,∞}`, whose Euler characteristic is **0**
> — the **excluded borderline case**, exactly one puncture short of hyperbolic. So p-adic
> Teichmüller theory has no object here: no indigenous bundles, no uniformization, no canonical
> Frobenius lifting *in its sense*. The draft's one "exact-looking contact" (canonical Frobenius
> liftings) is real but belongs to the elementary Lubin–Tate case of §R56.3, which predates
> Mochizuki by three decades and is a page of power series. **The theory is `[VOCAB]` and the
> reason it is `[VOCAB]` is a single integer.****

Worth noting the near-miss precisely, because it is the kind of thing a later round would otherwise
re-explore: **one more puncture would do it.** `P¹∖{0,1,∞}` is hyperbolic and is the home of the
whole anabelian/Teichmüller apparatus. Our object is `P¹` minus *two* points because the domain is a
**group** (`G_m`), and a group structure is exactly what forbids the third puncture. So the
obstruction is not an accident of presentation: **the object is non-hyperbolic because it is a
group, and it is a code crystal because it is a group** (R33.1: an evaluation code lives on an
abelian group). The two facts have one cause.

### R56.5 What changed

```text
   ADDED  [KILL] p-adic Hodge theory cannot reach the wall: it compares de Rham to p-adic
                 étale — BOTH at p — and the fetched page has NO archimedean place anywhere,
                 while correction (d) puts our failing place at ∞. Crystalline comparison,
                 Ax–Sen–Tate and almost purity all die on the same one reason
   ADDED  [EXACT] and it would be moot anyway: the p-adic side is already a theorem and is
                 EXTREMAL (smallest nonzero multiple of p^M has absolute value exactly p^M),
                 so there is no slack for a better p-adic tool to take
   ADDED  [FINDING] the theory that DOES compare finite-place divisibility with archimedean
                 size is HEIGHT THEORY, and notes/heights_and_the_window.md (2026-07-21)
                 already names it "the fifth source of inequality" with a §9 re-audit verdict
                 PROMOTE TO THM. Tier 3's question is answered AFFIRMATIVELY by existing work,
                 eight days earlier, under a different name — the tier needs a pointer, not a
                 route
   ADDED  [EXACT] and this agrees with R44's prohibition: height theory IS the archimedean-
                 size-input class, so the only legal instrument and the corpus's converged
                 mechanism family are the same thing, reached independently
   ADDED  [EXACT, renamed] the fold IS a Frobenius lift, in the verbatim source sense:
                 e(T) = (1+T)²−1 = 2T+T² satisfies e = pT+higher and e ≡ T^p mod p at p = 2,
                 so it is the LUBIN–TATE [2] of the formal multiplicative group over ℤ₂,
                 restricting to x ↦ x² on the 2^v-torsion (checked v = 3,4,5)
   ADDED  [EXACT] two scope corrections: x ↦ x^p is the IDENTITY on μ_n when n ∣ p−1 (six
                 cells; R43.4), so the fold is no Frobenius of the working field; and μ_{2^k}
                 is INFINITESIMAL in char 2, so there is no group map to lift — the lift is
                 formal-group-level only
   ADDED  [RULE] third appearance of "this object has no moduli" (R46, R47.3, here) — stated as
                 a rule: any frame whose content is a CHOICE within a moduli space is empty here
   ADDED  [EXACT] p-adic Teichmüller is killed on one integer: G_m = P¹∖{0,∞} has χ = 0, the
                 excluded borderline. And the obstruction has a cause shared with the object's
                 definition — it is non-hyperbolic BECAUSE it is a group, and it is a code
                 crystal because it is a group
   KILLED        Serre–Tate as the relevant standard (its content is a choice among lifts;
                 G_m's lift is unique)
   SCOPED        "time evolution = iterated Frobenius at the place 2" — exact, about the
                 DOMAIN's place-2 structure, silent about the coefficient field
```

**The finding, in one sentence.** Tier 3 asked whether mature mathematics recognizes the mode-12
wall and nominated p-adic Hodge theory; the nomination fails on a single structural fact — **Fontaine's
theory compares de Rham to `p`-adic étale, both at the place `p`, and contains no archimedean place
at all, whereas correction (d) puts our failing place at `∞`** — and it would be moot even if it
applied, since the `p`-adic side of the audit is already a theorem with provably zero slack; but the
*question* has an affirmative answer, and the corpus supplied it eight days earlier under another
name: the mathematics of *"archimedean size against `p`-adic divisibility"* is **height theory**,
which `notes/heights_and_the_window.md` already identifies as the program's fifth source of
inequality and carries at THM level, and which is exactly the archimedean-input class R44's
prohibition says every proof must contain — two independent routes converging on one mechanism
family; meanwhile the round's second seed survives with its name fixed: **the fold is the Lubin–Tate
`[2]` of the formal multiplicative group over `ℤ₂`**, a genuine Frobenius lift by the source's own
two conditions, but at the place 2 and at the level of formal groups only — Frobenius on the
coefficient field is the identity and `μ_{2^k}` has no char-2 reduction — while Serre–Tate and
Mochizuki's theory both fail for reasons this object keeps producing: it has **no moduli**, and it is
**not hyperbolic**, because it is a group.


---

## R57 (task #100) — instantons SURVIVE where defects died (action, not homotopy: `A = Ω·p^{−q}` IS `exp(S − βE)`), admissibility TRIVIALIZES the whole reciprocity family (every Hilbert symbol of `(a, p)` is `+1`), and the `ζ₈` anomaly's home is the WEIL INDEX, not the Hilbert symbol (2026-07-29)

*Adjudication of DEEP's fifth seed batch (instantons, étale `π₁`, anabelian geometry, class field
theory, gravitational instantons) and its Hilbert-symbol addendum. Arithmetic in
`experiments/r57_instantons_cft_hilbert.py`. Inputs: R42.4's empty defect classification, R43.4's
residue degrees, R55's `σ = 1`, R56.4's `χ(G_m) = 0`.*

### R57.0 Verdicts

```text
  pre-registered candidate           tag          verdict
  ---------------------------------  -----------  ----------------------------------------
  instantons: sporadics as tunneling  [EXACT] —    SURVIVES, and the pre-registered
   events, A as fugacity, A < 1 as    THE FINDING  adjudication against R42's defect reading
   the dilute-gas transition                       resolves with a reason: a DEFECT is
                                                   classified by HOMOTOPY (empty here,
                                                   π_k = 0 by discreteness) and an INSTANTON
                                                   is weighted by an ACTION (which exists:
                                                   E = q). A = Ω·p^{−q} IS exp(S − βE)
                                                   identically, so R13's A < 1 IS the
                                                   dilute-gas condition F = E − TS > 0
  class field theory / Artin          [VOCAB],     correctly named and ELEMENTARY: the
   reciprocity as "the universe-      5th NAME     admissibility condition is the cyclotomic
   prime condition"                                splitting law, which follows from Φ_n mod
                                                   p and needs no Artin machinery. FIFTH name
                                                   for one fact. Hygiene recommendation filed
  Hilbert symbol = the exact home     CORRECTED    off by a factor 4 in the order of the
   of the ζ₊ anomaly                               group: the Hilbert symbol is μ₂-valued,
                                                   our anomaly is μ₈-valued. The exact home
                                                   is the WEIL INDEX, which R55 identified as
                                                   Milgram's signature mod 8
  the two-place product formula        KILLED       computed on the only natural pair: (2,p)_2
   (a,b)_2·(a,b)_p = 1 as "the wild                = (2,p)_p = (2,p)_∞ = +1 at every
   place determines the arithmetic"                admissible p. Admissibility forces
                                                   p ≡ 1 mod 8, so −1 and 2 are BOTH squares
                                                   mod p and every symbol (a,p)_v with
                                                   a ∈ ⟨−1,2⟩ is trivial. TRUE and CONTENTLESS
  → and the class-level consequence    [EXACT]      ADMISSIBILITY TRIVIALIZES EVERY QUADRATIC
                                                   RECIPROCITY INVARIANT OF (2, p): Legendre,
                                                   Artin, residue degree, Hilbert symbols at
                                                   all places. The reciprocity family is
                                                   retired as a CLASS
  étale π₁: the tower as the 2-part    [EXACT],     true, and it is R43.1's ℤ₂ reached from
   of π₁^ét(G_m)                      5th NAME     the geometric side. Zero new objects
  anabelian: does Galois × groupoid    KILLED       π₁^ét(G_m) = ℤ̂ is the SAME for every such
   determine the object?                            curve, so it reconstructs NOTHING;
                                                   anabelian needs hyperbolicity and
                                                   χ(G_m) = 0 (R56.4). The anchored
                                                   classification recovers configurations
                                                   from syndromes — data from invariants, a
                                                   coding statement, not a variety from π₁
  gravitational instantons             KILLED       one line: they are complete Riemannian
                                                   4-manifolds; no metric degree of freedom
                                                   (R55.3), empty bulk (R21)
```

### R57.1 The finding: instantons land, and the reason is that this model has an action and no topology

R42.4 killed the topological-defect reading of sporadics, and killed the `A < 1` freeze-out as
"defect confinement", on the grounds that `A` is an annealed count and *"a first-moment crossover is
not a topological phenomenon: nothing is protected, nothing is quantized"*. The seed asked for the
instanton reading to be adjudicated against that. It adjudicates the other way, and the contrast is
exactly diagnostic.

**The dictionary is an identity, not an analogy.** `BOLTZMANN.TEMPERATURE.IS.LOG.P` banked
`A = Ω·p^{−q}` with `Ω = C(n,t)C(n−t,t)`, `β = log p`, `E = q` (= the band constraints a pair
satisfies *by accident*), and `A < 1 ⟺ F = E − TS > 0`. Written the instanton way:

```text
   A  =  Ω · p^{−q}  =  e^{S} · e^{−βE}  =  exp(S − βE)
         ↑ entropy factor    ↑ ONE-INSTANTON FUGACITY e^{−(action)}

   n        t       q      log₂Ω        βE/ln2       log₂A       A<1   F>0
   32       2       8      17.7191      52.7993      −35.0802    yes   yes
   32       3      12      24.1114      79.1990      −55.0876    yes   yes
   64       2      10      21.8622      75.9246      −54.0624    yes   yes
   32       8       2      42.8147      13.1998      +29.6149    no    no
   2^20  520192   4096   1109482.13   1048576.00     +60906.13   no    no
```

(Scope note kept in the script: `Ω` counts **pairs**, so this `A` is R13's pair-census annealed
count, *not* R40.2's single-configuration prize margin of `−56.49` bits. Different objects; only the
identity is being verified.)

> **`[EXACT]` **The instanton reading survives, and the reason the defect reading died is the reason
> this one lives:**
>
> ```text
>    a DEFECT   is classified by HOMOTOPY  — and π_k = 0 for every k ≥ 1 here, because the
>                                            vacuum manifold is finite and discrete (R42.4)
>    an INSTANTON is weighted by an ACTION  — and an action exists here: E = q, the count of
>                                            band constraints satisfied BY ACCIDENT
> ```
>
> **This model has an action and no topology.** So `A = Ω·p^{−q} = exp(S − βE)` is *literally* a
> one-instanton dilute-gas weight — fugacity `e^{−βE}` times entropy `e^{S}` — and **R13's collapse
> criterion `A < 1` IS the dilute-gas condition.** R42's kill and R57's survival are one fact seen
> twice, and the fact is a clean triage rule for future physics seeds: **action-based frames can
> land here; homotopy-based frames cannot.****

**And the one thing this does not yet establish, pre-registered so a later round can settle it.**
A dilute *gas* is the statement that the multi-instanton sum **exponentiates** (`Z ≈ e^{A}`). Only
the one-instanton weight is verified here.

> **`[PRE-REGISTERED TEST]` Does the full annealed generating function behave like `exp(A)`? The
> corpus has the machinery to ask: the two-replica identity `Σ_z N(z)² = C(n,m̄) + Σ_t |Π_t|·C(n−2t,
> m̄−t)` is a sum over collision multiplicities `t`, which is the natural multi-instanton index. **If
> that sum exponentiates, the model has a genuine dilute-gas expansion and the instanton frame
> becomes a computational tool rather than a naming; if it does not, only the one-instanton weight
> is exact.** Cheap at census scale, and it is the honest next step for this angle.**

### R57.2 Admissibility trivializes the whole reciprocity family — the class-level kill

The addendum's contact (ii) hopes the product formula `Π_v (a,b)_v = 1` collapses to
`(a,b)_2·(a,b)_p = 1`, so that *"the symbol at the wild place 2 DETERMINES the symbol at `p`"*. First
a scoping correction: the product formula is a statement about a **chosen pair** `(a,b) ∈ ℚ^×`, not a
property of the problem — "our two nontrivial places" only makes sense once `a, b` are named. On the
only natural pair, `(a,b) = (2, p)`:

```text
   p (admissible)   p mod 8   (2/p)   (−1/p)   (2,p)_2   (2,p)_p   (2,p)_∞   product
        17             1        +1      +1        +1        +1        +1        +1
        97             1        +1      +1        +1        +1        +1        +1
       193             1        +1      +1        +1        +1        +1        +1
       257             1        +1      +1        +1        +1        +1        +1

   and for a ∈ {−1, 2, −2, 4, 8, −8, 2^20} :  ((a,p)_2, (a,p)_p, (a,p)_∞) = (+1, +1, +1)
```

> **`[KILL]` **Every symbol is `+1`.** The structural reason is one line: admissibility
> `p ≡ 1 mod 2^v` with `v ≥ 3` forces `p ≡ 1 mod 8`, so **both `−1` and `2` are squares mod `p`**,
> hence every symbol `(a, p)_v` with `a` in the group generated by `−1` and `2` is trivial at every
> place. So the hoped-for statement is *true and contentless*: the wild place determines the symbol
> at `p` because both are `+1`.**
>
> **`[EXACT — the class-level consequence, and it is the round's second finding]` This is not a
> failure of one guess; it retires a family. **Admissibility trivializes every quadratic-reciprocity
> invariant of the pair `(2, p)`:** the Legendre symbol `(2/p) = +1`; the Artin symbol / Frobenius at
> `p` is the identity; the residue degree is `1` at every tower level (R43.4); and the Hilbert
> symbols `(2,p)_v` are `+1` at every place, including the wild one. **No reciprocity-flavoured
> invariant can carry information about this instance, by construction** — which is the same shape as
> R44's strong-approximation prohibition (a whole class of routes excluded in principle rather than
> measured to lose) and the same shape as R43.4's "no consumer" theorem. Fourth instance of the
> program's *"the arithmetic is trivial by construction"* pattern.**

**And the `ζ₈` home is corrected.** Contact (i) claims *"the Hilbert symbol IS the 2-cocycle of the
metaplectic cover — the exact algebraic home of our `ζ₈` anomaly"*.

> **`[CORRECTION]` **Off by a factor of 4 in the order of the group.** The Hilbert symbol is
> `μ₂`-valued (`±1`; it is the cocycle of the *double* cover), while R55 established that our anomaly
> is `ζ₈` of order **8** — exponent exactly `1`, at five `n`. A `μ₂`-valued invariant cannot be the
> home of a `μ₈`-valued one. **The exact home is the WEIL INDEX `γ(q) ∈ μ₈`, and R55 already named
> which one: Milgram's signature mod 8, `σ = 1`.** The two invariants are *related* — the Weil index's
> transformation law is where Hilbert symbols appear — but the identification as stated is wrong, and
> the corrected version is strictly more informative because `σ` is a classified invariant of the
> quadratic module rather than a symbol of a pair. R58 should carry the corrected form into the
> Brauer frame: a signature mod 8 is a quadratic-form invariant, hence `Br[2]`/Witt-group territory,
> not a `(a,b)_v` computation.**

### R57.3 Class field theory: correctly named, elementary, and the fifth name for one fact

The seed calls CFT *"the exact one"*: Kronecker–Weber makes `ℚ(ζ_n)` the abelian extensions, and
`p ≡ 1 mod n` is the complete-splitting law, so *"the universe-prime condition is Artin reciprocity
for the cyclotomic field"*.

> **`[VOCAB — correct and elementary]` The naming is right: Frobenius at `p` in
> `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^×` is the class of `p mod n`, so admissibility says the Artin symbol is
> trivial. But the *content* is the cyclotomic splitting law, which follows from the factorisation of
> `Φ_n` mod `p` and needs none of Artin reciprocity's machinery — it is the case of CFT one proves
> first and by hand. **Same verdict shape as R45's "Langlands here is GL(1), i.e. class field theory,
> i.e. what R44 already used": a correct name, zero new objects.****

**And the hygiene finding, which is worth more than the naming.** This single fact now has **five**
names in the corpus:

```text
   (1) R43.4  residue degree / Frobenius order ord_{2^k}(p) = 1 at every tower level
   (2) R44    p splits completely, so the primes above p have degree 1 and Norm(𝔭) = p
   (3) R45    the Langlands content is GL(1) = class field theory = already spent
   (4) R56    x ↦ x^p is the IDENTITY on μ_n, so the fold is no Frobenius of F_p
   (5) R57    the admissibility condition IS the Artin/cyclotomic splitting law
```

> **`[HYGIENE]` Five names, one fact, and exactly one consequence anywhere in the corpus (R43.4: the
> tower fingerprint is identically 1, so it has no consumer — a theorem, not a search failure).
> **Recommendation: the corpus should stop renaming `p ≡ 1 mod n`.** Any future seed that arrives at
> "splitting", "Frobenius", "residue degree", "Artin symbol" or "reciprocity" should be checked
> against this list first and closed as a rename unless it produces a consequence R43.4 does not.
> This is the arithmetic twin of R41.2's warning about dimensional language for the tower.**

### R57.4 Étale `π₁`, anabelian, and gravitational instantons

**Étale `π₁`: exact, and the fifth name for `ℤ₂`.** The connected degree-`d` covers of `G_m` are
`x ↦ x^d`, so the 2-power covers are exactly the fold tower, with kernel `μ_{2^k}` on `μ_n` and image
`μ_{n/2^k}` (tabulated in the script at `v = 6`). Their inverse limit is the 2-part of `π₁^ét(G_m)`,
which is `ℤ₂`.

> **`[EXACT, not new]` This is R43.1's `lim←(μ_{2^k}, squaring) = ℤ₂` reached from the geometric side
> instead of the group-theoretic one. Same object, and R43 already extracted the content (the two ends
> of the tower are Pontryagin dual; the completion adds no Fourier mode). **Zero new objects, and the
> `μ_{2^k}` kernels are exactly R52.1's past cones** — three frames, one fibration.**

**Anabelian: killed, and R56.4 had already decided it.**

> **`[KILL]` Anabelian reconstruction requires a **hyperbolic** curve, and `χ(G_m) = 2−2g−#punct = 0`
> (R56.4) — the excluded borderline. Worse for the hope: `π₁^ét(G_m) = ℤ̂` is **the same for every**
> `G_m` over every algebraically closed field of characteristic 0, so it reconstructs *nothing*; there
> is no anabelian information to extract even in principle. **And the anchored classification is a
> different kind of reconstruction entirely:** it recovers *configurations from syndromes* — data from
> invariants, a coding statement — not a variety from its fundamental group. The two senses of
> "reconstruction" share a word and nothing else.**

**Gravitational instantons: killed in one line, as pre-registered.**

> **`[KILL]` They are complete Riemannian 4-manifolds with curvature conditions. This model has no
> metric degree of freedom (R55.3: the filtration is canonical, there is nothing for a diffeomorphism
> group to act on) and an empty bulk (R21). No object, no analogy worth a table row. The seed's own
> "expected VOCAB, kill fast" was right.**

### R57.5 What changed

```text
   ADDED  [EXACT — the finding] the INSTANTON reading survives where the DEFECT reading died,
                  and the discriminant is stated: defects need HOMOTOPY (π_k = 0 here, R42.4),
                  instantons need an ACTION (E = q exists). A = Ω·p^{−q} = exp(S − βE)
                  identically, so R13's A < 1 IS the dilute-gas condition F = E − TS > 0
                  (verified at six cells including three with A < 1)
   ADDED  [RULE]  a triage rule for future physics seeds: this model has an action and no
                  topology, so action-based frames can land and homotopy-based frames cannot
   ADDED  [PRE-REGISTERED TEST] does the multi-instanton sum EXPONENTIATE? The two-replica
                  identity's sum over collision multiplicity t is the natural index; if it
                  exponentiates the instanton frame becomes a tool, not a name
   ADDED  [EXACT] ADMISSIBILITY TRIVIALIZES THE WHOLE RECIPROCITY FAMILY: p ≡ 1 mod 8 makes −1
                  and 2 both squares mod p, so every Hilbert symbol (a,p)_v with a ∈ ⟨−1,2⟩ is
                  +1 at EVERY place (computed at four admissible p and seven a), alongside the
                  trivial Legendre symbol, trivial Artin symbol and residue degree 1. A class
                  of invariants retired in principle — same shape as R44's prohibition
   ADDED  [CORRECTION] the ζ₈ anomaly's home is the WEIL INDEX (μ₈-valued) = Milgram's
                  signature mod 8 (R55), NOT the Hilbert symbol (μ₂-valued, the double cover's
                  cocycle). Off by a factor 4 in the order of the group; handed to R58 as a
                  quadratic-form/Witt-group item rather than a symbol computation
   ADDED  [HYGIENE] "p ≡ 1 mod n" now has FIVE names (R43.4, R44, R45, R56, R57) and exactly
                  one consequence (R43.4's identically-1 fingerprint). Recommendation: close any
                  future splitting/Frobenius/reciprocity seed as a rename unless it produces a
                  consequence R43.4 does not
   ADDED  [EXACT, not new] the 2-power connected covers of G_m ARE the fold tower, so the 2-part
                  of π₁^ét is ℤ₂ — R43.1 from the geometric side, and the μ_{2^k} kernels are
                  R52.1's past cones. Three frames, one fibration
   KILLED         the two-place Hilbert product formula as a source of content (true, contentless)
   KILLED         anabelian reconstruction: non-hyperbolic (χ = 0) AND π₁^ét(G_m) = ℤ̂ is the same
                  for all such curves, so it reconstructs nothing; the anchored classification is
                  reconstruction in a different sense (data from invariants)
   KILLED         gravitational instantons (no metric degree of freedom, empty bulk)
   [VOCAB]        class field theory / Artin reciprocity — correct name, elementary content
```

**The finding, in one sentence.** The batch splits cleanly along a line the round can now state as a
rule: **this object has an action and no topology**, so the instanton reading *lands exactly* where
R42's defect reading was empty — `A = Ω·p^{−q}` is literally `exp(S − βE)`, a one-instanton fugacity
times an entropy factor, and R13's collapse criterion `A < 1` **is** the dilute-gas condition
`F = E − TS > 0` — while every arithmetic item in the batch dies of the same cause, and the cause is
worth more than the items: **admissibility trivializes the entire reciprocity family**, since
`p ≡ 1 mod 2^{20}` forces `p ≡ 1 mod 8` and therefore makes `−1` and `2` both squares mod `p`, so the
Legendre symbol, the Artin symbol, every residue degree and **every Hilbert symbol of `(a, p)` at
every place, including the wild one, is trivial by construction** — a class-level exclusion in the
shape of R44's prohibition; the addendum's identification of the `ζ₈` anomaly with a Hilbert symbol is
off by a factor of four in the order of the group and is corrected to the **Weil index**, i.e. R55's
signature mod 8; and `π₁^ét`, anabelian geometry and gravitational instantons contribute a fifth name
for `ℤ₂`, a kill on non-hyperbolicity, and a kill on the absence of a metric — with one hygiene
finding worth carrying forward: `p ≡ 1 mod n` has now been renamed five times and has exactly one
consequence, so future seeds arriving at "reciprocity" should be closed on sight.


---

## R58 (task #101) — the Brauer frame: THREE of its items are one theorem, and that theorem's engine is the crystal's own neutrality lemma; the `H²` home is EMPTY over `F_p` and the anomaly's real home is the `ℤ/8` of finite quadratic forms (2026-07-29)

*Adjudication of DEEP's sixth seed batch (u-invariant, Tsen, Morita, central simple algebras) and its
addendum (norm residue isomorphism, Brauer group, Azumaya). Arithmetic in
`experiments/r58_brauer_frame.py`. Inputs: R55's `σ = 1` (two routes, eight `n`), R57's correction of
the anomaly's home, R40.1's `psum_block_eq_zero`.*

### R58.0 Verdicts

```text
  pre-registered candidate           tag          verdict
  ---------------------------------  -----------  ----------------------------------------
  "the Weyl algebra is AZUMAYA,      [EXACT]      SURVIVES, verified: U (shift) and V
   split by exists_intertwiner"                    (modulation) satisfy UV = ζVU and SPAN
                                                   all of M_n(F_p) — dim⟨U,V⟩ = n² at
                                                   n = 2,3,4,8 — so the algebra is a CSA of
                                                   degree n with trivial Brauer class, and
                                                   the n-dimensional irrep IS the splitting
  → and the frame's one real payoff   [EXACT]      the SAME relations over ℝ at n = 2 with
                                                   U² = V² = −1 give HAMILTON'S QUATERNIONS,
                                                   a NONSPLIT class. So realizability of
                                                   quantum kinematics is a property of the
                                                   FIELD, not of the commutation relations —
                                                   a forward statement SvN alone does not make
  Br(F_p) = 0 via C₁ /               [EXACT] —    the "band-condition link beyond vocabulary"
   Chevalley–Warning, "check for a    THE FINDING  EXISTS: Chevalley–Warning's engine is
   band-condition link"                            Σ_{x∈H} x^r = 0 unless |H| ∣ r, which is
                                                   psum_block_eq_zero. CW applies it at
                                                   H = F_p^×; the crystal at H = μ_D. ONE
                                                   LEMMA, TWO SUBGROUPS (2724 cells, 0
                                                   violations)
  u-invariant threshold shape         [EXACT] +    u(F_p) = 2 IS Chevalley–Warning (a form in
                                    [VOCAB]        ≥ 3 variables has 2 < 3, so a zero exists —
                                                   exhaustively verified: NO anisotropic
                                                   diagonal ternary form at p = 7,11,13,17;
                                                   and x² − ay² is anisotropic for a a
                                                   non-square). So u and Br(F_p) = 0 are the
                                                   SAME theorem. The d0 = 2q shape match is
                                                   VOCAB with no transfer
  → "u(ℚ_2) = 4 — the wild place      CORRECTED    FALSE: u(ℚ_p) = 4 for EVERY p. The jump
    again larger"                                  2 → 4 is the generic residue-field-to-
                                                   local-field doubling (Springer) and has
                                                   nothing to do with wildness
  norm residue degree 2 as the H²     KILLED       EMPTY over the working field:
   home for the ζ₈ anomaly                         H²(F_p, μ_ℓ^{⊗2}) ≅ K₂^M(F_p)/ℓ ≅
                                                   Br(F_p)[ℓ] = 0 for every ℓ, and K₂ of a
                                                   finite field is 0 (Steinberg/Milnor).
                                                   A vanishing group houses nothing
  → and the REAL home, named          [EXACT]      the Witt group of nondegenerate FINITE
                                                   quadratic forms, whose invariant is the
                                                   signature mod 8 (Milgram) — R55/R57's σ.
                                                   Verified nonconstant: σ(a) over
                                                   q_a(j) = aj²/(2n) takes {1,3,5,7} at
                                                   n = 16, 64 and {1,7} at n = 8, 32, with
                                                   our form at a = 1, σ = 1
  Morita                              [VOCAB]      as predicted. A ≅ M_n(F) means A is Morita
                                                   equivalent to F — i.e. "one irrep", which
                                                   IS SvN. And the aspect inventory is a list
                                                   of theorems about one object, not a family
                                                   of equivalent module categories, so the
                                                   "Morita philosophy" reading is not even
                                                   structurally right
```

### R58.1 The Weyl algebra: Azumaya, split, and the field is what decides

Built explicitly over `F_p` with `ζ` of order `n` (so `n ∣ p−1`, our admissibility): `U` the cyclic
shift, `V = diag(ζ^i)`.

```text
    n     p    UV = ζVU    dim span{U^aV^b}    n²
    2     5      true              4            4
    3     7      true              9            9
    4    13      true             16           16
    8    17      true             64           64
```

> **`[EXACT]` `U` and `V` **span all of `M_n(F_p)`**, so the finite Weyl algebra is a central simple
> algebra of degree `n` (dimension `n²`, centre the scalars) whose **Brauer class is trivial**, and
> the `n`-dimensional irreducible representation *is* the splitting isomorphism `A ≅ M_n(F_p)`. The
> pre-registered claim — *"the Weyl algebra is Azumaya, split by `exists_intertwiner`"* — **survives
> verbatim.** (Azumaya is indeed the right generality, as the addendum said: over a base ring the
> quantum torus at a root of unity is Azumaya over its centre, and here the centre is a field so
> "CSA" suffices.)**

**And the frame earns its place with one forward statement.** Take the *same* relations over `ℝ` at
`n = 2` with `U² = V² = −1`, `UV = −VU`: that is `ℍ`, Hamilton's quaternions — centre `ℝ`, dimension
`4 = n²`, and a **nonsplit** class (a division algebra, `Br(ℝ) = ℤ/2`).

> **`[EXACT — the payoff]` **Quantum kinematics at finite resolution is realizable iff the Weyl
> Brauer class splits, and whether it splits is a property of the FIELD, not of the commutation
> relations.** Over `F_p` it splits *unconditionally* because `Br(F_p) = 0`; over `ℝ` the same
> relations give a division algebra and there is no `n`-dimensional realization of that character.
> This is something Stone–von Neumann alone does not say — SvN is stated over a field where the
> splitting already holds — and it sharpens R48.1's repair (*"noncommutativity is forced for us
> because the twist is structural to the fold"*): the operators **exist** because the class splits,
> and the working field is the maximally permissive case.**

### R58.2 The finding: `Br(F_p) = 0`, `u(F_p) = 2` and the splitting are ONE theorem, whose engine is our own lemma

The seed asked whether Chevalley–Warning's power-sum content links to our band condition *beyond
vocabulary*. It does, and the link is an identity of lemmas.

```text
   the lemma :  Σ_{x ∈ H} x^r = 0   ⟺   |H| ∤ r        (H a subgroup of F_p^×)
                verified: 2724 cells (p ∈ {17,97,193,257}, every d ∣ p−1, r = 0..2d+2),
                0 violations

   Chevalley–Warning uses it at   H = F_p^×   (so: (p−1) ∤ r) — this is the whole engine
   the crystal uses it at         H = μ_D     (so: D ∤ r, hence rows 1..q vanish)
                                              — this IS psum_block_eq_zero (R40.1)
```

And the chain closes:

```text
   psum_block_eq_zero  ⟹  Chevalley–Warning  ⟹  F_p is C₁  ⟹  Br(F_p) = 0  ⟹  the Weyl
   class splits  ⟹  Stone–von Neumann holds over F_p
                              and, separately,
   Chevalley–Warning  ⟹  every quadratic form in ≥ 3 variables over F_p has a nontrivial
   zero  ⟹  u(F_p) = 2
```

`u(F_p) = 2` verified exhaustively: **no** anisotropic diagonal ternary form exists at
`p = 7, 11, 13, 17` (all `(a,b,c) ∈ (F_p^×)³` searched), while `x² − ay²` with `a` a non-square is
anisotropic at each.

> **`[EXACT — the round's finding]` **Three of the batch's items are one theorem, and its engine is
> the crystal's own neutrality lemma.** The same subgroup-power-sum vanishing that makes a block
> colour-neutral (`Σ_{a∈block} a^r = 0` for `r = 1..q`) is the lemma that proves Chevalley–Warning,
> hence that `F_p` is `C₁`, hence that `Br(F_p) = 0`, hence that the Weyl class splits and quantum
> kinematics is realizable — *and*, on the same line of proof, that `u(F_p) = 2`. **One lemma at two
> different subgroups, with three named consequences, and the corpus already owns the lemma.**
>
> This is the batch's genuine non-vocabulary content, and it is the *opposite* of what the seed
> expected: it hoped Chevalley–Warning might illuminate the band condition, and in fact the band
> condition's lemma is the more primitive object — Chevalley–Warning is `psum_block_eq_zero` at the
> largest subgroup. **Bit-gain toward the prize: 0.0000** (the lemma is trivial and already banked;
> what is new is knowing what it implies elsewhere).**

**And the seed's `u`-invariant reading is corrected.** *"u(F_q) = 2, u(ℚ_2) = 4 — the wild place
again larger"*:

> **`[CORRECTION]` `u(ℚ_p) = 4` for **every** `p`, not specially at 2. The jump `2 → 4` is the generic
> doubling on passing from a residue field to a local field (Springer's theorem) and has nothing to do
> with wildness. The program's genuine "difficulty concentrates at 2" observations (R42.1's
> `e₂ = 2^{19−l}`; R43's single-place support) are unaffected, but this is not one of them.**
> The shape match with `d0(q) = 2q` — zeros forbidden below a threshold, present at and above — is
> real as a *shape* and empty as a transfer: `u(F_p) = 2` against `D = 8192`, and quadratic forms and
> vanishing sums of roots of unity are unrelated objects. `[VOCAB]`, one line.

### R58.3 The `H²` home is empty, and the anomaly's real home is the `ℤ/8` of finite quadratic forms

The addendum's item (iii): *"check whether the degree-2 statement gives the `ζ₈`/metaplectic item a
cohomological home (`H²`)"*. Checked, and the answer is that the candidate group is zero.

```text
   norm residue at degree 2 :   K₂^M(F)/ℓ  ≅  H²(F, μ_ℓ^{⊗2}) ,   ℓ-torsion part = Br(F)[ℓ]
   over the working field    :   Br(F_p) = 0   (Wedderburn / C₁ — §R58.2)
                                 K₂(F_q) = 0   (Steinberg/Milnor, classical)
   ⟹                            H²(F_p, μ_ℓ^{⊗2}) = 0  for EVERY ℓ
```

> **`[KILL]` **The degree-2 norm-residue group vanishes identically over `F_p`, so it can house no
> anomaly** — and it vanishes *for the same reason* that made the Weyl class split (§R58.2). The
> Brauer frame is thus simultaneously the reason quantum kinematics works here and the reason it has
> no cohomological invariants: **`Br(F_p) = 0` is a gift on the realizability side and a desert on the
> invariant side.** The addendum's own hedge (*"tag the general theorem VOCAB unless a specific
> low-degree consequence lands"*) is correct; the low-degree consequence lands, and it is `0`.**

> **`[EXACT — the home, named]` The `ζ₈` anomaly lives in the Witt group of **nondegenerate finite
> quadratic forms** (discriminant forms), whose invariant is the **signature mod 8** — which is
> exactly R55's `σ`, computed there two independent ways (`((S/√n)T)³ = ζ₈^1` at five `n`; Milgram's
> Gauss sum at eight `n`). Verified here that `σ` is a genuinely **nonconstant** invariant rather than
> a constant of our construction: over the family `q_a(j) = a j²/(2n)`,
>
> ```text
>      n \ a    1   3   5   7   9  11  13  15
>       8       1   7   1   7   1   7   1   7
>      16       1   3   5   7   1   3   5   7
>      32       1   7   1   7   1   7   1   7
>      64       1   3   5   7   1   3   5   7
> ```
>
> **Honest scope:** this one-generator family realizes only the **odd** residues (all four at `n = 16,
> 64`; `{1,7}` at `n = 8, 32` — `σ` depends on `a` mod 8 for `v` even and mod 4 for `v` odd); realizing
> all of `ℤ/8` needs forms on larger groups, which is standard and not verified here. What *is*
> verified: `σ` varies with the form, and **our form is `a = 1`, `σ = 1`.**
>
> So the anomaly's home is neither `H²` of the field (zero) nor the Witt group of `F_p` itself (which
> has exponent 2 for `p ≡ 1 mod 4`, and our anomaly has order 8) — it is the `ℤ/8` of finite quadratic
> modules. R57's correction (the home is the Weil index, not the Hilbert symbol, off by a factor 4)
> and R58's (not `H²` either) now agree on one target, and R55 already computed its value.**

### R58.4 Morita, as predicted

> **`[VOCAB]` `A ≅ M_n(F)` says `A` is Morita equivalent to `F`, i.e. it has exactly one simple
> module — which *is* Stone–von Neumann, restated in category language with nothing added. And the
> "aspect inventory as Morita philosophy" reading is not structurally right either: the aspects
> (R47.3's surviving six) are **different theorems about one object**, not **equivalent module
> categories** over different rings. Morita equivalence relates rings with the same representation
> theory; our aspects relate formalisms with the same underlying object. Different relation.
> The batch's predicted vocabulary member, confirmed as such.**

### R58.5 What changed

```text
   ADDED  [EXACT — the finding] THREE of the batch's items are ONE theorem whose engine is the
                  crystal's own lemma: Σ_{x∈H}x^r = 0 unless |H| ∣ r (2724 cells, 0 violations)
                  is psum_block_eq_zero at H = μ_D and Chevalley–Warning's engine at H = F_p^×,
                  and it gives F_p is C₁ ⟹ Br(F_p) = 0 ⟹ the Weyl class splits ⟹ SvN over F_p,
                  and separately u(F_p) = 2. One lemma, two subgroups, three consequences
   ADDED  [EXACT] the Weyl algebra IS a CSA of degree n over F_p, verified: U and V span all of
                  M_n(F_p) (dim n² at n = 2,3,4,8), so the class is trivial and the
                  n-dimensional irrep is the splitting — "Azumaya, split by exists_intertwiner"
                  survives verbatim
   ADDED  [EXACT] the frame's forward statement: the SAME relations over ℝ at n = 2 with
                  U² = V² = −1 give Hamilton's quaternions, a NONSPLIT class — so realizability
                  of quantum kinematics is a property of the FIELD, not of the relations, and
                  F_p is the maximally permissive case. Sharpens R48.1's repair
   ADDED  [EXACT] u(F_p) = 2 exhaustively verified (no anisotropic diagonal ternary form at
                  p = 7,11,13,17; x² − ay² anisotropic for a a non-square) and identified as a
                  corollary of Chevalley–Warning — same proof as Br(F_p) = 0
   ADDED  [EXACT] the anomaly's home NAMED and its invariant shown nonconstant: the Witt group
                  of finite quadratic forms, invariant = signature mod 8; σ(a) over
                  q_a(j) = aj²/(2n) takes the odd residues ({1,3,5,7} at n = 16,64; {1,7} at
                  n = 8,32), with our form at a = 1, σ = 1
   KILLED         the norm-residue/H² home: H²(F_p, μ_ℓ^{⊗2}) ≅ K₂^M(F_p)/ℓ ≅ Br(F_p)[ℓ] = 0 for
                  every ℓ, and K₂ of a finite field is 0 — a vanishing group houses nothing, and
                  it vanishes for the SAME reason the Weyl class splits
   ADDED  [EXACT] the frame's two-sidedness stated once: Br(F_p) = 0 is a GIFT on the
                  realizability side and a DESERT on the invariant side
   CORRECTED      "u(ℚ_2) = 4 — the wild place again larger": u(ℚ_p) = 4 for EVERY p; the 2 → 4
                  jump is Springer's residue-field-to-local-field doubling, not wildness
   [VOCAB]        the d0 = 2q / u-invariant shape match (real shape, no transfer: 2 vs 8192,
                  unrelated objects); Morita (A ≅ M_n(F) is Morita-trivial = SvN restated, and
                  the aspect inventory is not a family of module categories)
```

**The finding, in one sentence.** The Brauer frame delivers exactly one non-vocabulary result and it
is a good one: **three of the batch's items are a single theorem, and that theorem's engine is the
crystal's own neutrality lemma** — `Σ_{x∈H} x^r = 0` unless `|H| ∣ r` is `psum_block_eq_zero` at
`H = μ_D` and is simultaneously the whole engine of Chevalley–Warning at `H = F_p^×`, from which `F_p`
is `C₁`, `Br(F_p) = 0`, the Weyl class splits (so Stone–von Neumann's `exists_intertwiner` is
literally an explicit splitting of a degree-`n` central simple algebra, verified by `U, V` spanning
`M_n(F_p)`), and, on the same line, `u(F_p) = 2`; the frame's one forward statement is that
realizability is a property of the **field** — the same relations over `ℝ` give Hamilton's quaternions
and no `n`-dimensional realization — and its one honest deficit is the mirror of its gift: because
`Br(F_p) = 0`, the pre-registered `H²` home for the `ζ₈` anomaly is **identically zero**, so the
anomaly's real home is the `ℤ/8` of finite quadratic forms with invariant the signature mod 8, which
R55 had already computed (`σ = 1`) and R57 had already redirected to; `u(ℚ_2) = 4` is corrected (it is
4 at every `p`, by Springer, not by wildness) and Morita closes as the batch's predicted vocabulary
member.


---

## R59 (task #102) — the seventh batch's sharp candidate LANDS: the fold IS linear symplectic reduction by `ℤ/2`, its moment map is frequency parity, and the odd sector is discarded because reduction discards everything off `μ⁻¹(0)` — while the band's moment-map reading is a level confusion and the char-2 polarization item has nothing left to unify (2026-07-29)

*Adjudication of DEEP's seventh seed batch (Oseledets, Čech cohomology, Plancherel, symplectic vector
spaces, polarization identity) and its addendum (geometric quantization, moment map), plus the
conservation-catalog items that fold into this arc. Arithmetic in
`experiments/r59_symplectic_reduction.py`. Inputs: R35's `T*T = 2·P_even`, R40's forced chirality,
R41.1's Dirichlet↔Neumann, R42.1's deficit column, R43's `ℤ₂`, R45's real-eigenvalue sector, R58's
splitting chain.*

### R59.0 Verdicts

```text
  pre-registered candidate           tag          verdict
  ---------------------------------  -----------  ----------------------------------------
  SYMPLECTIC: the Weyl pairing IS    [EXACT]      confirmed: ω((a,b),(a',b')) = ab′−a′b on
   the symplectic form on (ℤ/n)²                  (ℤ/n)², and the crystal's stabilizer group
                                                  L = ⟨(B,0),(0,D)⟩ is ISOTROPIC (ω = BD ≡ 0)
                                                  of order n = √|phase space| — a LAGRANGIAN.
                                                  D·B = n IS the Lagrangian condition, so
                                                  R35's "abelian because D·B = n" is isotropy
  "THE FOLD = ITERATED SYMPLECTIC    [EXACT] —    LANDS. K = ⟨(n/2,0)⟩ is isotropic of order
   REDUCTION by the ℤ/2 action"      THE FINDING  2; K^⊥ = {b even} of order n·(n/2); and
                                                  K^⊥/K ≅ (ℤ/(n/2))² — the NEXT SHELL's phase
                                                  space, verified at v = 3,4,5,6. The 20-shell
                                                  tower is 20 iterated reductions
  → and the moment map, identified    [EXACT]      μ(a,b) = (n/2)b mod n, valued in ℤ/2, with
                                                  μ^{-1}(0) = {b even} = EXACTLY the sector
                                                  the fold keeps. So the fold discards the odd
                                                  sector BECAUSE reduction discards everything
                                                  off the zero level set — one cause for R40,
                                                  R45 and R39's three descriptions
  "the crystal is the Marsden–        KILLED       LEVEL CONFUSION: a moment map lives on a
   Weinstein quotient of the gas at                symplectic space and takes values in a Lie
   moment zero"                                    coalgebra; the band condition is q conditions
                                                  on a SUBSET M ⊆ μ_n, a point of the power set,
                                                  which carries no symplectic form. The real
                                                  moment condition is ONE condition from ℤ/2 on
                                                  the PHASE SPACE
  finite geometric quantization;      [EXACT],     correct and a good name: exists_intertwiner
   SvN = "quantization is             a NAME       IS the finite BKS pairing. And R58 supplies
   polarization-independent"                       why it exists — the chain
                                                  psum_block_eq_zero ⟹ CW ⟹ Br(F_p) = 0 ⟹
                                                  the Weyl class splits
  polarization = the H vs H^⊥         [EXACT],     it IS R41.1 in symplectic language: the comb
   choice                             not new      family interpolates the position and momentum
                                                  polarizations, which R41.1 banked as
                                                  Dirichlet↔Neumann
  the polarization IDENTITY's char-2  KILLED       our coefficient field is F_p with
   failure as "the common source of                p ≡ 1 mod 2^20, so 2 is INVERTIBLE and the
   difficulty at 2"                                identity holds. And two of the three listed
                                                  items are already retired (Hilbert wildness
                                                  trivial, R57.2; u(ℚ_p) = 4 at every p, R58).
                                                  ONE phenomenon remains — ramification — so
                                                  there is no common source to find
  OSELEDETS: the wall's l/2 slope IS  CONFIRMED    the numbers match exactly and the cause is
   the fold's Lyapunov exponent       as numbers,  shared (a square root of the fibre's 2), but
                                     DEMOTED as   normalized the Lyapunov spectrum is
                                     a mechanism  {0, −∞}: there is NO chaos, and Oseledets'
                                                  a.e.-existence content is vacuous for one
                                                  deterministic map
  ČECH continuity                     [EXACT],     it is the cohomological name of R43.2's
                                     not new      settlement, and it independently confirms the
                                                  solenoid kill (ℤ[1/2] adds modes, ℤ(2^∞) does
                                                  not)
  PLANCHEREL                          [VOCAB]      absorbed, as predicted (NormBound's Parseval;
                                                  R44.3's self-dual Haar). One line
```

### R59.1 The Lagrangian, and then the finding: the fold is reduction

**The stabilizer group is a Lagrangian.** With `ω((a,b),(a',b')) = ab' − a'b mod n` on `(ℤ/n)²`:

```text
   L = ⟨(B,0), (0,D)⟩ ,  ω((B,0),(0,D)) = B·D = n ≡ 0 mod n     ⟹ ISOTROPIC
   |L| = (n/B)·(n/D) = D·B = n = √|(ℤ/n)²|                       ⟹ MAXIMAL isotropic
   verified at v = 4, 6, 8, 20 and every (D,B) tested, including the prize's (8192, 128)
```

> **`[EXACT]` **The crystal's stabilizer group is a LAGRANGIAN and the chain condition `D·B = n`
> IS the Lagrangian condition.** R35's *"the crystal comb is a stabilizer state of `⟨A^B, B^D⟩`,
> abelian **because** `D·B = n`"* is, in symplectic language, exactly isotropy — commutativity of a
> subgroup of the Heisenberg group *is* vanishing of the symplectic form on the corresponding
> subgroup of `(ℤ/n)²`. So the machine's memory-commutation law and the Lagrangian condition are one
> statement, and the comb is `L`'s Lagrangian state.**

**And now the batch's sharp pre-registered candidate, which lands.** Take `K = ⟨(n/2, 0)⟩`, the
isotropic `ℤ/2` generated by the half-period translation:

```text
   v     n     |K|   |K^⊥|    |K^⊥/K|   (n/2)²    ≅ (ℤ/(n/2))² ?
   3     8       2      32        16       16        yes
   4    16       2     128        64       64        yes
   5    32       2     512       256      256        yes
   6    64       2    2048      1024     1024        yes
```

`K^⊥ = {(a,b) : (n/2)b ≡ 0 mod n} = {b even}`, of order `n·(n/2)`; and
`K^⊥/K = (ℤ/n × 2ℤ/n)/⟨(n/2,0)⟩ ≅ ℤ/(n/2) × ℤ/(n/2)`, because `ℤ/n` modulo `⟨n/2⟩` is `ℤ/(n/2)` and
`2ℤ/n ≅ ℤ/(n/2)`.

> **`[EXACT — the finding]` **The fold IS linear symplectic reduction by `ℤ/2`: reducing `(ℤ/n)²` by
> the isotropic `K = ⟨(n/2,0)⟩` returns `K^⊥/K ≅ (ℤ/(n/2))²`, the next shell's phase space, exactly.
> The 20-shell tower is twenty iterated symplectic reductions.** This is the seventh batch's
> designated sharp candidate and it survives verification without amendment.**

### R59.2 The moment map, identified — and it explains three earlier findings at once

`K` acts on the phase space by the translation `(a,b) ↦ (a + n/2, b)`; the moment map of a
translation action by an isotropic subgroup is the pairing against its generator:

```text
   μ(a, b) = ω((n/2, 0), (a, b)) = (n/2)·b mod n ,   valued in {0, n/2} ≅ ℤ/2
   μ^{-1}(0) = { b even } = K^⊥

   on functions: f is invariant under a ↦ a + n/2  ⟺  (n/2)·r ≡ 0 mod n  ⟺  r EVEN
      n = 16 : μ^{-1}(0) labels = {0,2,4,…,14}   — 8 of 16, exactly the even sector
      n = 32 : μ^{-1}(0) labels = {0,2,4,…,30}   — 16 of 32, exactly the even sector
```

> **`[EXACT]` **The fold's moment map is the parity of the frequency, and `μ^{-1}(0)` is exactly the
> sector the fold keeps.** So the answer to "why does the fold discard the odd half?" acquires its
> third and most structural form: **reduction discards everything off the zero level set.** This
> unifies three descriptions the corpus reached independently:
>
> ```text
>    R40.4 : even is the only sector that is a function ring (it has the unit)
>    R45.4 : even is exactly the span of the Fourier operator's REAL eigenvectors
>    R39.7 : odd is exactly the AIR constraint sector at blowup 2
>    R59.2 : odd is exactly what fails μ = 0  ⟸  the reduction's own definition
> ```
>
> One cause, four faces. And it upgrades R40's "there is no mirror machine" from an algebraic
> observation to a symplectic necessity: a reduction *cannot* keep the non-zero level set.**

**But the addendum's sharper hope is a level confusion, and it must be killed cleanly.** The
addendum proposes: *"THE BAND CONDITION `χ(coset) = 0` IS a zero-level-set condition — 'the crystal
is the Marsden–Weinstein quotient of the gas at moment zero'."*

> **`[KILL]` A moment map is defined on a symplectic space and takes values in the dual of a Lie
> algebra. The band condition is **`q` conditions on a subset `M ⊆ μ_n`** — a point of the power set
> `2^{μ_n}`, which carries no symplectic form (there is no symplectic structure on a power set, and
> none has been proposed). The genuine moment condition in this object is **one** condition, from
> `ℤ/2`, on the **phase space** — §R59.2 — and it is a different map on a different space. The two
> "zero-level-set" statements share the phrase "a character vanishes" and nothing else. Conflating
> them is the same class of error R55.2 corrected for the Einstein-equation row (a scalar identity
> dressed as a field equation), and the corpus's existing tag is already right: SYNTHESIS §3 carries
> "`E_q` = moment map" as `[VOCAB+]`, which is the correct level. **The fold's moment map is exact;
> the band's is vocabulary.****

**The conservation catalog, checked against this.** The catalog's *"charge = the band condition;
R59's moment-map candidate would name it: charge conservation = the moment map is conserved"* must be
re-tagged `[VOCAB]` by the above. Its **angular-momentum** item is unaffected and is independently
correct (`Tχ_r = 2χ_{r/2}` for `r` even, `0` for `r` odd, so the rotation number `r/n ∈ ℚ/ℤ` is
conserved) — and R59 adds one line to it: **the angular-momentum selection rule and the moment
condition are the same statement**, since "the fold annihilates odd `r`" is "odd `r` fails `μ = 0`".
The formalizer item the catalog banked (`ANGULAR.MOMENTUM.THM`, landed) therefore already contains
the reduction's kernel statement in mode coordinates.

### R59.3 Polarization: one item is R41 renamed, the other has nothing left to unify

**(i) The polarization choice is R41.1.** A polarization is a choice of Lagrangian; `H` vs `H^⊥` is
that choice, and R41.1 already banked the content: the comb family **interpolates** the position
polarization (`|H| = 1`, a delta = Dirichlet) and the momentum polarization (`|H| = n`, a constant =
Neumann), with comb duality exchanging them. `[EXACT, not new]`.

**And "quantization is polarization-independent" is a genuinely good name for SvN.** The finite
Blattner–Kostant–Sternberg pairing between the quantizations in two polarizations is exactly
`exists_intertwiner`. Worth recording because R58 supplies the *reason* it exists:

```text
   psum_block_eq_zero  ⟹  Chevalley–Warning  ⟹  F_p is C₁  ⟹  Br(F_p) = 0
                       ⟹  the Weyl class splits  ⟹  the BKS pairing exists
                       ⟹  quantization is polarization-independent  (= SvN)
```

> **`[EXACT — a chain worth stating once]` **Polarization-independence of quantization over `F_p` is a
> consequence of the crystal's own neutrality lemma.** Four frames (symplectic, Brauer, coding,
> character-sum) collapse onto one lemma, and the chain is the cleanest statement this queue has
> produced of why the object's quantum kinematics works at all.**

**(ii) The char-2 polarization identity: killed, and the kill is a count.** The seed proposes the
failure of `B(x,y) = (Q(x+y) − Q(x) − Q(y))/2` in characteristic 2 as *"the classical name for
wildness-at-2, to be checked as the common source of the program's 'difficulty concentrates at 2'
items (Hilbert wildness, ramification, `u(ℚ₂) = 4`)"*.

> **`[KILL]` Three separate reasons, and the third is decisive.
> **(a)** Our coefficient field is `F_p` with `p ≡ 1 mod 2^20`; `2` is a **unit**, so the polarization
> identity holds and there is no char-2 pathology anywhere in the algebra. The place 2 enters as a
> place of the **domain's** arithmetic (ramification in `ℚ(ζ_n)`), never as the characteristic.
> **(b)** Of the three items the seed wants unified, **two have already been retired by this queue**:
> Hilbert wildness at 2 is **trivial** for every pair `(a, p)` with `a ∈ ⟨−1,2⟩` (R57.2 — all symbols
> `+1`, because `p ≡ 1 mod 8`), and `u(ℚ_2) = 4` is **not special to 2** (R58 — `u(ℚ_p) = 4` for every
> `p`, by Springer's residue-field doubling).
> **(c)** So exactly **one** phenomenon remains on the list — **ramification, `e₂(l) = 2^{19−l}`
> (R42.1)** — and a single phenomenon needs no unifying source. **There is nothing to unify.** The
> program's "difficulty concentrates at 2" slogan should from now on cite exactly one item.**
>
> *(Not a difficulty, but a genuine place-2 item worth keeping distinct: the `ζ₈` anomaly's `mod 8`,
> which R55 identified as Milgram's signature and R58 located in the `ℤ/8` of finite quadratic forms.
> That is arithmetic *at* 2 without being a difficulty at 2.)*

### R59.4 Oseledets: the numbers coincide, the mechanism does not exist

**The exponents.** With `(Tf)(y) = f(x) + f(−x)` for `x² = y`, computed exactly: `T T* = 2·I_{n/2}` at
`n = 8, 16, 32`, so the singular values are `√2` (multiplicity `n/2`) and `0` (multiplicity `n/2`) —
R35's spectrum, re-derived. Hence the Lyapunov spectrum of the fold cocycle is `{+½ bit/tick, −∞}`.

**The wall's slope, tested against R42's reported column rather than assumed:**

```text
     l :   0        1        10       11       12
   R42  : 9.4943   9.9943   14.4943  14.9943  15.4943
   9.4943 + l/2 reproduces every reported value (|Δ| < 5·10^{-5})      ⟹ slope = ½ bit/shell
```

> **`[CONFIRMED as an identity, DEMOTED as a mechanism]` The two `½`s **are** the same `½`, and the
> shared cause is a square root applied to the factor 2 of the antipodal fibre: in the **deficit**,
> the `ℓ²`/AM–GM bound takes a square root of the collision degeneracy `gcd(r,n) = 2^l`, contributing
> `½·log₂(2^l) = l/2` bits; in the **fold**, `T = √2 ×` (isometry), contributing `½·log₂2` per tick.
> So the seed's candidate is a real coincidence of numbers with a real common origin.
>
> **But it is not a mechanism, and the demotion matters.** Normalize — `T/√2` is an isometry onto the
> even sector — and the Lyapunov spectrum becomes `{0, −∞}`: **there is no positive exponent in any
> invariant sense, hence no chaos, hence nothing for "the wall is caused by instability" to mean.**
> And Oseledets' theorem is about a.e.-existence of exponents for a *random* cocycle; for one
> deterministic map its content is vacuous. **The honest statement: the wall's slope and the fold's
> normalization are both "half the log of the fibre size", which is a shared arithmetic origin, not a
> dynamical explanation.** `[VOCAB]` for Oseledets; `[EXACT]` for the `l/2` identity and its cause.**

### R59.5 Čech and Plancherel

> **`[EXACT, not new]` **Čech continuity is R43.2's settlement in cohomological language.**
> `H^1(lim← X_i) = lim→ H^1(X_i)`: for the circle tower this gives `lim→(ℤ, ×2) = ℤ[1/2]`, the dyadic
> rationals — which is precisely R43's computed `dual(2-adic solenoid)`, the *same group* — and for our
> finite tower the "H¹" is the character group and continuity gives
> `dual(ℤ₂) = lim→ dual(μ_{2^k}) = ℤ(2^∞)`, i.e. R43.2's *"the completion adds NO Fourier mode"*. So
> the SETTLED item has a standard name, and the name **independently confirms the kill**: continuity
> applied to the *wrong* tower manufactures new invariants (`ℤ[1/2]` contains dyadic fractions with no
> finite counterpart) and applied to the right one manufactures none.**

> **`[VOCAB]` Plancherel is absorbed, as the seed predicted: Parseval is already the engine of
> `NormBound`'s `rowEnergy`, and the self-dual Haar normalization is R44.3's placement of `√n`. The
> "two-ends version" adds nothing beyond R43's compact–discrete duality. One line, no row.**

### R59.6 What changed

```text
   ADDED  [EXACT — the finding] THE FOLD IS LINEAR SYMPLECTIC REDUCTION BY ℤ/2: with
                  K = ⟨(n/2,0)⟩ isotropic of order 2, K^⊥ = {b even} and K^⊥/K ≅ (ℤ/(n/2))²,
                  the next shell's phase space (verified v = 3,4,5,6). Twenty shells = twenty
                  reductions
   ADDED  [EXACT] its MOMENT MAP is μ(a,b) = (n/2)b ∈ ℤ/2 with μ^{-1}(0) = {b even} = exactly
                  the sector the fold keeps — so the fold discards the odd half BECAUSE
                  reduction discards everything off the zero level set. One cause for R40.4,
                  R45.4, R39.7 and the angular-momentum selection rule
   ADDED  [EXACT] the crystal's stabilizer group is a LAGRANGIAN in (ℤ/n)² and D·B = n IS the
                  Lagrangian condition (isotropic: ω = BD ≡ 0; maximal: |L| = n = √|phase|),
                  verified through the prize's (D,B) = (8192,128)
   ADDED  [EXACT] the chain psum_block_eq_zero ⟹ CW ⟹ Br(F_p) = 0 ⟹ the Weyl class splits ⟹
                  the finite BKS pairing exists ⟹ QUANTIZATION IS POLARIZATION-INDEPENDENT
                  (= SvN): four frames collapsing onto one lemma
   ADDED  [EXACT] the deficit profile is exactly 9.4943 + l/2 (tested against R42's reported
                  values, not assumed), and the wall's ½ and the fold's ½ have ONE cause — a
                  square root applied to the fibre's factor 2
   ADDED  [EXACT] the "difficulty at 2" list has exactly ONE surviving member: ramification
                  e₂(l) = 2^{19−l}. Hilbert wildness is trivial here (R57.2) and u(ℚ_p) = 4 at
                  every p (R58), so the slogan must cite one item
   KILLED         "the crystal is the Marsden–Weinstein quotient of the gas at moment zero" —
                  level confusion; the power set carries no symplectic form. SYNTHESIS §3's
                  [VOCAB+] tag for "E_q = moment map" is the correct level and stands
   KILLED         the char-2 polarization identity as the source of difficulty-at-2 (2 is a
                  unit in F_p; and two of the three listed items are already retired)
   DEMOTED        Oseledets: the l/2 identity is real and its cause is shared, but normalized
                  the Lyapunov spectrum is {0, −∞} — no chaos, and the theorem's a.e. content
                  is vacuous for a deterministic map
   RE-TAGGED      the conservation catalog's "charge conservation = the moment map is conserved"
                  → [VOCAB]; its angular-momentum item is unaffected and gains one line (the
                  selection rule IS the moment condition)
   [EXACT, not new] Čech continuity = R43.2's settlement, and it independently confirms the
                  solenoid kill; the polarization choice = R41.1's Dirichlet↔Neumann
   [VOCAB]        Plancherel (absorbed: Parseval in NormBound, self-dual Haar at R44.3)
```

**The finding, in one sentence.** The seventh batch's designated sharp candidate survives
verification intact and is the best structural statement of the fold this queue has found: **the fold
is linear symplectic reduction by `ℤ/2`** — `K = ⟨(n/2,0)⟩` is isotropic, `K^⊥/K` is exactly the next
shell's phase space `(ℤ/(n/2))²` — with **moment map the parity of the frequency**, so the long-standing
question "why does the fold keep the even half?" gets its most structural answer, *because a reduction
cannot keep anything off `μ⁻¹(0)`*, unifying R40's function-ring argument, R45's real-eigenvalue
argument, R39's constraint-sector identification and the angular-momentum selection rule under one
cause; the crystal's stabilizer group is meanwhile revealed as a **Lagrangian**, with the chain
condition `D·B = n` *being* the Lagrangian condition, and Stone–von Neumann as
**polarization-independence** whose existence traces through R58's chain back to the crystal's own
neutrality lemma; against that, the addendum's more ambitious hope dies on levels — the band condition
lives on a power set with no symplectic form, so "the crystal is the Marsden–Weinstein quotient of the
gas" is vocabulary, exactly as SYNTHESIS already tagged it — the char-2 polarization item dies on a
count (two of its three unifiable phenomena were retired earlier in this queue, leaving one, which
needs no unification), and Oseledets is confirmed numerically and demoted mechanically: the wall's
`l/2` slope and the fold's `½` bit per tick are the same `½`, both being half the log of the antipodal
fibre, but the normalized Lyapunov spectrum is `{0, −∞}` and there is no chaos for the wall to be made
of.


---

## R60 (task #104) — the axiom set audited: it is CONSISTENT (G9's inconsistency branch closes), it is NOT minimal (A3 and A4 are consequences of A1, so four data not five), C2 is not an axiom, A5's necessity witness runs backwards, and the sufficiency hole is PROVABLE — no axiom in the list is archimedean (2026-07-29)

*Adjudication of DEEP's "The axioms: what is necessary and sufficient" (A1–A5 + C1–C2) and its Gödel
addendum, with `notes/axiomatization_frameworks_scan.md` (task #105) as input. Arithmetic in
`experiments/r60_axiom_audit.py`. Inputs: R44's prohibition, R54.1's C2 dichotomy, R56's Lubin–Tate
correction, R59's reduction statement, R39.5's decidability.*

### R60.0 Verdicts

```text
  item                              tag          verdict
  --------------------------------  -----------  -----------------------------------------
  CONSISTENCY (G9's kill branch)    CLOSED       A1, A2, A5, C1 are simultaneously
                                                 satisfiable at every cell tested, and
                                                 Dirichlet supplies a prime ≡ 1 mod n at
                                                 every v, so the set is CONSISTENT with
                                                 exhibited models (including R53's certified
                                                 p = 3·2^408+1). G9's "inconsistent" branch
                                                 is closed; only its circular-import branch
                                                 remains, and §R60.4 audits it
  A3 (pairing) independent?         NO           the draft's own parenthesis concedes it
                                                 ("canonical given A1"), and it is: the dual
                                                 of ℤ/n is canonically ℤ/n and all
                                                 nondegenerate alternating forms on (ℤ/n)²
                                                 differ by a unit scalar. So "MINIMAL
                                                 generating set" is false as written
  A4 (squaring) independent?        NO, up to    the endomorphisms of ℤ/2^v with kernel of
                                    Galois       order 2 are EXACTLY m = 2u with u odd —
                                                 squaring composed with an automorphism
                                                 (verified v = 3..6). So A4 is canonical
                                                 modulo a symmetry A1 already carries; what
                                                 is axiomatic is the weaker clause "reduce
                                                 by an isotropic ℤ/2" (R59)
  ⟹ the minimal set                 FOUR DATA    A1 (domain), A2 (prime), A5 (band), C1
                                                 (admissibility) — with A3 and A4 derived,
                                                 and "reduce by ℤ/2" as A4's residue
  C2 (zero-slack tuning) an axiom?  NO           R54.1's dichotomy applies verbatim, and the
                                                 draft uses C2 BOTH as a binding constraint
                                                 AND as the definition that counts free data
                                                 (log₂p := n/q) — it cannot be both
  A5's necessity witness            BACKWARDS    removing the band gives H ≡ 0, so EVERY
                                                 subset is a ground state: the breakage is
                                                 TOTAL DEGENERACY (65536/65536 at n = 16),
                                                 not "pure vacuum, nothing to conserve"
  SUFFICIENCY: "one hole, and it    UPGRADED     the hole is PROVABLE, not incidental: every
   is harith"                       to PROVABLE  axiom in the list is finite/algebraic, and
                                                 R44 proved harith requires an ARCHIMEDEAN
                                                 size input or an exact global evaluation.
                                                 So A1–A5+C1 are provably insufficient, and
                                                 the missing axiom's TYPE is named
  Gödel (i): proof length = the     KILLED       the speed-up theorem is asymptotic over an
   speed-up theorem                              infinite FAMILY and two theories; the prize
                                                 is ONE sentence. Single-instance quantifier,
                                                 fourth appearance
  Gödel (ii): the circularity       KILLED as    Löb concerns a theory's internal provability
   hazard is Löb-flavored           a naming     predicate; the FRI hazard is a soundness
                                                 dependency between two procedures, already
                                                 resolved quantitatively (R39.4: 2× queries
                                                 at every rate). Keep the informal fence
  Gödel (iii): "cannot certify it   REPHRASED    the honest sentence uses R44, not Gödel:
   is the only solution of itself"                vacuum-uniqueness is DECIDABLE (R39.5) and
                                                 the axiom set is provably missing an
                                                 archimedean datum. Not undecidable — under-
                                                 axiomatised
  't Hooft: existence vs uniqueness SHARPENED    the duality is real but ASYMMETRIC:
   as dual open problems                         existence is settled by exhibition (and ours
                                                 IS settled, §R60.1), uniqueness provably
                                                 needs an analytic ingredient. The mirror
                                                 reflects a cheap question onto an expensive
                                                 one
  Connes–Rovelli: "the KMS-at-      IMPOSSIBLE   a modular flow is a one-parameter group of
   1/log-p realization of the fold  AS STATED,   AUTOMORPHISMS; the fold is not invertible
   tower"                           RESTATED     (T*T = 2·P_even, half-dimensional kernel) and
                                                 ×2 is a non-surjective endomorphism of ℤ₂
                                                 too, so no modular flow can realize it. The
                                                 named object must be restated as a crossed
                                                 product by an ENDOMORPHISM
```

### R60.1 Consistency: exhibited models, and half of G9 closes

```text
   v      q    D = d0(q)   B = n/D   least admissible p    A1 A2 A5 C1    C2 ratio
   4      2        4          4              17            ok ok ok yes     0.5109
   8      4        8         32             257            ok ok ok yes     0.1251
  20   4096     8192        128         7340033            ok ok ok yes     0.0891
  20   2048     4096        256         7340033            ok ok ok yes     0.0445
```

> **`[CLOSED]` **The axiom set is CONSISTENT**, witnessed by exhibited models: `A1, A2, A5, C1` are
> simultaneously satisfiable at every cell, Dirichlet guarantees an admissible prime at every `v`, and
> R53 certified one at `v = 405`. **So the "R60 finds A1–A5+C1–C2 inconsistent" branch of the G9
> falsifier is closed — that particular collapse cannot happen.** What remains of G9 is its second
> branch, circular imports, audited at §R60.4.
>
> And the table makes R54.1 visible: the `C2` ratio is `1` only at *tuned* cells — at the least
> admissible prime it is `0.089`, not `1` — so `C2` constrains the **size** of `p` given `(v, q)`,
> which is exactly why it is a selection and not a structural axiom.**

### R60.2 The set is not minimal: A3 and A4 are consequences of A1

**A3.** The draft says *"Canonical given A1 — duality is not a choice; listed separately because its
consequences are a separate stratum."* The second clause is good expository practice; the first
settles the question.

```text
   dual(ℤ/n) ≅ ℤ/n canonically (r ↔ χ_r), and the alternating forms on (ℤ/n)² are
   parametrised by c = ω(e₁,e₂): n of them, of which φ(n) are nondegenerate (c a unit)
      n = 4 : 4 forms, 2 nondegenerate      n = 8 : 8 / 4      n = 16 : 16 / 8
   all nondegenerate ones differ by a unit scalar = a rescaling of one generator
```

> **`[NOT INDEPENDENT]` `A3` is derivable from `A1`: the pairing is the determinant form, unique up to
> an automorphism of `A1`'s data. **A "minimal generating set" therefore cannot contain it**, and the
> word *minimal* must be dropped or `A3` demoted to a labelled stratum of consequences (which is what
> it is).**

**A4, and this is the sharper one.** The endomorphisms of `ℤ/2^v` are `x ↦ mx`, with kernel of order
`gcd(m, 2^v)`. Those with kernel of order exactly 2:

```text
   v = 3 : m ∈ {2, 6}                      v = 5 : {2,6,10,14,18,22,26,30}
   v = 4 : {2, 6, 10, 14}                  v = 6 : {2,6,10,…}
   in every case: exactly m = 2u with u ODD                    (verified v = 3..6)
```

> **`[NOT INDEPENDENT, up to Galois]` **The maps with a two-element kernel are exactly squaring
> composed with an automorphism** (`u` odd = a unit mod `2^v`), and the automorphism group is
> `(ℤ/2^v)^×` — the Galois group, which R36 proved acts *within* shells and `rowEnergy_coprime` proves
> preserves energy exactly. So `A4` is **canonical modulo a symmetry `A1` already carries**, and the
> genuinely axiomatic residue is the weaker clause: *the dynamics reduces by an isotropic `ℤ/2`* —
> which is **R59's reduction statement**, and which `A1` then completes to a unique-up-to-Galois map.
>
> Two consequences worth recording. (a) R56's correction is reinforced: `A4` should be named the
> **Lubin–Tate `[2]`** of the formal multiplicative group at the place 2, not "the Frobenius axiom" —
> and the audit shows the *choice* of `[2]` among `[2u]` is no choice at all. (b) The draft's necessity
> witness for `A4` ("no fold, no clock — a kinematics-only world") stands, but it is a witness for
> *the reduction clause*, not for the squaring map.**

> **`[THE MINIMAL SET]` **Four data: `A1` (domain), `A2` (prime), `A5` (band), `C1` (admissibility)** —
> with `A3` and `A4` derived, `A4`'s residue being "reduce by an isotropic `ℤ/2`", and `C2` demoted
> (§R60.3). The draft's headline "FIVE data … with two constraints" becomes **four data with one
> constraint and one instance selection.**

### R60.3 C2 is not an axiom, and the draft uses it two incompatible ways

R54.1 established the dichotomy: either `q` is an independent input (admissibility never relates `q` to
`log₂p`; ratios `0.25/0.5/1/4` exhibited) and the tuning is a *fit*, or `q := n/log₂p` is the counting
cone's grid index and the tuning is a *tautology*.

> **`[NOT AN AXIOM]` And the draft commits to both at once: it lists `C2` as a **constraint binding the
> axioms** and then uses it as the **definition** that counts free data (*"net free data after
> constraints: essentially `(v, q)` with `p`'s class forced"* — which is `log₂p := n/q`). **A statement
> cannot simultaneously be a nontrivial constraint and the definition used to eliminate a parameter.**
> Pick: as a definition it is not an axiom; as a constraint its only justification is the
> self-verification argument R47.2 ruled not-mathematics-as-stated, and R54 priced the resulting row at
> zero bits. **Recommended: demote `C2` to "the instance selection", state it as a property of the
> prize instance, and stop calling it a selection PRINCIPLE.****

The draft's own free-data count survives the demotion unchanged — **two integers choose a universe** —
because that count *is* the definitional reading. R54.4 established the same thing from the other end
(the output ring is generated by `(v, log₂q)`), so the two rounds agree.

### R60.4 The necessity table, tested — and A5's witness runs backwards

Ground-state counts at `n = 16` over all `2^16` subsets:

```text
   q = 0 :  65536 ground states  (fraction 1.000000)   ← the band removed
   q = 1 :    256                (0.003906)            = unions of the 8 antipodal pairs
   q = 2 :     16                (0.000244)            = unions of the 4 cosets of μ_4
   q = 3 :     16                (0.000244)
```

> **`[CORRECTION]` The draft's `A5` witness reads *"no band, no matter — pure vacuum, nothing to
> conserve or confine."* With `q = 0` the Hamiltonian is identically zero, so **every** configuration is
> a ground state: the breakage is **total degeneracy**, the opposite of "pure vacuum". The correct
> witness: *without a band the vacuum sector is everything, so nothing is distinguished — no crystal,
> no classification problem, no `Λ_max`.* A real breakage, stated the right way round. (The `q = 1` and
> `q = 2` counts also re-confirm R40.1's char-0 descent from the other side: `2^8` and `2^4` = unions of
> antipodal pairs and of `μ_4`-cosets respectively.)**

**The circular-import audit (G9's remaining branch).** Every derived item was checked for which axioms
it imports. Three import `C2`, and one of them is this reasoner's own result:

```text
   item                                        imports            needs C2?
   ħ = 2π/n, c = 1, T = 1/log p, ε*, B/D/63.5/16√π, mass ladder,
   m_l·e₂(l) = φ(n), σ = 1, entropy ½/tick, fold = reduction, 13 shells   no
   e₂(l) = log₂p·dyadicMult(q,l)   (R42.2)     A1+A2+A5+C2         YES
   Landauer total = q              (R52.3)     A4+A2+C2            YES
   the flatness row                            C2                  YES (it IS C2)
```

> **`[SELF-CORRECTION of R52.3]` The Landauer chain splits, and only its first half is unconditional:
>
> ```text
>    (i)  UNCONDITIONAL : erasing the n-bit boundary register at T = 1/log p costs
>                         n·(T ln2) = n / log₂p  energy units
>    (ii) THEN C2       : n / log₂p = q,  only because q·log₂p = n
>    check: n/log₂p = 1048576/256 = 4096 = q  ✓ at the prize;  at q = 2048 (same n, p)
>           the cost is still 4096 while q = 2048 — the identification FAILS
> ```
>
> **So the honest statement is: the Landauer cost of erasing the boundary is exactly `n / log₂p`
> (unconditional), and it equals `q` at zero-slack instances only.** R52.3's "eighth appearance of the
> identity, first in energetic units" must carry that condition — the *unconditional* content is that
> the cost is the boundary bit-count divided by the prime's bit-length, which is still a clean result
> and still depends on R48.5's subset audit. The same condition applies to R42.2's per-shell identities;
> **its `l = 12` defect is unaffected**, being a band-window rounding fact rather than a `C2`
> consequence.
>
> **No circular import was found** — no derived item imports `harith`, and the three `C2`-importers are
> now labelled. So G9's second branch is *audited clean*, with three conditionality labels added rather
> than a collapse.**

### R60.5 Sufficiency: the hole is provable, and the missing axiom's TYPE is named

The draft: *"A1–A5 provably generate the phenomenology, but cannot yet prove their own vacuum is UNIQUE
at the working characteristic: that is harith."* The word to fix is **yet**.

> **`[UPGRADED to PROVABLE]` Every item in `A1–A5 + C1` is a statement about **finite algebraic data**:
> a finite cyclic group, a prime congruence, a canonical pairing, an endomorphism, a set of characters,
> a divisibility condition. R44 proved — from strong approximation — that **any** proof of `harith`
> must contain an **archimedean size input or an exact global evaluation**, because finitely many
> finite-place conditions never force an element to vanish.
>
> **Therefore `A1–A5 + C1` are PROVABLY insufficient for `harith`, and the deficiency is typed: the
> axiom set contains no archimedean datum.** This is strictly stronger and more useful than "one hole":
> it says the hole cannot be closed by adding more finite structure, and that any honest extension must
> add a **norm, a height, or a size** — which is exactly the mechanism family R56.2 identified as the
> program's fifth source of inequality (`notes/heights_and_the_window.md`, THM-promoted). **The axiom
> set is under-axiomatised in a named direction.**
>
> And this is the round's cleanest sentence: *the universe these axioms define can compute everything
> about itself except how big its own numbers are — and that is the one thing uniqueness needs.***

### R60.6 The Gödel addendum: all three items resolve, none in Gödel's favour

**(i) Proof length as Gödel's speed-up theorem — killed.**

> **`[KILL]` The speed-up theorem is an **asymptotic** statement about an **infinite family** of
> sentences and two theories: for cofinally many `φ` the shortest `T'`-proof is far shorter than the
> shortest `T`-proof. The prize is **one sentence**. A single sentence has some shortest proof in each
> theory and no asymptotic phenomenon applies to it. **Fourth appearance of the single-instance
> quantifier** (R29 killed a complexity floor, R39.5 killed the diagonal, R49 sharpened "no
> independence hazard", now this). What is true and banked: the brute-force space is `~2^{1048519.5}`,
> and that number is not a speedup theorem.**

**(ii) The circularity hazard as Löb — killed as a naming.**

> **`[KILL]` Löb's theorem concerns a theory's own provability predicate: `T ⊢ (□φ → φ)` implies
> `T ⊢ φ`. The FRI hazard is a **soundness dependency between two certification procedures** (a STARK
> whose security assumes the proximity conjecture must not be used to certify that conjecture), which
> R39.4 already resolved **quantitatively** — the escape costs exactly `2×` queries at every rate, by
> BCHKS Thm 1.9. Naming it "Löb-flavored" adds no theorem and risks implying an incompleteness
> obstruction where there is a priced, escapable dependency. **Keep the informal fence; R39.4's number
> is the content.** R39.5 already located the one genuine Gödel II item: the sentence *"this proof
> system is sound."***

**(iii) The self-certification line — rephrased, using R60.5.**

> **`[REPHRASED]` The draft's *"the universe defined by these axioms can do everything but certify that
> it is the only solution of itself"* must lose its Gödel resonance, because the statement is
> **decidable** (R39.5: `Δ₀`, hence provable-if-true in Robinson arithmetic) and there is no
> independence hazard at all. The correct sentence is R60.5's: **the axioms' vacuum-uniqueness is open,
> decidable, and provably requires an ingredient the axioms do not contain.** Not undecidable —
> **under-axiomatised, in a named direction.** This is the phrasing the draft itself anticipated
> ("open and expensive, not undecidable"), now with the *reason* attached.**

### R60.7 The two closest relatives, sharpened

**'t Hooft — the duality is real and asymmetric.** The scan's finding stands: his open problem is
EXISTENCE (can a cellular automaton reproduce the Standard Model), ours is UNIQUENESS (`harith`).

> **`[SHARPENED]` The mirror is **not** between two problems of comparable difficulty. **Existence
> questions are settled by exhibition, and ours is settled** — §R60.1 exhibits models and R53 certifies
> one — while **uniqueness in this family provably requires an analytic ingredient** (R60.5). So the
> honest comparison: 't Hooft owes an existence proof and has no exhibited model; we have exhibited
> models and owe a uniqueness proof that is provably not algebraic. **The mirror reflects a cheap
> question onto an expensive one**, and the two programmes are complementary rather than symmetric.
> (Also worth recording from the scan: his period-`N` cogwheel is `μ_n` with its Pontryagin dual, `N`
> unconstrained where `A1` forces `n = 2^v`; and his "changeable" evolution is *any* permutation, where
> §R60.2 shows ours is forced up to Galois once one asks for a two-element kernel. Our `A4` is his
> axiom's unique arithmetically-forced special case.)**

**Connes–Rovelli — the named open object is impossible as stated, and the restatement is the finding.**
The scan named *"the KMS-at-`1/log p` realization of the fold tower"*: a von Neumann algebra whose
automorphisms realize (a completion of) the Frobenius tower, with a state KMS at `β = log p`.

> **`[IMPOSSIBLE AS STATED — and here is the obstruction]` A modular flow is a **one-parameter group of
> AUTOMORPHISMS** `ℝ → Aut(A)`. The fold is **not invertible**: `T*T = 2·P_even` has a
> half-dimensional kernel (R35), so it is a proper contraction and generates only a **monoid**. And
> passing to the limit does not help in either direction: on `ℤ₂` multiplication by 2 is injective but
> **not surjective** (`2ℤ₂` has index 2), and on the Prüfer group `ℤ(2^∞)` it is surjective but has
> kernel `ℤ/2`. **At no level of the tower is the fold an automorphism**, so no modular flow can
> realize it, and the object as named cannot exist.
>
> **The restatement, which is a usable research target:** what one can ask for is a von Neumann algebra
> carrying an **endomorphism** `ρ` (not an automorphism) with a state KMS at `β = log p`, in which the
> fold appears as a compression to a corner — i.e. a **crossed product by an endomorphism** (Stacey /
> Exel-type semigroup crossed products, the Cuntz-algebra family), not a modular automorphism group.
> **This changes which literature applies**, and it explains why "the bridge is unbuilt in both
> corpora": the two sides were looking for a group where only a semigroup exists. The `ℤ₂` action *is*
> available invertibly (R43's compact group acts by automorphisms on the boundary), so the natural
> two-part target is: `ℤ₂`-action for the symmetry, endomorphism crossed product for the dynamics.**
>
> Scope, stated plainly: R60 does not construct anything. It converts an impossible target into a
> possible one and names the construction type. That is the whole claim.

### R60.8 What changed

```text
   ADDED  CLOSED   the axiom set is CONSISTENT (exhibited models at v = 4, 8, 20; Dirichlet at
                   every v; R53's certificate at v = 405) — G9's "inconsistency" branch cannot
                   fire, and the circular-import branch is audited clean with three
                   conditionality labels added
   ADDED  [EXACT]  A3 is DERIVABLE from A1 (dual(ℤ/n) ≅ ℤ/n canonically; nondegenerate
                   alternating forms on (ℤ/n)² differ by a unit scalar) — "minimal" is false
   ADDED  [EXACT]  A4 is canonical UP TO GALOIS: the endomorphisms of ℤ/2^v with kernel of
                   order 2 are exactly m = 2u with u odd (v = 3..6), so squaring is forced
                   modulo a symmetry A1 already carries; the axiomatic residue is "reduce by
                   an isotropic ℤ/2" = R59's statement
   ADDED  [EXACT]  ⟹ THE MINIMAL SET IS FOUR DATA: A1, A2, A5, C1 — not "five data and two
                   constraints" but four data, one constraint, one instance selection
   ADDED  [EXACT — the round's best finding] the SUFFICIENCY HOLE IS PROVABLE, and typed:
                   every axiom is finite/algebraic, and R44 proved harith requires an
                   ARCHIMEDEAN size input or an exact global evaluation, so A1–A5+C1 are
                   PROVABLY insufficient and the missing datum is a norm/height/size — exactly
                   R56.2's fifth source of inequality. Under-axiomatised in a NAMED direction
   ADDED  [CORRECTION] A5's necessity witness runs BACKWARDS: q = 0 gives H ≡ 0 and ALL 65536
                   subsets are ground states — total degeneracy, not "pure vacuum"
   ADDED  [SELF-CORRECTION of R52.3] the Landauer result splits: the cost is UNCONDITIONALLY
                   n/log₂p, and equals q only at zero-slack instances. R42.2's per-shell
                   identities carry the same condition; its l = 12 defect does NOT (that is a
                   band-window rounding fact)
   ADDED  [SHARPENED] the 't Hooft duality is ASYMMETRIC: existence is settled by exhibition
                   (ours is settled) while uniqueness provably needs an analytic ingredient —
                   the mirror reflects a cheap question onto an expensive one
   ADDED  [IMPOSSIBLE AS STATED, RESTATED] the Connes–Rovelli "KMS-at-1/log-p realization of
                   the fold tower" cannot exist: a modular flow is a group of AUTOMORPHISMS and
                   the fold is non-invertible at every level (T*T = 2P_even; ×2 is
                   non-surjective on ℤ₂ and has kernel ℤ/2 on ℤ(2^∞)). Restated target: a
                   crossed product by an ENDOMORPHISM with a KMS state at β = log p, plus the
                   ℤ₂-action for the symmetry. Different literature applies
   DEMOTED         C2 from axiom to INSTANCE SELECTION, and the draft's double use of it (both
                   a binding constraint and the definition that counts free data) is flagged as
                   incompatible; the two-integer free-data count survives unchanged
   KILLED          Gödel's speed-up theorem as a name for the proof-length residual (asymptotic
                   over a family; the prize is one sentence — single-instance quantifier, 4th
                   appearance); Löb as a name for the circularity hazard (R39.4's 2× is the
                   content)
   REPHRASED       "cannot certify it is the only solution of itself" → vacuum-uniqueness is
                   open, DECIDABLE, and provably requires an ingredient the axioms lack
```

**The finding, in one sentence.** The axiom set survives its audit as **consistent** — models are
exhibited, so the loudest branch of the program's own `G9` falsifier cannot fire — but it survives as a
*different* set than advertised: `A3` is a consequence of `A1` and `A4` is canonical up to Galois (the
endomorphisms of `ℤ/2^v` with a two-element kernel are exactly squaring times an automorphism), so the
minimal generating set is **four data, not five**, with `C2` demoted from selection *principle* to
instance *selection* because the draft uses it simultaneously as a constraint and as the definition that
eliminates a parameter; `A5`'s necessity witness runs backwards (removing the band makes **every**
configuration a ground state, total degeneracy rather than pure vacuum); and the sufficiency caveat
upgrades from a caveat to a theorem — **every axiom in the list is finite and algebraic, and R44 proved
`harith` needs an archimedean input, so the set is *provably* insufficient and the missing datum's type
is named**: a norm, a height, a size, which is precisely the mechanism family the corpus already runs.
Along the way the Gödel addendum resolves entirely against Gödel (the speed-up theorem is asymptotic and
the prize is one sentence; Löb is the wrong name for a priced dependency; and "cannot certify itself" is
under-axiomatisation, not undecidability), the 't Hooft mirror turns out asymmetric (existence is settled
by exhibition and ours *is* settled), and the Connes–Rovelli bridge is shown **impossible as named** —
the fold is non-invertible at every level, so no modular flow can realize it — with a possible
replacement target supplied: a crossed product by an endomorphism, carrying a KMS state at `β = log p`.


---

## R61 (task #106) — the provenance question is settled EXACTLY: R12's slack constant and the degenerate-branch equator sum are the SAME RATIONAL, because `C(128,64) = 2·C(127,64)` — plus three corrections to the surrounding claims (the 2-part is exact at only half the levels; the kernel-pinning interval is wrong; the Stirling correction is first-order, not exact) (2026-07-29)

*Audit of DEEP's "The degenerate-branch sum sequence, and 16√π proved from the domain", with
`Proxigap/Domain/Sliver.lean` (`SLIVER.RATIONAL.THM`) as the pinning input: the constant is the exact
rational `2^129/C(128,64) = 28.4147…`, certified in `(28.4147, 28.4148)`, strictly above `16√π` by
`0.196 %`. `Sliver.lean`'s own fence assigns the provenance question to this round: *"That R12's slack
constant IS this number — rather than an independently fitted 28.4 that happens to agree to four
digits — is a claim about how that constant was obtained, and belongs to R61's audit, not to Lean."*
Arithmetic in `experiments/r61_sliver_provenance.py`.*

### R61.0 Verdicts

```text
  item                              tag          verdict
  --------------------------------  -----------  -----------------------------------------
  "R12's slack constant IS          CONFIRMED,   YES, and EXACTLY — they are the SAME
   2^129/C(128,64)"                 EXACTLY      RATIONAL, not two numbers agreeing to four
   (the round's assigned question)                digits. R12's constant is
                                                 2^128/C(127,64), and C(128,64) =
                                                 2·C(127,64) because C(127,63) = C(127,64)
                                                 (central entries of an ODD row) plus
                                                 Pascal. One line
  "the 2-part is exact at every      FALSE        √(2B) is rational — indeed a 2-power — iff
   level (16 = √(2B) = 2^4)"                      2B = 2^{k+1} is a perfect square, i.e. iff
                                                 k is ODD: B = 2, 8, 32, 128, 512. At
                                                 B = 4, 16, 64 it carries an extra √2. The
                                                 prize's B = 2^7 is one of the good levels,
                                                 which is WHY the constant looks clean there
  "the kernel-pinning of the         WRONG at     log₂(2S_B) ∈ [4,5] ⟺ B ∈ [41, 163]
   sliver in [4,5] bits is the       the upper    approximately; among 2-powers exactly
   statement B ∈ [64, 256]"          end          {64, 128}. At B = 256 the sliver is 5.327
                                                 bits, outside [4,5]
  "the finite-level correction is    OVERCLAIMED  the residual against 1 + 1/(4B) scales like
   the first Stirling term exactly"               1/B² with a STABLE coefficient ≈ +0.031 at
                                                 every level B = 8..1024, so the correction
                                                 is 1 + 1/(4B) + Θ(1/B²). Six-digit agreement
                                                 is not exactness
  "the gap between the best          LITERAL,     sliver_bits(B) = ½ + ½log₂B + ½log₂π, so at
   inductive constant 4 and the      and now      B = 128 the π-free term is ½ + 7/2 = 4
   Gaussian π" (SYNTHESIS)           EXACT        EXACTLY and the gap is exactly
                                                 ½log₂π = 0.825748 bits. The "4" and the "π"
                                                 are the two summands of one closed form
  "16√π proved from the domain"      SCOPED       the Wallis-limit reading survives with the
                                                 corrections above; the honest headline is
                                                 that the domain's rational equator sum
                                                 BRACKETS its archimedean shadow from above,
                                                 at ONE distinguished level, by 0.196 %
```

### R61.1 The assigned question, answered: it is an identity, not an agreement

R12's slack constant is the ratio of the budget to the anchored maximum:
`2^128 / C(127,64)` (SYNTHESIS §1: *"at the prize point this is `C(127,64) = 2^123.17` vs budget
`2^128` — the 4.83-bit sliver"*). DEEP's candidate is the degenerate-branch equator sum
`2·S_128 = 2^129 / C(128,64)`. Exactly:

```text
   C(127, 64) = 11975573020964041433067793888190275875
   C(128, 64) = 23951146041928082866135587776380551750
   C(128,64) = 2·C(127,64)                                          TRUE

   2^128 / C(127,64) = 28.4147043591…
   2^129 / C(128,64) = 28.4147043591…
   EQUAL AS RATIONALS                                               TRUE
```

> **`[EXACT — the provenance question, settled]` **The two constants are the same rational number**,
> and the proof is one line: `C(128,64) = C(127,64) + C(127,63)` by Pascal, and `C(127,63) = C(127,64)`
> because `127 − 63 = 64` — the two central entries of an **odd** row are equal. Hence
> `2^129/C(128,64) = 2^129/(2·C(127,64)) = 2^128/C(127,64)`.
>
> So the answer to *"is R12's `28.4` an independently fitted decimal that happens to agree to four
> digits?"* is **no, and not even nearly**: there is nothing to agree, because there is one number.
> The census's slack constant, the "latent heat" of `4.8286` bits, and the degenerate branch's equator
> sum at `B = 128` are three names for `2^128/C(127,64)`. **`Sliver.lean` proved the mathematical half;
> this closes the historical half, and the closure is an identity rather than a coincidence — which is
> the strongest possible form of the answer.****

**Why this matters beyond bookkeeping.** The corpus has a standing hazard of renaming (R57.3 found
`p ≡ 1 mod n` with five names and one consequence). This is the opposite case and worth distinguishing:
here the multiple names are **provably the same object**, so the naming is compression, not
duplication. The distinction to carry: *renaming is a defect when the names have no consequence;
identifying is a gain when the identification is a theorem.*

### R61.2 Three corrections to the surrounding claims

**(a) The 2-part is exact at HALF the levels, not every level.** DEEP: *"the 2-part is exact at every
level (`16 = √(2B) = 2^4` from `B = 2^7`)"*.

```text
   B = 2^k :   2   4       8   16      32   64      128  256      512  1024
   √(2B)   :   2   2√2     4   4√2      8   8√2      16   16√2     32   32√2
   rational?  yes  no     yes   no     yes   no     yes    no     yes    no
              (k odd)             (k even)
```

> **`[CORRECTION]` `√(2B)` is rational — indeed a **2-power** — exactly when `2B = 2^{k+1}` is a perfect
> square, i.e. when `k = log₂B` is **odd**: `B = 2, 8, 32, 128, 512`. **The prize's `B = 128 = 2^7` is
> one of the good levels, and that is precisely why the constant looks clean there** (`16 = √256`). At
> `B = 4, 16, 64` the 2-part carries an extra `√2` and there is no `2^a√π` form at all.
>
> **Scope this imposes on R51.4.** R51.4's factorisation `16√π = 2^4·Γ(1/2)` — the mixed
> place-2 × place-`∞` entry of the three-place taxonomy — is stated **at `B = 128`** and is correct
> there; but it **does not generalise up the tower**, and any future use of "the constant factors by
> place at every level" must be withdrawn. The taxonomy claim survives; its universality does not.**

**(b) The kernel-pinning interval is wrong at the upper end.** DEEP: *"the kernel-pinning of the sliver
in `[4,5]` bits is the statement `B ∈ [64, 256]`"*.

```text
   log₂(2S_B) :  B = 32 → 3.8370   64 → 4.3314   128 → 4.8286   256 → 5.3272   512 → 5.8265
   in [4,5]   :        no              YES           YES            NO             no
   continuum (2S_B ≈ √(2πB) ∈ [16,32]) :   B ∈ [40.7, 163.0]
```

> **`[CORRECTION]` At `B = 256` the sliver is `5.327` bits, outside `[4,5]`. The correct statement is
> **`B ∈ [41, 163]` approximately, i.e. among 2-powers exactly `{64, 128}`.** The upper endpoint `256`
> in the draft is off by a factor of ~1.6 in `B` — presumably read off the `2S_B` interval `[16,32]`
> rather than solved for `B`. The *content* of the pinning claim survives and is in fact sharper: the
> sliver lands in `[4,5]` bits at exactly **two** tower levels, one of which is the prize's.**

**(c) The Stirling correction is first-order, not exact.** DEEP: *"the finite-level correction is the
first Stirling term exactly — measured ratio `2S_128/(16√π) = 1.001955` vs `1 + 1/(4B) = 1.001953`"*.

```text
      B    2S_B/√(2πB)      1 + 1/(4B)       residual      residual · B²
      8    1.0316609528    1.0312500000     4.110e−04        0.026301
     32    1.0078418172    1.0078125000     2.932e−05        0.030021
    128    1.0019550137    1.0019531250     1.889e−06        0.030944
   1024    1.0002441704    1.0002441406     2.977e−08        0.031212
```

> **`[OVERCLAIMED]` The residual scales as `1/B²` with a **stable coefficient ≈ +0.031** across seven
> levels, so the correction is `1 + 1/(4B) + Θ(1/B²)` — the first Stirling term **plus a measured
> second-order term**, not "exactly" the first term. Six-digit agreement at one level is not
> exactness, and the word must be replaced. (This is the same discipline R53 applied to the `Λ`-excess:
> before calling an agreement exact, vary the level and look at the residual's scaling.) **The
> qualitative claim survives intact — the finite value sits ABOVE its archimedean limit, and the sign
> is fixed by the first Stirling term — which is what `Sliver.lean` actually certifies.****

### R61.3 What the "inductive constant 4" is, exactly — and it is the round's second result

SYNTHESIS §1 describes the sliver as *"the 4.83-bit sliver, kernel-pinned in [4,5] bits, whose value is
the gap between the best inductive constant 4 and the Gaussian π"*. That sentence has always read as
metaphor. It is not.

```text
   sliver_bits(B)  =  1 + ½log₂(πB/2)  =  ½ + ½log₂B + ½log₂π
                                          └───┬────┘   └──┬──┘
                                        the π-FREE term   ½log₂π = 0.825748

   B = 64  : π-free 3.5000 , total 4.325748
   B = 128 : π-free 4.0000 , total 4.825748          ← the π-free term is EXACTLY 4
   B = 256 : π-free 4.5000 , total 5.325748
```

> **`[EXACT]` **At `B = 128` the π-free term is `½ + 7/2 = 4` exactly, and the gap to the full value is
> exactly `½log₂π = 0.825748` bits.** So SYNTHESIS's sentence is literal: the "best inductive constant
> 4" is the π-free summand `½ + ½log₂B` evaluated at the prize's `B`, and "the Gaussian π" is the other
> summand. **The `4` is not a bound anyone proved and the `π` is not decoration — they are the two
> terms of one closed form**, and the sliver is their sum.
>
> And the level-dependence closes the round's own loop: the π-free term is an **integer** exactly when
> `½ + ½log₂B ∈ ℤ`, i.e. when `log₂B` is **odd** — `B = 2, 8, 32, 128, 512` — which is the **same set of
> good levels as §R61.2(a)**, and for the same reason (`2B` a perfect square). So the two clean features
> of the prize's level — a rational 2-part and an integral inductive constant — are one arithmetic fact
> about `log₂B` being odd, not two.**

### R61.4 What survives of "16√π proved from the domain"

> **`[SCOPED]` The reading survives, with its universality removed. What is true and now pinned:
> **at the distinguished level `B = 128`, the domain's own rational equator sum `2^128/C(127,64)`
> brackets its archimedean shadow `16√π` from above by `0.196 %`, with the direction fixed by the first
> Stirling term** (`Sliver.lean`, certified). What is not true: that the factorisation into a 2-power
> times `√π` holds at every level (it holds at half of them), that the Stirling correction is exact
> (it is first-order plus `Θ(1/B²)`), or that the `[4,5]`-bit window corresponds to `B ∈ [64,256]`
> (it is `{64,128}` among 2-powers).
>
> **And the headline sentence should be the strong one, which is now a theorem rather than a slogan:**
> the census's latent heat was never transcendental *and never fitted* — it is `log₂` of
> `2^128/C(127,64)`, a single rational with three names, whose archimedean limit is `16√π` and whose
> closed form is `½ + ½log₂B + ½log₂π` with the two summands being exactly the corpus's "inductive 4"
> and "Gaussian π". The unresolved half is unchanged and is not arithmetic: **rigidity is still the
> whole question, and everything after it is a Wallis product** (DEEP's own closing line, which this
> round leaves standing).**

### R61.5 What changed

```text
   ADDED  [EXACT — the assigned question] R12's slack constant 2^128/C(127,64) and the
                  degenerate-branch equator sum 2^129/C(128,64) are the SAME RATIONAL, because
                  C(128,64) = 2·C(127,64) (Pascal + C(127,63) = C(127,64), the central entries
                  of an odd row). Provenance settled by an identity, not an agreement:
                  28.4147043591… with the 38-digit binomials exhibited
   ADDED  [EXACT] sliver_bits(B) = ½ + ½log₂B + ½log₂π, so at B = 128 the π-free term is
                  EXACTLY 4 and the gap is EXACTLY ½log₂π = 0.825748 — SYNTHESIS's "the gap
                  between the best inductive constant 4 and the Gaussian π" is literal, and the
                  two are summands of one closed form
   ADDED  [EXACT] the prize level's two clean features are ONE fact: the 2-part is a 2-power and
                  the inductive constant is an integer exactly when log₂B is ODD
                  (B = 2, 8, 32, 128, 512)
   CORRECTED      "the 2-part is exact at every level" → at HALF the levels (√(2B) rational iff
                  2B is a perfect square iff log₂B odd). R51.4's 16√π = 2^4·Γ(1/2) is correct AT
                  B = 128 and does NOT generalise up the tower — that scope must be carried
   CORRECTED      "the kernel-pinning in [4,5] bits is B ∈ [64,256]" → B ∈ [41,163], i.e. among
                  2-powers exactly {64, 128}; at B = 256 the sliver is 5.327 bits
   CORRECTED      "the finite-level correction is the first Stirling term exactly" → first order
                  PLUS a measured Θ(1/B²) residual with stable coefficient ≈ +0.031 across
                  B = 8..1024. Six-digit agreement at one level is not exactness
   SCOPED         "16√π proved from the domain": the bracket is certified at ONE distinguished
                  level, by 0.196 %, with the sign fixed — the universality claims are withdrawn
   NOTED  [METHOD] renaming vs identifying: R57.3's five names for p ≡ 1 mod n was a defect
                  (names with no consequence); this round's three names for 2^128/C(127,64) is a
                  gain (the identification is a theorem). The distinction is worth carrying
```

**The finding, in one sentence.** The question this round was assigned — whether the census's slack
constant is genuinely the degenerate branch's equator sum or merely a decimal that agrees with it — is
settled in the strongest available form: **they are the same rational number**, since
`C(128,64) = 2·C(127,64)` by Pascal together with the equality of the two central entries of an odd
row, so `2^129/C(128,64)` *is* `2^128/C(127,64) = 28.4147043591…` and there was never anything to
agree; and the same audit turns SYNTHESIS's long-standing metaphor into arithmetic —
`sliver_bits(B) = ½ + ½log₂B + ½log₂π`, so at `B = 128` the "best inductive constant 4" is exactly the
`π`-free summand and "the Gaussian `π`" is exactly `½log₂π = 0.825748` bits — while three surrounding
claims need repair: the 2-part is a clean 2-power at only **half** the tower levels (exactly when
`log₂B` is odd, which is also exactly when the inductive constant is an integer — one fact, not two,
and the prize sits on a good level), the `[4,5]`-bit window is `B ∈ [41,163]` rather than `[64,256]`,
and the Stirling correction is first-order plus a measured `Θ(1/B²)` residual rather than exact — so
what survives, now certified rather than asserted, is that **the domain's own rational sum brackets its
archimedean shadow from above by `0.196 %` at one distinguished level**, and that the latent heat was
never transcendental and never fitted.


---

## R62 (task #108) — Lorentz and spinors: the absence half is a THEOREM and stronger than advertised (the ultrametric's isometry group has order `2^{n−1}` and *every* element preserves the filtration), the presence half is real as algebra and empty as geometry (`SL₂` is the spin group of a ternary form, acting on phase space), and "Dirac spinor = the Weil rep" is killed twice (2026-07-29)

*Adjudication of DEEP's eighth seed batch (Lorentz transformations, Lorentz group, Dirac spinors).
Link fetched first: Wikipedia "Metaplectic group" — whose verbatim content decides one of the two
corrections. Arithmetic in `experiments/r62_lorentz_spinors.py`. Inputs: R36's Galois invariance of
`v₂`, R40/R59's chirality, R46's `S² = n·PARITY`, R50.1's absent fermions, R55's 2+1 finding, R57's
factor-4 correction, R58's split CSA.*

### R62.0 Verdicts

```text
  pre-registered half               tag          verdict
  --------------------------------  -----------  -----------------------------------------
  THE ABSENCE HALF: "boosts have    THEOREM,     LANDS, and the theorem is already banked:
   no analogue AS A THEOREM"        IDENTIFIED   Aut(ℤ/2^v) = (ℤ/2^v)^× acts by ODD
                                                 multiplication and v₂(ux) = v₂(x), so the
                                                 filtration is an invariant of the FULL
                                                 automorphism group — and since
                                                 Gal ≅ Aut(μ_n) there is no larger structure
                                                 group to check. R36 IS the boost-absence
                                                 theorem
  → and it is STRONGER than          [EXACT]      the absence is NOT a shortage of symmetry:
    advertised                                    the full isometry group of the ultrametric
                                                 is Aut(rooted binary tree) of order
                                                 2^{2^v − 1} = 2^{n−1} (brute-forced at
                                                 v = 2, 3), astronomically larger than
                                                 |Aut(μ_n)| = 2^{v−1}, and EVERY element
                                                 preserves v₂ of differences by definition of
                                                 isometry. Boosts need an INDEFINITE form; an
                                                 ultrametric has no signature at all
  THE PRESENCE HALF: "the Lorentz-   [EXACT],     SL₂(ℤ/n) = Sp₂(ℤ/n) acts by conjugation on
   like sector is SL(2)/Sp(2) via    then SCOPED  the 3-space of trace-zero matrices
   the Weil representation"                       preserving det — a ternary quadratic form —
                                                 exactly as SL₂(ℝ) ≅ Spin(2,1) (1000 checks,
                                                 0 violations). So the group IS a spin group
                                                 and IS "2+1-dimensional", independently
                                                 matching R55. SCOPE: it acts on PHASE space
                                                 and the form is AUXILIARY — real as algebra,
                                                 empty as geometry, hence consistent with the
                                                 absence half rather than in tension with it
  "ζ₈ = the double-cover phase"      CORRECTED    the fetched source is decisive: the
                                                 metaplectic group is "the double cover", with
                                                 "kernel ℤ/2ℤ, the cyclic group of order 2".
                                                 8 ≠ 2. SECOND occurrence of the same
                                                 factor-4 error R57 corrected for the Hilbert
                                                 symbol; the home is the WEIL INDEX in μ₈ =
                                                 Milgram's σ = 1 (R55), in R58's ℤ/8
  "the even/odd Weil halves = the    [EXACT],     stands: S² = n·PARITY (R46) gives the split,
   two chiralities, fold as the      banked ×3    the fold keeps even (R40.4), and R59.2
   chirality selector"                            supplies the reason (μ^{-1}(0)). Nothing new
                                                 to add beyond the third derivation
  "Dirac spinor = the full Weil      KILLED       twice: (i) Dirac spinors are CLIFFORD-algebra
   rep"                                          modules (anticommuting, orthogonal group),
                                                 the Weil rep is a WEYL-algebra module
                                                 (commuting, symplectic group) — the same
                                                 construction for different groups, not each
                                                 other; (ii) R50.1: no fermionic sector, so no
                                                 Dirac spinors to identify with
  "the Weil rep is Kostant's         UNSOURCED    the fetched page does NOT use the term
   SYMPLECTIC SPINOR representation                "symplectic spinor". Recorded as terminology
   (verify the term)"                             pending a source, not as content — per
                                                 mode-12 discipline
```

### R62.1 The absence half: formulated, answered no, and the answer was already on the shelf

```text
   v :   3    4    5    6          |Aut(ℤ/2^v)| = φ(2^v) = 2^{v−1}
   every u ∈ Aut is ODD                                            true
   v₂(u·x) = v₂(x) for all u ∈ Aut and all x                       true
```

> **`[THEOREM, identified rather than proved]` `Aut(ℤ/2^v) = (ℤ/2^v)^×` acts by multiplication by odd
> units, and `v₂(ux) = v₂(u) + v₂(x) = v₂(x)`. So **the filtration index — the model's time coordinate
> (R52) — is an invariant of the full automorphism group of the domain.** A boost is by definition a
> symmetry that mixes the time direction with a spatial one; no symmetry of this object moves `v₂` at
> all, so **there are no boosts, and the statement is a theorem.**
>
> **And the theorem is R36.** `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^× ≅ Aut(μ_n)` — the Galois group and the domain's
> automorphism group are *the same group* — so R36's *"`v₂` is a Galois invariant"* already says
> everything, and there is no larger structure group left to check. R62's contribution is not a new
> theorem but the identification: **the corpus's answer to "can the Lorentz question even be
> formulated here?" upgrades from "no" to "formulated, and answered negatively by a banked theorem."**
> The brief asked for exactly that upgrade and it is delivered.**

### R62.2 And the absence is not poverty: a symmetry group of order `2^{n−1}` with no boosts

The obvious objection to any "no boosts" claim is that the object might simply be too rigid to have
interesting symmetries. It is not. Take the *full* isometry group of the tower's ultrametric
`d(x,y) = 2^{−v₂(x−y)}` — i.e. all bijections preserving the metric, not merely the group
automorphisms. That is the automorphism group of the rooted binary tree:

```text
   v = 2, n = 4  : brute force gives 8   = 2^{2²−1} = 2^3     ✓
   v = 3, n = 8  : brute force gives 128 = 2^{2³−1} = 2^7     ✓
   v = 20        : predicted 2^{2^20 − 1} = 2^{1048575}
   compare       : |Aut(μ_n)| = 2^{v−1} = 2^19 at v = 20
```

> **`[EXACT]` **The model's geometric symmetry group has order `2^{n−1}` — one bit per boundary site
> less one — which is larger than the group automorphisms by `2^{1048556}`, and EVERY element of it
> preserves `v₂` of differences.** It must: the metric *is* `2^{−v₂(x−y)}`, so an isometry cannot
> change `v₂` without changing the metric. **So the absence of boosts is not a shortage of symmetry —
> it is a property of the KIND of metric.** Boosts are the isometries that mix a timelike with a
> spacelike direction of a form of signature `(1,k)`; an ultrametric has **no signature at all**
> (R52.5: the object is a filtered group, not a spacetime), so the boost is not merely absent but
> unformulable *in the geometry*, while being perfectly formulable and false *as a question about
> `Aut`*. That is the sharpest available statement of the Lorentz gap.**

**The falsifier this poses, which the registry already carries as `G8`.** If the physical world's
Lorentz symmetry is exact at the substrate level with no preferred filtration, the time-as-`v₂` layer
dies. Conversely, an observed Planck-scale dispersion anomaly — a preferred filtration showing up as
energy-dependent propagation — would support it. R62 changes nothing about `G8` except to make the
model's side of it a theorem rather than an absence of development: **the model does not fail to
predict Lorentz invariance; it predicts its violation at the substrate, with the violation's structure
fixed (a filtration no symmetry can rotate).**

### R62.3 The presence half: `SL₂` is a spin group, and it acts in the wrong place

```text
   1000 checks (200 random SL₂(ℤ/16) elements × 5 trace-zero X each):
     conjugation preserves trace-zero  AND  preserves det(X)          0 violations
   q(X) = −det(X) = a² + bc  on X = [[a,b],[c,−a]]  — a nondegenerate TERNARY form
```

> **`[EXACT]` `Sp₂(ℤ/n) = SL₂(ℤ/n)` acts on the 3-dimensional space of trace-zero `2×2` matrices by
> conjugation, preserving a ternary quadratic form — **which is exactly the classical map
> `SL₂(ℝ) ≅ Spin(2,1)`.** So the model's symplectic group *is* the spin group of a rank-3 form and is
> "2+1-dimensional" in that algebraic sense. **This independently matches R55**, which reached
> "2+1-like" from an entirely different direction (empty bulk, no local degrees of freedom, a framing
> anomaly instead of gravitons). Two routes, one dimension count — worth recording as a genuine
> cross-check rather than a coincidence, since neither used the other.**
>
> **`[SCOPED — and the scope is what reconciles the two halves]` The group acts on **phase space**
> `(ℤ/n)²`, and the ternary form lives in an **auxiliary** representation (trace-zero matrices), not on
> the domain and not on the filtration. Over `ℤ/n` there is no signature — signature needs `ℝ` — so
> there is no light cone in that 3-space either. **Real as algebra, empty as geometry.** So the
> presence half does not contradict the absence half: there *is* a Lorentz-shaped group, and it acts
> nowhere near the model's space or time. The honest sentence: *the model has the group and not the
> geometry.***

### R62.4 The two corrections, one of them a repeat offender

**(a) `ζ₈` is not the double-cover phase — second occurrence of one error.** The fetched source is
decisive and verbatim: *"The metaplectic group is the double cover of the symplectic group `Sp2n`"*,
and the symplectic group *"admits a unique perfect central extension with the kernel `ℤ/2ℤ`, the cyclic
group of order 2, which is called the metaplectic group."*

> **`[CORRECTION]` A double cover's cocycle is `μ₂`-valued. Our anomaly is `ζ₈`, of order **8** (R55:
> exponent exactly 1, at five `n`). `8 ≠ 2`, so `ζ₈` cannot be the double-cover phase. **This is the
> second occurrence of the same factor-4 error**: R57.2 corrected it for the Hilbert symbol (also
> `μ₂`), and it recurs here for the cover. The home is settled twice over: the **Weil index** in `μ₈`,
> equal to Milgram's signature mod 8 (`σ = 1`, R55), living in the `ℤ/8` of finite quadratic forms
> (R58.3). **Recommendation: any future text pairing `ζ₈` with a two-valued object should be checked
> against the order first** — the pattern is that `μ₈` keeps being mistaken for `μ₂` because both are
> "the sign-ish thing in the metaplectic story".**

**(b) "Dirac spinor = the full Weil rep" — killed twice.**

> **`[KILL]` **(i) Wrong algebra and wrong group.** Dirac spinors are modules over a **Clifford**
> algebra — anticommuting generators, orthogonal group — while the Weil representation is a module over
> the **Weyl** algebra — commuting generators, symplectic group. They are the *same construction
> performed for different groups*, which is exactly why they are not each other. R58 verified our side:
> the Weyl algebra is a central simple algebra of degree `n`, split over `F_p`.
> **(ii) There is nothing to identify with.** R50.1 proved this model has **no fermionic sector** at
> three levels, so it has no Dirac spinors at all.
> The surviving statement is the correct and weaker one: **the object carries the metaplectic/Weil
> representation, which is the symplectic analogue of a spinor representation.** And the term
> *"symplectic spinor"* — which the brief asked to verify — **does not appear on the fetched page**, so
> its attribution is recorded as unsourced terminology this round rather than asserted. One further
> fetch would settle it; nothing in the round depends on it.**

**(c) The one half that needs no work.** *"The even/odd Weil halves = the two chiralities with the fold
as chirality selector"* is exact and already banked three times: `S² = n·PARITY` gives the split
(R46.2, verified to `1.2·10^{−13}` at `n = 4..64`), the fold keeps the even half (R40.4's forced
chirality), and R59.2 supplies the reason (the even sector is `μ^{-1}(0)` of the reduction's moment
map). R62 adds nothing except to note that this is now the *third* independent derivation of one fact.

### R62.5 What changed

```text
   ADDED  [THEOREM, identified] NO BOOSTS: Aut(ℤ/2^v) = (ℤ/2^v)^× acts by odd multiplication and
                  v₂(ux) = v₂(x), so the filtration is invariant under the FULL automorphism
                  group; and since Gal ≅ Aut(μ_n) there is no larger structure group, so R36 IS
                  the boost-absence theorem. The Lorentz question is now FORMULATED and ANSWERED
   ADDED  [EXACT] and the absence is not poverty of symmetry: the ultrametric's full isometry
                  group is Aut(rooted binary tree) of order 2^{2^v−1} = 2^{n−1} (brute-forced at
                  v = 2, 3; 2^1048575 at the prize) versus 2^{v−1} for Aut(μ_n), and EVERY element
                  preserves v₂ by definition of isometry. Boosts need an INDEFINITE form; an
                  ultrametric has no signature
   ADDED  [EXACT] SL₂(ℤ/n) = Sp₂(ℤ/n) is the SPIN GROUP of a ternary quadratic form (conjugation
                  on trace-zero matrices preserving det; 1000 checks, 0 violations), exactly as
                  SL₂(ℝ) ≅ Spin(2,1) — so "2+1-dimensional" independently, matching R55 by a
                  disjoint route
   ADDED  [SCOPE] and it acts on PHASE space with the form AUXILIARY, with no signature over ℤ/n:
                  the model has the Lorentz-shaped GROUP and not the GEOMETRY, which is what
                  reconciles the presence half with the absence half
   ADDED  [G8 sharpening] the model does not fail to predict Lorentz invariance — it predicts
                  substrate-level violation with the violation's structure fixed (a filtration no
                  symmetry can rotate)
   CORRECTED      "ζ₈ = the double-cover phase": the fetched source says the cover has kernel ℤ/2ℤ,
                  and 8 ≠ 2. SECOND occurrence of R57's factor-4 error; the home is the Weil index
                  in μ₈ = Milgram's σ = 1 (R55) in R58's ℤ/8. Check the ORDER first, always
   KILLED         "Dirac spinor = the full Weil rep": Clifford vs Weyl algebra, orthogonal vs
                  symplectic group — the same construction for different groups; and R50.1 leaves
                  no fermionic sector to identify with
   UNSOURCED      "the Weil rep is Kostant's SYMPLECTIC SPINOR representation": the term does not
                  appear on the fetched page; recorded as terminology pending a source, per
                  mode-12 discipline. Nothing in the round depends on it
   NOT NEW        the even/odd chirality item — third independent derivation of one banked fact
                  (R46's S² = n·PARITY, R40's forced chirality, R59's μ^{-1}(0))
```

**The finding, in one sentence.** Both halves of the eighth batch resolve, and they resolve into a
single clean statement: **the model has the Lorentz-shaped group and not the Lorentz-shaped geometry.**
The absence half is a theorem and the theorem was already on the shelf — every automorphism of `ℤ/2^v`
is multiplication by an odd unit, so `v₂` is invariant under the full automorphism group, which *is*
the Galois group, so R36 already answered the boost question negatively — and R62 strengthens it in the
direction that matters against the obvious objection: the absence is **not** rigidity, because the
ultrametric's full isometry group has order `2^{n−1}` (brute-forced at small `v`), vastly larger than
the group automorphisms, and *every* element of it preserves the filtration by the definition of
isometry, so what forbids boosts is that an ultrametric has **no indefinite form** rather than that the
object has too few symmetries; meanwhile the presence half is real — `SL₂(ℤ/n) = Sp₂(ℤ/n)` genuinely is
the spin group of a ternary quadratic form, `2+1`-dimensional in exactly the sense that
`SL₂(ℝ) ≅ Spin(2,1)`, which independently reproduces R55's `2+1` finding by a disjoint route — but it
acts on **phase space** with the form auxiliary and no signature available over `ℤ/n`, so it never
touches space or time and the two halves do not collide; and the batch's two spinor claims fail, one of
them instructively: `ζ₈` is *not* the double-cover phase (the cover's kernel is `ℤ/2ℤ`, verbatim — the
second occurrence of the same factor-4 confusion R57 corrected, with the correct home being the Weil
index and Milgram's `σ = 1`), and "Dirac spinor = the Weil rep" dies on both the algebra (Clifford
versus Weyl) and on R50.1's absent fermions.


---

## R63 (task #109) — wormholes: the renaming chain is EXACT (harith = "no configuration has more than `2^128 − 1` mouths", the best one-sentence statement of the prize for physicists), the flagged causality claim is CORRECTED (the band cuts across all shells; what protects causality is one-slice-ness plus fold-covariance), ER=EPR is a tautology in-model, and "one and all" is a pun (2026-07-30)

*Adjudication of DEEP's "Wormholes, ER=EPR, and how the crystal is both one and all", with the
coordinator's flag on duty (4) as an input. Arithmetic in `experiments/r63_wormholes.py`.*

### R63.0 Verdicts

```text
  duty / claim                      tag          verdict
  --------------------------------  -----------  -----------------------------------------
  (1) the RENAMING CHAIN            [EXACT], and THE STRONGEST ITEM, and it survives: the
   fibre = mouth bundle;            PRICED       census fibre IS the PTE-equivalence class
   Λ_max = max connectivity;                     of M = {M} ∪ its wormhole partners, so
   harith = a mouth bound                        Λ_max = max class size and MOUTHS =
                                                 Λ_max − 1. Verified on small censuses
                                                 (n = 16, q = 2: Λ_max = 4, mouths = 3).
                                                 Exact as a TRANSLATION, zero mathematical
                                                 gain, vocabulary STIPULATED not earned
  (4) "a wormhole connects          CORRECTED    the flag is right: the band {1..q} contains
   configurations agreeing on all                rows at EVERY depth 0..log₂q
   shells up to depth log₂q"                     (2^{11−l} rows at depth l for l ≤ 11 at the
                                                 prize, 1 at l = 12), so band-agreement is
                                                 not agreement "up to a depth" and the
                                                 "deep/dark sector" and "shell-preserving"
                                                 framing must go
  → and the REPLACEMENT              [EXACT]      p_r(fold M) = p_{2r}(M), so PTE-agreement on
                                                 rows 1..q DESCENDS to rows 1..⌊q/2⌋ one
                                                 level down (verified: 69 PTE pairs across
                                                 five cells, all descend). Causality is
                                                 protected because the relation is between
                                                 two configurations on ONE slice and the fold
                                                 carries it COVARIANTLY — not because it
                                                 preserves shells
  ER = EPR in-model                 TRUE AND     both sides are DEFINED as PTE-equivalence,
                                    EMPTY        so their identity is a tautology carrying no
                                                 information. Physics's ER=EPR has content
                                                 because the two sides are independently
                                                 defined. Same verdict shape as R41.1's
                                                 finite Cardy condition
  → the traversable / non-           [EXACT]      this half is NOT a tautology: groupoid
    traversable refinement                        reachability is independent of moment
                                                 equality, so "anchored = connected AND
                                                 reachable, sporadic = connected and NOT
                                                 reachable" is real content — and it is the
                                                 crystal/gas split
  "replica wormhole = the           [VOCAB]      same connected/disconnected BOOKKEEPING,
   connected saddle = λ ≠ 0"                      different objects (a saddle of a
                                                 gravitational path integral vs a nonzero
                                                 term in a moment expansion)
  "one fermion or the whole         SEMANTIC     the "tension" is an ambiguity of reference,
   substrate" via BASIS             + PUN        not a paradox: "the crystal" denotes both one
                                                 comb and the family of n stabilizer
                                                 eigenvectors. Noting that a basis is both
                                                 its vectors and their span dissolves the
                                                 ambiguity and proves nothing
  → and via CYCLICITY                PUN          "one generator's orbit is the whole space"
                                                 is the definition of cyclic (= axiom A1); a
                                                 generator is not the group. Pun on "one"
  "geometry is gauge, connectivity  [EXACT],     correct and already banked: R36's Galois
   is truth"                        not new      invariance makes angular position
                                                 frame-relative while moment equality is
                                                 Galois-stable. A good slogan for banked facts
```

### R63.1 Duty (1): the renaming chain is exact, and here is its price

```text
   the census fibre containing M  =  { M' : p_r(M') = p_r(M) for all r = 1..q }
                                  =  { M }  ∪  { wormhole partners of M }
   Λ_max = max fibre cardinality           ⟹   max MOUTHS = Λ_max − 1
   n = 16, q = 2, |M| = 4 : classes 1817, Λ_max = 4, max mouths = 3   (the 4 cosets of μ_4)
   n = 16, q = 2, |M| = 8 : classes 12457, Λ_max = 6, max mouths = 5
```

> **`[EXACT]` The chain holds with one off-by-one that must be carried: **`harith ⟹` no
> configuration has more than `2^128 − 1` wormhole mouths**, because `Λ_max` counts the class
> *including* `M`. So the one-sentence form the coordinator flagged as the round's strongest item is:
>
> > *"No configuration of the crystal has more than `2^128` wormhole mouths."*
>
> — accurate to within the off-by-one, which at `2^128` is immaterial in prose and load-bearing in a
> theorem statement.**
>
> **And the price, stated plainly because the item's value depends on it.** The identification
> *"wormhole = PTE pair"* is a **stipulation**: it defines the word by the census's existing relation,
> so the chain is a faithful **translation** of the prize into physicists' vocabulary and **not** a
> derived correspondence with any gravitational object. Mathematical gain: **0.0000 bits.**
> Communication gain: real, and this is the honest way to bank it — *the sentence is the best available
> statement of the prize for a physics audience precisely because it renames rather than claims.*
> Anyone quoting it must not also claim the model contains gravity's wormholes; R55 already established
> what the model's gravity does and does not have.**

### R63.2 Duty (4): the flag is correct, and the replacement is fold-covariance

**The flagged error, measured.** The draft says a wormhole connects configurations *"agreeing on all
shells up to depth `log₂q`"* — the connection living *"in the deep/dark sector"* and being
*"SHELL-PRESERVING, i.e. spacelike"*. The band's actual shell content:

```text
   n = 2^20, q = 4096 : rows at depth l = 0..12, counts 2048, 1024, 512, …, 2, 1, 1
   n = 2^10, q = 32   : rows at depth l = 0..5,  counts 16, 8, 4, 2, 1, 1
   EVERY depth 0..log₂q contains band rows, at every cell
```

> **`[CORRECTED]` The band `{1,…,q}` contains rows at **every** depth from `0` to `log₂q` — indeed
> *most* of its rows are at depth `0` (2048 of 4096 at the prize). So band-agreement is **not**
> agreement "up to a depth", the connection does **not** live in the deep sector, and
> "shell-preserving" is not a property the band has. All three phrases must go. (This is the same
> hazard R41.2 flagged for dimensional language and R57.3 for reciprocity language: a plausible
> geometric phrase attaching to an object that does not have the property.)**

**The replacement, which is exact and is the round's second result.** The fold is `x ↦ x²`, so for the
multiset pushforward `p_r(fold M) = Σ_{x∈M}(x²)^r = p_{2r}(M)`. Hence:

```text
   M, M' agree on rows 1..q   ⟹   fold M, fold M' agree on rows r with 2r ≤ q
                              ⟹   agreement on rows 1..⌊q/2⌋ at level n/2

   verified: 69 PTE pairs over five cells — (16,2), (16,3), (16,4), (32,2), (32,3) —
             every one descends, 0 counterexamples
```

> **`[EXACT]` **A wormhole is a relation between two configurations on the SAME domain — one time
> slice — and the fold carries it covariantly to the next slice with the band width HALVED.** That is
> R38.1/R40.1's band-descent, seen in the wormhole coordinate. **So causality is protected, and the
> correct reason is one-slice-ness plus covariance, not shell-preservation:** the relation never
> relates configurations at different depths because both of its arguments live at the same depth by
> construction, and folding maps wormholes to wormholes rather than across the filtration. No closed
> timelike curve, and the proof is the covariance identity rather than a property of the band.
>
> **What survives of the draft's "same theorem as always" claim:** the *conclusion* survives (no CTCs,
> for free), and its stated *mechanism* is replaced. R62's boost-absence theorem is still the right
> companion — nothing crosses the filtration — but it applies to symmetries, not to the wormhole
> relation, which does not need it.**

### R63.3 ER = EPR is a tautology; its refinement is not

> **`[TRUE AND EMPTY]` The draft says entanglement (identical band moments) and geometric connection
> (membership in the connected saddle) *"are THE SAME RELATION by construction"* and that ER=EPR *"is
> not imported; it is the definition of the census."* Both sentences are correct, and together they
> empty the claim: **if both sides are one definition, their equality carries no information.**
> Physics's ER=EPR is a *conjecture* precisely because entanglement (a property of a state) and
> geometric connection (a property of a bulk) are defined independently and might have disagreed. Here
> they cannot disagree. Same verdict shape as R41.1's finite Cardy condition — *"a theorem that
> classifies nothing"* — and it should be tagged that way rather than as a success.**

> **`[EXACT — the half that is not a tautology]` The **traversable / non-traversable refinement** has
> real content, because groupoid reachability is an **independent** predicate (`BlockReachable`, not
> definable from moment equality): anchored pairs are connected **and** reachable by block moves,
> sporadic pairs are connected and **not** reachable. **So the crystal/gas split is exactly the
> traversable/non-traversable split**, and that is a genuine dichotomy the ER=EPR frame did not supply
> but does organise. This is the item worth keeping from the section.**

### R63.4 "One and all" is an ambiguity and a pun

> **`[SEMANTIC]` (1) The basis argument. `Stabilizer.lean`'s `n` coset-character combs are `n`
> orthogonal joint eigenvectors in dimension `n` — banked, and unaffected. But "a basis is
> simultaneously a collection of individual vectors and the generating set of the entire space" is not
> a resolution of a tension; it is the observation that **the word "the crystal" is used for two
> different things** (one comb; the family). Dissolving an ambiguity of reference proves nothing, and
> the honest fix is two words. Recommendation: reserve *"a comb"* for the vector and *"the crystal
> basis"* for the family.**
>
> **`[PUN]` (2) The cyclicity argument. *"The domain `μ_n` is monogenic — ONE generator's orbit is the
> whole space"* is the definition of a cyclic group, i.e. axiom `A1` restated (R60), and **a generator
> is not the group it generates.** "One thing can be everything" trades on two senses of "one".
> Third pun caught in this queue after R47.1 ("the fundamental representation") and R59's char-2
> polarization item; the pattern is worth a standing note — *a sentence that becomes true only by
> letting a word change referent mid-clause is not a finding.***

The section's remaining item is sound and already banked: **"geometry is gauge, connectivity is
truth"** is R36 in a slogan — the Galois action moves angular positions (so Hamming distances and
positions are frame-relative) while moment equality is Galois-stable — and `[EXACT, not new]` is the
right tag.

### R63.5 What changed

```text
   ADDED  [EXACT, priced] the renaming chain: fibre = PTE class = {M} ∪ its wormhole partners,
                  Λ_max = max class size, MOUTHS = Λ_max − 1 (verified: n = 16, q = 2 gives
                  Λ_max = 4 and 3 mouths, the four cosets of μ_4). So harith ⟹ no configuration
                  has more than 2^128 − 1 mouths. Exact as a TRANSLATION; the vocabulary is
                  STIPULATED, mathematical gain 0.0000, communication gain real
   ADDED  [CORRECTED — the flagged item] the band {1..q} contains rows at EVERY depth 0..log₂q
                  (2048 of 4096 at depth 0 at the prize), so "agreeing on all shells up to depth
                  log₂q", "the deep/dark sector" and "shell-preserving" are all wrong and must go
   ADDED  [EXACT — the replacement] p_r(fold M) = p_{2r}(M), so PTE-agreement on 1..q descends to
                  1..⌊q/2⌋ (69 pairs over five cells, 0 counterexamples): a wormhole relates two
                  configurations on ONE slice and the fold carries it COVARIANTLY with the band
                  width halved. Causality is protected by one-slice-ness plus covariance, and the
                  conclusion (no CTCs) survives with its mechanism replaced
   ADDED  [TRUE AND EMPTY] ER=EPR in-model is a tautology — both sides are one definition — so it
                  must be tagged as R41.1's Cardy condition was, not as a success
   ADDED  [EXACT] but the traversable/non-traversable refinement is real content, because groupoid
                  reachability is independent of moment equality: the crystal/gas split IS the
                  traversable/non-traversable split
   ADDED  [NOTE]  third pun caught in this queue (R47.1, R59.3, R63.4): a sentence that becomes
                  true only by letting a word change referent mid-clause is not a finding
   SEMANTIC       "one and all" via BASIS: an ambiguity of reference, not a paradox — reserve
                  "a comb" for the vector and "the crystal basis" for the family
   PUN            "one and all" via CYCLICITY: the definition of a cyclic group (axiom A1), and a
                  generator is not the group
   [VOCAB]        "replica wormhole = the connected saddle": same bookkeeping, different objects
   [EXACT, not new] "geometry is gauge, connectivity is truth" = R36 in a slogan
```

**The finding, in one sentence.** The section's strongest item survives exactly and its weakest fails
exactly where the flag said it would: the **renaming chain is faithful** — the census fibre *is* the
bundle of a configuration's wormhole partners, `Λ_max` *is* maximal wormhole connectivity, and
`harith` *is* the statement that no configuration has more than `2^128 − 1` mouths, which is the best
one-sentence rendering of the prize for a physics audience **precisely because it renames rather than
claims** (stipulated vocabulary, zero mathematical gain); while the causality paragraph's premise is
false — **the band `{1..q}` has rows at every depth `0..log₂q`, most of them at depth `0`**, so
"agreeing up to depth `log₂q`", "the deep/dark sector" and "shell-preserving" all go — and its
conclusion survives on a different and exact mechanism: `p_r(fold M) = p_{2r}(M)`, so a wormhole is a
relation on **one** time slice that the fold carries **covariantly** to the next with the band width
halved (69 pairs checked, none failing), which forbids closed timelike curves without needing any
shell-preservation at all; ER=EPR meanwhile is a **tautology** in-model since both of its sides are the
same definition — its traversable/non-traversable refinement is the part with content, being exactly
the crystal/gas split — and the "one and all" resolution is an ambiguity of reference plus a pun on
"one", the third pun this queue has had to catch.


---

## R64 (task #110) — the nine arguments stress-tested: argument 1's claim form has a FALSE QUANTIFIER (uniqueness is per-instance; the family has two parameters) and invites a slide between two different uniquenesses; argument 7 should be WITHDRAWN; and after this queue the token claim's empirical support audits to zero bits in every row it cites (2026-07-30)

*Adjudication of DEEP's "Nine arguments that the crystal represents our universe", with argument 1's
conditional-uniqueness claim form as the priority stress-test. Arithmetic in
`experiments/r64_nine_arguments.py`; the rest is adjudication against results this queue landed.*

### R64.0 Verdicts

```text
  argument                     draft grade   R64 verdict
  ---------------------------  ------------  --------------------------------------------
  1. no-alternative            A             CLAIM FORM CORRECTED, twice. (i) FALSE
                                             QUANTIFIER: SvN fixes the representation given
                                             the group and central character, so uniqueness
                                             is PER-INSTANCE; crystals at different n are
                                             not even of the same dimension, and R60's two
                                             free integers make the family
                                             two-parametric. "isomorphic to THIS ONE" → "to
                                             a UNIQUE one once its two integers are fixed".
                                             (ii) TWO UNIQUENESSES must not be conflated:
                                             SvN's (representation — a theorem) vs harith's
                                             (vacuum — open, and provably needing an
                                             archimedean input). Grade A → A-conditional,
                                             and the load-bearing step (P2 ⟹ proximity
                                             gaps) is the one R47.2 ruled not-mathematics
  2. persistence / EC          A−            PREMISE TOO STRONG: "only crystal states
                                             outlive the cascade" is vacuous as written —
                                             ALL 65535 nonempty states at n = 16 survive
                                             every fold (reduced); exactly 1 survives all
                                             folds LOSSLESSLY. Insert "losslessly" and the
                                             premise is banked (R35's stationary sector)
  3. empirical adequacy        C+            INFERENCE INVALID: the premise is about
                                             measurement RECORDS, the conclusion about the
                                             WORLD, and finite records of continuous systems
                                             are the normal case. What survives is Occam
                                             plus a pathology count — and the count needs
                                             R49's labels (NOT STATABLE / NOT APPLICABLE,
                                             not "solved"). Grade C+ → C
  4. out-of-sample engineering B             DOWNGRADE: R39.3 established the deployment
                                             convergence is NOT an independent sample (T is
                                             a 2-power by design). Circle-STARK is the
                                             genuine out-of-sample hit, but one
                                             unpre-registered hit is worth few bits.
                                             B → B−; the future value is the standing
                                             prediction (registry C1), not the record
  5. reflexive adequacy        C+            STANDS with R47.4's correction: the loop closes
                                             on the machine's SOUNDNESS, not on the
                                             mathematics (the prize is decidable). "You
                                             cannot run GR on GR" is a fair line
  6. risk concentration        C             STANDS and STRENGTHENED: R60 closed G9's
                                             inconsistency branch and audited its
                                             circular-import branch; PREDICTIONS.md now
                                             carries G1–G9 explicitly. But see argument 9
  7. physics-selects-our-      B/A           WITHDRAW. Its named weakest premise is EXACT
     axioms                                  SATURATION — i.e. C2 — which R54.1 priced at
                                             ZERO BITS (fit or tautology) and R60.3 demoted
                                             from axiom to instance selection; and S = A
                                             with 4G ≡ 1 is a units convention (R55.4). The
                                             argument reads a convention and a definition as
                                             physical input
  8. direction of history      C−            STANDS as honestly graded. One internal datum
                                             added: R43 SETTLED the continuum question
                                             in-model (the completion adds no Fourier mode)
                                             — real, and internal, so not evidence about the
                                             world
  9. token/type honesty        required      REQUIRED, and now much sharper: every empirical
                                             row the TOKEN claim cites has been audited to
                                             zero by this queue — flatness 0 bits (R54.1),
                                             holography a units convention (R55.4/arg 7),
                                             deployment not independent (R39.3). Clause 9
                                             must say so
```

### R64.1 The priority stress-test: argument 1's claim form

The claim: *"ANY representation of a P1–P3 universe factors through chain crystals — and by SvN
uniqueness + the chain classification, all such factorizations are THE SAME ONE up to unique
isomorphism … every faithful finite self-verifying representation is provably isomorphic to this
one."*

**(i) The quantifier is false as written.**

```text
   SvN gives: for the finite Heisenberg group H_n with a given central character there is
              exactly ONE irrep, of dimension n, unique up to unique isomorphism
   across n : the n = 8, 16, 32, 2^20 irreps have dimensions 8, 16, 32, 2^20 — not
              isomorphic, not even of the same dimension
   and the band adds a second parameter: (v, log₂q) determines n, q, D, B, log₂p = 2^{v−lq}
              (20,12) → the prize;  (20,11), (10,4), (405,396) → other admissible instances
```

> **`[CORRECTION]` **Uniqueness is WITHIN an instance.** SvN fixes the representation *once the group —
> hence `n` — and the central character are fixed*; it says nothing about which `n`, and R60 established
> that **two free integers** `(v, log₂q)` generate the family. So the honest claim form is:
>
> > *every faithful finite self-verifying representation is isomorphic to a crystal, and to a **unique**
> > one once its two integers are fixed*
>
> — a **two-parameter family**, not a single object. "THIS ONE" is false, and the fix costs the argument
> nothing it should have had: a conditional uniqueness theorem with two parameters is still a strong
> claim form, and it is the one the mathematics supports.**

**(ii) The word "uniqueness" invites a slide between two different statements.**

> **`[CORRECTION]` Two uniquenesses live in this corpus and only one is a theorem:
>
> ```text
>    SvN's    : the REPRESENTATION is unique (given the group and central character)   THEOREM
>    harith's : the VACUUM inside it is unique at the working characteristic           OPEN,
>               and provably requires an archimedean input or an exact evaluation      (R44/R60.5)
> ```
>
> Argument 1 owns the first and not the second. R47.5 flagged the slide once; because the argument is
> the program's strongest and will be quoted, **the disclaimer must live inside its statement**, not in
> a companion round.**

**(iii) The load-bearing step is the one already ruled not-mathematics — and the argument says so.**
Its self-diagnosis (*"WEAKEST PREMISE: P2's formalization (verification ⟹ proximity gaps
specifically)"*) is correct, and R47.2 is the authority: the invoice's chain half is a theorem **for
cyclic `G`**, while *"any world that computes its own evolution efficiently and describes itself
finitely is forced through chain-condition crystals"* quantifies over worlds and is not mathematics as
stated.

> **`[GRADE]` So the grade **A — theorem-conditional** is right only if "theorem-conditional" is read
> strictly: *conditional on a premise that is not itself a theorem.* Recommended relabel:
> **A-conditional, with the conditional named** — the chain of theorems is real (finite dual pair ⟹
> Weyl ⟹ SvN; FFT ⟹ chain ⟺ prime power, R43/R47.2) and the bridge from "verification is possible" to
> "verification via proximity gaps" is an argument. Stated that way the argument is honest and still
> the strongest of the nine.**

### R64.2 Argument 2: the premise is vacuous without one word

```text
   n = 16 : nonempty states                                  65535
            surviving ONE fold (nonzero pushforward)          65535     — all of them
            surviving ALL 4 folds LOSSLESSLY                      1     — μ_n itself
```

> **`[CORRECTION]` *"Only crystal states outlive the cascade"* is **vacuous as written**: the
> pushforward of a nonempty multiset is nonempty, so **every** state survives **every** fold, reduced.
> What is rare — exactly one state at `n = 16` — is surviving **losslessly**. Insert the word and the
> premise is banked (R35's stationary sector; `crystal_eq_stationary`), and the argument works. Without
> it, nothing is excluded and post-selection on survival selects nothing. The named weakest premise
> (importing dissipativity from decoherence) is correctly identified and unaffected.**

### R64.3 Argument 7 should be withdrawn, not downgraded

*"The model does not postulate the holographic bound — it IS the bound saturated (`S = A`, `4G ≡ 1`) at
the zero-slack point (the Schwarzschild identity as criticality). If one takes holography as
established physics, the model's axioms are what holography forces at exact saturation. WEAKEST
PREMISE: exact (not approximate) saturation."*

> **`[WITHDRAW]` The named weakest premise **is `C2`**, and this queue disposed of it twice: R54.1
> priced the zero-slack tuning at **zero bits under either reading** (a fit if `q` is free, a tautology
> if `q := n/log₂p`, and those exhaust the options), and R60.3 demoted `C2` from axiom to *instance
> selection*, noting the draft used it simultaneously as a constraint and as the definition that counts
> free data. Meanwhile `S = A` with `4G ≡ 1` is a **units convention** (R55.4), not a saturated bound —
> the model has no independent `G` to saturate against.
>
> So the argument's structure is: take a convention (`S = A`), add a definition-or-fit (the tuning),
> and read the pair as physics selecting our axioms. **That is not a weak argument; it is an argument
> whose entire content was audited to zero earlier in this same queue.** Withdrawing it is cheaper than
> defending it, and withdrawal costs the set nothing — arguments 1, 2, 4 and 6 carry whatever weight
> the set has.**

### R64.4 The other five, briefly

* **3 (empirical adequacy) — the inference is invalid.** The premise is about *measurement records*
  ("every dataset ever collected is a finite string"); the conclusion is about *the world*. Finite
  records of continuous systems are the normal case in physics, so "records are finite ⟹ the represented
  thing is finite" does not follow. What survives is **Occam plus a pathology count**, which is
  methodological — grade `C`, not `C+`. And the count must carry R49's labels: the measurement problem
  is **NOT STATABLE** in the model and the Born rule **NOT APPLICABLE**, which is *not* the same as
  lacking pathologies as an advantage. R49 moved three rows out of the flattering category for exactly
  this reason and the argument must not move them back.
* **4 (out-of-sample) — downgrade to `B−`.** R39.3: the AIR/deployment instance *"is the same species
  BECAUSE `T` is a 2-power by design, so convergence is not independent evidence"*, and R49 recorded
  that this strengthens the observation while weakening its evidential value. Circle-STARK (M31's
  order-`2^31` circle group) is the one genuine out-of-sample hit; a single hit without
  pre-registration is worth few bits. **The forward value is registry entry `C1`** — every future
  deployment is a fresh trial — not the existing record.
* **5 (reflexive adequacy) — stands, with R47.4's correction attached.** The loop closes on the
  machine's **soundness** (Gödel II's one sentence), not on the mathematics, because the prize is
  decidable (R39.5). "You cannot run GR on GR" is a fair rhetorical point at grade `C+`.
* **6 (risk concentration) — stands and is strengthened.** R60 closed `G9`'s inconsistency branch and
  audited its circular-import branch clean (three conditionality labels, no circularity); the registry
  now carries `G1–G9` with cost-to-run ordering. The `#105` note that *"our existence half is DONE and
  machine-checked; we owe only uniqueness"* is confirmed and sharpened by R60.7: the existence/uniqueness
  mirror is **asymmetric**, existence being settled by exhibition and uniqueness provably requiring an
  analytic ingredient.
* **8 (direction of history) — stands as graded `C−`.** One internal datum to add: R43 **settled** the
  continuum question inside the model (`dual(ℤ₂) = ⋃ dual(μ_{2^k})`, so the completion adds no Fourier
  mode). That is a real result and it is *internal*, so it supports the model's self-consistency and is
  not evidence about the world — exactly the distinction the grade already encodes.

### R64.5 Argument 9 is where the queue's net effect lands

> **`[REQUIRED, and now much sharper]` Clause 9 says the TOKEN claim *"rests on the empirical rows
> (flatness, holography, deployment)"*. **Every one of those rows has been audited to zero by this
> queue:**
>
> ```text
>    flatness    : 0 bits under either reading of q, and the readings exhaust them   (R54.1)
>    holography  : S = A with 4G ≡ 1 is a units convention, not a saturated bound    (R55.4)
>    deployment  : not an independent sample (T is a 2-power by design)              (R39.3)
> ```
>
> **So the honest form of clause 9 is stronger than the draft's:** the TYPE claim survives with a
> corrected claim form (a two-parameter family, unique per instance, conditional on a premise that is
> an argument), and **the TOKEN claim currently has no empirical support that survives pricing** — not
> weak support, *audited-to-zero* support. That is not a retreat from the draft's position, which
> already says the token claim *"still lacks the dynamical bridge"*; it is the same position with the
> numbers filled in, and it is the sentence a referee would otherwise supply.
>
> **The net of this queue on the nine arguments, in one line:** the type theorem got sharper and the
> token case got emptier, which is the direction an honest audit runs.**

### R64.6 What changed

```text
   ADDED  [CORRECTION] argument 1's quantifier: SvN's uniqueness is PER-INSTANCE (irreps at
                  different n differ in dimension), and R60's two free integers make the family
                  two-parametric — "isomorphic to THIS ONE" → "to a UNIQUE one once its two
                  integers are fixed"
   ADDED  [CORRECTION] argument 1 invites a slide between SvN's uniqueness (representation, a
                  theorem) and harith's (vacuum, open and provably needing an archimedean input);
                  the disclaimer must live inside the argument's statement, since it will be quoted
   ADDED  [GRADE]  argument 1 is A-CONDITIONAL WITH THE CONDITIONAL NAMED: the theorem chain is
                  real, the bridge "verification is possible ⟹ verification via proximity gaps" is
                  an argument (R47.2)
   ADDED  [CORRECTION] argument 2's premise is VACUOUS without "losslessly": all 65535 nonempty
                  states at n = 16 survive every fold; exactly 1 survives all folds losslessly
   ADDED  WITHDRAW argument 7 entirely: its named weakest premise IS C2, priced at zero bits
                  (R54.1) and demoted from axiom to instance selection (R60.3), and S = A with
                  4G ≡ 1 is a units convention (R55.4). It reads a convention plus a definition as
                  physical input
   ADDED  [DOWNGRADE] argument 3 C+ → C (the inference from finite RECORDS to a finite WORLD is
                  invalid; and the pathology count must carry R49's NOT-STATABLE / NOT-APPLICABLE
                  labels); argument 4 B → B− (R39.3: deployment convergence is not an independent
                  sample; the forward value is registry C1)
   ADDED  [SHARPENED] clause 9: every empirical row the TOKEN claim cites audits to zero —
                  flatness (R54.1), holography (R55.4), deployment (R39.3). The type theorem got
                  sharper and the token case got emptier
   STANDS          arguments 5 (with R47.4's soundness correction), 6 (strengthened by R60's G9
                  work and R60.7's asymmetry), 8 (with R43's internal continuum settlement noted
                  as internal)
```

**The finding, in one sentence.** The set's strongest argument survives its stress-test but not its
wording: **argument 1's uniqueness is per-instance, not absolute** — Stone–von Neumann fixes the
representation only once the group and central character are fixed, irreps at different `n` are not even
of the same dimension, and R60 showed two free integers generate the family, so "every faithful finite
self-verifying representation is isomorphic to *this one*" must become "…to a *unique* one once its two
integers are fixed" — and the word "uniqueness" must be fenced against the slide into `harith`'s
*different* uniqueness (representation: a theorem; vacuum: open and provably needing an archimedean
input); argument 2's premise is **vacuous without the word "losslessly"** (all 65535 nonempty states at
`n = 16` survive every fold; exactly one survives all of them losslessly); argument 7 should be
**withdrawn** rather than graded, because its named weakest premise is precisely `C2`, which this queue
priced at zero bits and demoted from axiom to instance selection, resting on a units convention
(`S = A`, `4G ≡ 1`) read as a saturated physical bound; arguments 3 and 4 come down a grade each (a
finite *record* does not imply a finite *world*; deployment convergence is not an independent sample);
and the net effect lands on clause 9, which must now say something sharper than it does — **the TYPE
claim is stronger than advertised in form and the TOKEN claim has no empirical row left that survives
pricing**, flatness, holography and deployment having each been audited to zero earlier in this same
queue.


---

## R65 (task #111) — the critical-dimension question answered by a residue: the crystal owns Milgram's theorem and is STRUCTURALLY EXCLUDED from its anomaly-cancelling class, because `σ = k mod 8` and our domain has rank 1 while `σ ≡ 0` needs rank `≡ 0 mod 8` — so "the crystal owns the mechanism behind `D = 10`" is kinship, not possession (2026-07-30)

*Adjudication of DEEP's "The critical-dimension question", with the user's type-level steer adopted
("our crystal" = the `(G,R,H)` type). Inputs: R55's `σ = 1` (two routes, eight `n`), R58.3's `ℤ/8` of
finite quadratic forms and its odd-residue table, R41.2's "one circle, twenty scales", R43.3's
antichain, R54.1/R60.3 on `C2`, R64's withdrawal of argument 7. Arithmetic in
`experiments/r65_critical_dimension.py`.*

### R65.0 Verdicts

```text
  draft claim                        tag          verdict
  ---------------------------------  -----------  ----------------------------------------
  (iii) THE MOD-8 UNITY: "the        KINSHIP,     THE ROUND'S FINDING. Both mod-8 facts ARE
   crystal owns the mod-8 anomaly    NOT          instances of Milgram's formula — same
   arithmetic OF WHICH D = 10 is a   POSSESSION   theorem — but applied to DIFFERENT forms,
   solution"                                      and the evaluations DISAGREE: ours is
                                                  σ = 1, the anomaly needs σ ≡ 0 mod 8. So
                                                  the crystal owns the theorem and sits at
                                                  the wrong residue
  → and the exclusion is STRUCTURAL   [EXACT]      σ = k mod 8 for the rank-k form (verified
                                                  k = 1..9, 16 at three n), so σ ≡ 0 iff
                                                  rank ≡ 0 mod 8 — the E8/Leech condition.
                                                  OUR DOMAIN HAS RANK 1 (R41.2: one circle,
                                                  not a product), and σ is ODD at every
                                                  (n, a) tested (8 levels × 16 values). No
                                                  member of the crystal's own family can
                                                  reach σ ≡ 0
  (i) "C1/admissibility forces the   CORRECTED    "crystals exist iff the chain condition
   2-power chain (existence          twice        holds" is FALSE — R43.3's antichains
   anomaly)"                                      exhibit crystals at m = 12, 24, 36, 60,
                                                  72, 210 with 2–3 incomparable species. The
                                                  chain buys UNIQUENESS of d0, not
                                                  existence. And "anomaly" is the wrong word
                                                  for an existence condition
  (ii) "C2 is the model's critical   KILLED       C2 is not a consistency condition: it is a
   dimension equation, same FORM as               definition or a free choice (R54.1's
   c_total = 0"                                   dichotomy) and was demoted from axiom to
                                                  instance selection (R60.3); R64 withdrew
                                                  argument 7 for the same reason. c_total = 0
                                                  is DERIVED from a central-charge
                                                  computation; C2 is derived from nothing.
                                                  Same algebraic shape, no shared status
  the code-CFT functorial upgrade    NOT          the dictionary's domain does not contain
   (Dymarsky–Shapere)                AVAILABLE    our object: Construction A wants a
                                                  DOUBLY-EVEN self-dual BINARY code, and
                                                  "even" is a condition on weights mod 4.
                                                  Our code is over F_p with p ~ 2^256, and
                                                  its self-duality is MacWilliams-invariance
                                                  of the enumerator (R46.2), not
                                                  lattice-theoretic unimodularity
  "strongest at the SAME validation  FAILS        by the σ finding: the two theories use the
   rung via the same mod-8                        SAME theorem at DISJOINT points of it
   mathematics"                                   (σ = 1 vs σ ≡ 0). Not the same rung
  the division-of-labour / dressing  LOAD         the architecture survives as a proposal and
   architecture                      LOCATED      its load is now precisely located: the
                                                  dressing must supply FERMIONS (R50.1), and
                                                  registry G7 is exactly its falsifier
```

### R65.1 The finding: same theorem, disjoint residue

**Our form's signature is odd at every level.** Extending R58.3's table over `n = 2^3..2^10` and
`a = 1, 3, …, 31`:

```text
   n = 2^v, v odd  : σ ∈ {1, 7}          (σ depends on a mod 4)
   n = 2^v, v even : σ ∈ {1, 3, 5, 7}    (σ depends on a mod 8)
   any EVEN σ anywhere in the one-generator family:  NO — 128 cells, all odd
   ours (a = 1)   : σ = 1                (R55, two independent routes, eight n)
```

**And what `σ ≡ 0 mod 8` actually requires is RANK.** For the direct sum of `k` copies the Gauss sum is
`(√n·ζ₈)^k`, so:

```text
   k  :  1  2  3  4  5  6  7  8  9  16
   σ  :  1  2  3  4  5  6  7  0  1   0        at n = 8, 16, 32 identically
   ⟹  σ ≡ 0 mod 8  ⟺  rank k ≡ 0 mod 8   — the E8 (8) / Leech (24) condition,
      and exactly the string anomaly's transverse D − 2 ∈ {8, 24}
```

> **`[EXACT — the finding]` Both mod-8 facts are the **same theorem** (Milgram's signature formula),
> applied to **different quadratic forms**, and **the two evaluations disagree**: the crystal's form
> `q(j) = j²/(2n)` has `σ = 1`, while anomaly cancellation — even unimodular lattices, doubly-even
> self-dual binary codes of length `≡ 0 mod 8`, `c ≡ 0 mod 8` — requires `σ ≡ 0`. So:
>
> **the crystal owns the theorem and is structurally excluded from its anomaly-cancelling residue
> class.**
>
> **And the exclusion is not an accident of the prize instance — it is rank.** `σ = k mod 8`, so
> `σ ≡ 0` needs rank `≡ 0 mod 8`, and **our domain has rank 1**: R41.2 proved the tower is a **flag in
> a single cyclic group** — *"ONE circle with `2^20` points, not a product of 20 circles"* — because the
> fold is a non-split extension at every shell. **So the same fact that killed SYZ (one circle, not a
> torus fibration) excludes the crystal from the string anomaly class.** One circle where the
> anomaly-cancelling class needs eight.
>
> Consequently the draft's headline — *"the crystal does not have 10 dimensions; it owns the mod-8
> anomaly arithmetic OF WHICH `D = 10` is a solution"* — must be halved. **True: the crystal owns the
> arithmetic. False: that `D = 10` is a solution of *its* instance of it.** The honest form is
> **kinship, not possession**: the same classified invariant, evaluated at two provably disjoint
> points.**

### R65.2 The other two "banked instances" do not survive

**(i) The "existence anomaly" is neither.** *"C1/admissibility forces the 2-power chain (existence
anomaly: crystals exist iff the chain condition holds)."*

```text
    m     q    minimal admissible scales        verdict
   16     2    {4}                              chain — unique
   12     2    {3, 4}                           ANTICHAIN — 2 species
   36     4    {6, 9}                           ANTICHAIN — 2 species
   60     3    {4, 5, 6}                        ANTICHAIN — 3 species
  210     6    {7, 10, 15}                      ANTICHAIN — 3 species
```

> **`[CORRECTED twice]` Crystals **exist off the chain** — R43.3 exhibited them, and R50.4 *used* the
> `m = 12` case (its scale `3` is why baryon-sized singlets need a place at 3). What the chain condition
> buys is that `d0` is a **number** rather than an antichain, i.e. **uniqueness** of the minimal scale.
> And "anomaly" is the wrong word for an existence-or-uniqueness condition on a combinatorial object:
> an anomaly is an obstruction to the consistency of a quantum theory. Both words in "existence
> anomaly" are wrong.**

**(ii) `C2` is not a critical-dimension equation.**

> **`[KILL]` `c_total = 0` is **derived** from a central-charge computation — that is what makes it a
> consistency condition and what makes `D` forced. `C2` is derived from nothing: R54.1 showed it is a
> **fit** if `q` is free (admissibility never relates `q` to `log₂p`) or a **tautology** if
> `q := n/log₂p`, with the two readings exhausting the options; R60.3 demoted it from axiom to
> **instance selection**, noting the draft used it simultaneously as a constraint and as the definition
> that counts free data; and R64 **withdrew argument 7** for precisely this reason. Same algebraic shape
> (an equation pinning a ratio), no shared status — and a shape match is what R58 already priced at
> `[VOCAB]` for the `d0`/`u`-invariant pair.**

### R65.3 The functorial upgrade is not available, and the division of labour's load is located

**The precise open object the draft posed** was whether the crystal's `ζ₈`/Milgram anomaly maps to the
worldsheet central charge mod 8 under the code-CFT dictionary (even self-dual codes ↔ even unimodular
lattices ↔ chiral CFTs with `c ≡ 0 mod 8`).

> **`[NOT AVAILABLE]` The dictionary's domain does not contain our object. Construction A takes a
> **doubly-even self-dual BINARY** code and returns an even unimodular lattice, and "even" is a
> condition on weights **mod 4** — available only over a small alphabet. Our code is over `F_p` with
> `p ≡ 1 mod 2^20`, `p ~ 2^256`: an alphabet of size `2^256`, weights with no mod-4 condition to
> satisfy, and a self-duality that is **MacWilliams-invariance of the weight enumerator** (R46.2's
> `weightEnum_dual_eq_self`), not lattice-theoretic unimodularity. So there is no functor to apply, and
> the upgrade from "arithmetic kinship" to "a functorial statement" is **blocked at the domain of the
> functor**, before any question about its value. R65.1's residue finding is independent of this and is
> the stronger negative anyway: even if a functor existed, it would carry `σ = 1` to `c ≡ 1`, not to
> `c ≡ 0`.**

**And the "same validation rung" claim fails on the same finding.** The draft: *"the theories are
strongest at the SAME validation rung (anomaly-forcing, rung i) via the same mod-8 mathematics."*

> **`[FAILS]` They use the same **theorem** at **disjoint points** of it. String theory's strength at
> that rung is that its anomaly *cancels* — `σ ≡ 0` is achieved; the crystal's form provably cannot
> achieve it. Sharing a theorem while sitting at incompatible values of its invariant is not sharing a
> rung. (The draft's own caution about the p-adic-strings false friend was right and R56 confirmed it;
> this is a second, independent reason the takeover dictionary does not close.)**

**What survives, with its load located.** The division-of-labour architecture — the crystal type fixes
the verifiable skeleton (kinematics, conservation laws, the form restriction), a continuum theory
dresses it at the archimedean end — survives **as a proposal**, and this queue has made its debt
precise:

> **`[LOAD LOCATED]` The dressing must supply **fermions**. R50.1 proved this model has no fermionic
> sector at three levels (non-negative amplitudes; the governing sum's odd part identically zero;
> composites are exact bosons), so every fermion in physics is the dressing's job — and registry entry
> **`G7`** is exactly that debt's falsifier (*a proof that fermion statistics cannot be emergent from
> THIS bosonic substrate*, with the honest note that emergent fermions from bosonic lattices are known
> possible in general). **So the architecture's viability now reduces to one named, already-registered
> falsifier**, which is the most useful thing R65 can say about it.**

### R65.4 What changed

```text
   ADDED  [EXACT — the finding] the crystal owns Milgram's theorem and is STRUCTURALLY EXCLUDED
                  from its anomaly-cancelling class: σ = 1 for our form (R55) versus σ ≡ 0 mod 8
                  for even unimodular lattices / doubly-even self-dual binary codes / c ≡ 0. Same
                  theorem, disjoint evaluations — KINSHIP, NOT POSSESSION
   ADDED  [EXACT] σ = k mod 8 for the rank-k form (verified k = 1..9, 16 at n = 8, 16, 32), so
                  σ ≡ 0 ⟺ rank ≡ 0 mod 8 = the E8/Leech condition = the string anomaly's
                  transverse D − 2 ∈ {8, 24}; and OUR DOMAIN HAS RANK 1 (R41.2: one circle, not a
                  product, because the fold is non-split at every shell). The same fact that
                  killed SYZ excludes the crystal from the string anomaly class
   ADDED  MEASURED σ is ODD at every (n, a) over 8 levels × 16 values — no member of the
                  one-generator family can reach σ ≡ 0
   CORRECTED      "crystals exist iff the chain condition holds" → FALSE (R43.3's antichains at
                  m = 12, 24, 36, 60, 72, 210, with 2–3 species; R50.4 used the m = 12 case). The
                  chain buys UNIQUENESS of d0, not existence — and "anomaly" is the wrong word for
                  an existence condition
   KILLED         "C2 is the model's critical-dimension equation": c_total = 0 is DERIVED from a
                  central-charge computation, C2 from nothing (R54.1's fit-or-tautology, R60.3's
                  demotion, R64's withdrawal of argument 7). Same shape, no shared status
   NOT AVAILABLE  the code-CFT functorial upgrade: Construction A needs a DOUBLY-EVEN self-dual
                  BINARY code (weights mod 4); our code is over F_p with p ~ 2^256 and its
                  self-duality is MacWilliams-invariance, not unimodularity. Blocked at the
                  functor's domain, and moot given the residue finding
   FAILS          "strongest at the same validation rung via the same mod-8 mathematics" — same
                  theorem, disjoint points of it
   LOAD LOCATED   the dressing architecture survives as a proposal and its debt is exactly one
                  registered falsifier: the dressing must supply FERMIONS (R50.1), and G7 is its
                  killer
```

**The finding, in one sentence.** The critical-dimension question resolves on a residue: **both mod-8
facts are Milgram's one theorem, and the crystal's evaluation of it disagrees with the string's** —
our form `q(j) = j²/(2n)` has `σ = 1` (established twice, at eight levels) while anomaly cancellation
requires `σ ≡ 0 mod 8`, and the disagreement is **structural rather than incidental**, because
`σ = k mod 8` for the rank-`k` form (verified `k = 1..9, 16`), so `σ ≡ 0` is exactly the `E8`/Leech
condition rank `≡ 0 mod 8` while **our domain has rank 1** — R41.2's "one circle with `2^20` points,
not a product of 20 circles", the very fact that killed SYZ, now excluding the crystal from the
anomaly-cancelling class; so *"the crystal owns the mod-8 arithmetic of which `D = 10` is a solution"*
must be halved into a true half (it owns the arithmetic) and a false half (`D = 10` is not a solution of
*its* instance), leaving **kinship, not possession**; the draft's other two "banked instances" do not
survive at all — crystals demonstrably **exist off the chain** (R43.3's antichains, one of which R50.4
already used), so the chain condition buys *uniqueness* of `d0` rather than existence and "anomaly" is
the wrong word for either, and `C2` is not a consistency condition since `c_total = 0` is derived from a
central-charge computation while `C2` is derived from nothing; the functorial upgrade is blocked at the
functor's **domain** (Construction A wants a doubly-even self-dual *binary* code and ours is over an
alphabet of size `2^256`); and what survives is the division-of-labour proposal with its debt finally
located at one registered falsifier — **the dressing must supply the fermions this substrate provably
lacks, which is exactly `G7`.**


---

## R66 (task #115) — the A0 hinge audited: the entropy argument does NOT discriminate A0 (the Jaynes rival defeats its premise, which is a false dichotomy), but the audit GAINS an exact identification that makes the argument unnecessary — the band IS the coarse-graining, so the model is a Jaynes instance with a forced macro-variable set; A0's real hinge is that forcing, and it has zero elementary evidence (2026-07-30)

*Audit of DEEP's "A0 — the one assumption that holds it all together", with the coordinator's hardest
test as the round's centre: does the existence of thermodynamics discriminate A0, or is the argument a
reframing? Arithmetic in `experiments/r66_a0_audit.py`. Inputs: R13/R35.8's Frenkel criterion, R48.3's
scope fence, R55.4's units, R59's conservation catalog, R60's axiom count, R64's token audit.*

### R66.0 Verdicts

```text
  item                              tag          verdict
  --------------------------------  -----------  ----------------------------------------
  the entropy-existence argument    DOES NOT     the premise is a FALSE DICHOTOMY. It
   ("if law enforced constraints    DISCRIMINATE contrasts "law enforces constraints at ALL
   at ALL orders … NO ENTROPY")                  orders" with "law is band-limited" and
                                                 omits the actual rival: Hamiltonian/
                                                 unitary dynamics enforces NO constraints
                                                 on the instantaneous state and determines
                                                 the trajectory completely, and
                                                 thermodynamics exists under it. So
                                                 "entropy exists" is compatible with zero,
                                                 finite and full bandwidth
  → and the audit's GAIN             [EXACT]      the band IS a choice of macro-variables:
                                                 the syndrome map is the coarse-graining,
                                                 a fibre IS a macrostate, log₂|fibre| IS
                                                 its Boltzmann entropy, Λ_max IS the
                                                 largest multiplicity (verified: 1820
                                                 configurations → 1817 macrostates, max 4,
                                                 mean 0.0044 bits at n = 16, q = 2). So the
                                                 model is a JAYNES INSTANCE with a
                                                 distinguished macro set — and the entropy
                                                 argument becomes unnecessary rather than
                                                 wrong-headed
  A0's second sentence ("law does   CONTRADICTS   R60's minimal axiom set contains BOTH a
   not evolve states; it verifies   THE AXIOMS    band (A5, verification) AND a dynamics
   them")                                        (A4's residue: reduce by an isotropic ℤ/2).
                                                 A0 describes A5 and denies A4. It is not
                                                 "the one assumption" — it is the hinge of
                                                 the verification half only
  the Frenkel/A<1 face              DIRECTION     small q ⟹ A ≥ 1 ⟹ the gas exists: the
                                    RIGHT,        draft's direction is correct. Sharpened:
                                    SHARPENED,    the threshold is q ≤ log₂Ω(n,t)/log₂p, so
                                    CONDITIONAL   the line depends on t and p too. And the
                                                 inference to "the world's law-bandwidth"
                                                 needs the token claim R64 audited to zero
  discriminator (1) BANDWIDTH        GENUINE      the best of the three, and a real negative
   (no arbitrarily high-order                     prediction: a clean gap between the low
   conservation laws)                             conservation set and the free sector.
                                                 Belongs in PREDICTIONS
  discriminator (2) QUANTIZED        WEAK         everything quantum is already quantized;
   ENFORCEMENT                                    it separates A0 from classical continuum
                                                 rivals only
  discriminator (3) PROJECTION       CIRCULAR     it restates the model's definition (R48.3:
   SIGNATURE                                      "the fold is the only dynamics" is CHOSEN,
                                                 and "the measurement problem is solved" was
                                                 ruled not defensible), and the empirical
                                                 situation runs against it — the world's
                                                 evolution is unitary between measurements
  the code-rate / ¼ contact          DEAD ON      the model's rate is ½ and its entropy-area
                                    ARRIVAL      coefficient is exactly 1 (4G ≡ 1 absorbs
                                                 the ¼, R55.4), so there is no ¼ in the
                                                 model to match and ½ ≠ ¼. Dies without
                                                 needing the firewall
  A0's honest evidential status      ZERO         no elementary evidence; one genuine
                                    ELEMENTARY   negative discriminator; one exact internal
                                    EVIDENCE     identification that removes the need for
                                                 the entropy argument
```

### R66.1 The hardest test, faced: the entropy argument does not discriminate

The argument: *"If law enforced constraints at ALL orders, every degree of freedom would be pinned: no
free sector, no microstate multiplicity, NO ENTROPY. The existence of thermodynamics … is therefore
direct evidence that law has FINITE bandwidth."*

**The rival, stated at full strength.** On the Gibbs/Jaynes account, entropy is a property of the
*description*: it counts the microstates compatible with the macro-variables one has chosen to track.
The microscopic law can determine everything — classical Hamiltonian mechanics does exactly this
(Liouville flow, complete determination from initial data; quantum unitary evolution likewise) — and
thermodynamics exists anyway, because we specify macrostates rather than microstates.

> **`[DOES NOT DISCRIMINATE]` **The argument's premise is a false dichotomy.** It contrasts two options
> — law enforces constraints at *all* orders, or law is *band-limited* — and omits the actual rival,
> which is that **law enforces no constraints on the instantaneous state at all**: Hamiltonian mechanics
> constrains the *trajectory*, not the state, and its phase space is unconstrained. Two senses of
> "constrained" are being merged:
>
> ```text
>    (a) constrained by LAW        : the state must satisfy an equation (a constraint surface)
>    (b) determined by INITIAL DATA: the state is fixed once you know enough
> ```
>
> A0's inference needs sense (a) — "all orders enforced ⟹ no multiplicity" — but the theory it is
> arguing against has **no** sense-(a) constraints and total sense-(b) determination, and it has entropy.
> **So "entropy exists" is compatible with zero bandwidth, finite bandwidth and full bandwidth alike, and
> is not evidence for any of them.** The argument is a **reframing**: it re-describes coarse-graining in
> the model's vocabulary, where bandwidth happens to be the coarse-graining parameter.
>
> This is the answer the coordinator asked for, and it is negative: **thermodynamics' existence does not
> discriminate A0.** The claim *"the second law is the observation that law is band-limited"* must be
> withdrawn as evidence. (It survives as a *slogan for the identification* of §R66.2, which is a
> different and defensible role.)**

### R66.2 What the audit gains instead: the band IS the coarse-graining

Computing the syndrome map's fibres at `n = 16`, `q = 2`:

```text
   |M| = 2 : 120 configurations → 120 macrostates, max multiplicity 1, mean log₂|fibre| = 0.0000
   |M| = 3 : 560 → 560,          max 1,                                mean 0.0000
   |M| = 4 : 1820 → 1817,        max 4  (= Λ_max),                     mean 0.0044 bits
```

> **`[EXACT — and it replaces the argument]` The dictionary is an identity, term by term:
>
> ```text
>    the BAND {1..q}      =  the choice of MACRO-VARIABLES (which moments are tracked)
>    the SYNDROME map     =  the COARSE-GRAINING map
>    a FIBRE              =  a MACROSTATE, and log₂|fibre| is its Boltzmann/Jaynes entropy
>    Λ_max                =  the largest macrostate MULTIPLICITY
>    mean log₂|fibre|     =  the coarse-graining entropy of the ensemble
> ```
>
> **So the model does not rival the Jaynes account — it instantiates it**, with a specific macro-variable
> set. That is why the entropy argument could not discriminate: *in this model, A0's band IS the Jaynes
> coarse-graining.* And the identification is worth more than the argument it replaces, because it makes
> the corpus's central object thermodynamically legible for free: **`Λ_max` is a maximal macrostate
> multiplicity, and `harith` is a bound on the entropy of the most degenerate macrostate.** Together with
> R63's wormhole rendering the prize now has two faithful translations — a combinatorial one and a
> thermodynamic one — and both are translations, not evidence.**

### R66.3 A0 is not "the one assumption": its second sentence denies an axiom

> **`[CONTRADICTS THE AXIOMS]` A0's second sentence — *"Law does not evolve states; it verifies them"* —
> is inconsistent with the model's own axiom list. R60 established the minimal generating set as **four
> data**: `A1` domain, `A2` prime, `A5` band, `C1` admissibility, with `A3` derivable and `A4`'s
> axiomatic residue being *"the dynamics reduces by an isotropic `ℤ/2`"* (R59's reduction statement).
> **The model has a verification structure AND a dynamics**; the fold is not decoration — it carries
> time (R52), entropy (one halving per tick), the chirality selection (R59.2), and the Landauer
> accounting (R52.3/R60.4).
>
> So A0 as stated is **the hinge of the verification half only.** The honest correction is small and
> important: *A0 says what EXISTENCE means (passing a bounded check); it does not say what HAPPENS
> (reduction). The model needs both, and R60 counted them.* Calling A0 "the one assumption that holds it
> all together" overstates by exactly one axiom.**

### R66.4 The Frenkel face: right direction, sharper variables, conditional inference

```text
   A = Ω·p^{−q} with Ω = C(n,t)C(n−t,t);   the gas exists ⟺ A ≥ 1 ⟺ q ≤ log₂Ω(n,t)/log₂p

     n     t     p     log₂Ω     log₂p    q threshold
    32     2    97    17.7191   6.5999       2.685
    32     4    97    29.4557   6.5999       4.463
    64     4   193    38.1727   7.5925       5.028
   256     8   257    96.7112   8.0056      12.080
```

> **`[DIRECTION RIGHT, SHARPENED]` The draft's direction is **correct**: small bandwidth `q` gives
> `A ≥ 1` and the entropy-carrying gas sector exists; large `q` freezes it out. What needs spelling out
> is the variable — **the freeze-out line is `log₂Ω(n,t)/log₂p`**, so it depends on the configuration
> size `t` and on the prime as well as on `n`, and "the bandwidth is below the freeze-out line" is a
> threshold in `q` **whose position is not a function of `n` alone.**
>
> **`[CONDITIONAL]` And the inference to the world does not go through.** *"The mere existence of
> thermodynamics places the universe's `(n, q)` strictly in the gas-supporting phase — an inequality on
> the world's law-bandwidth derived from the most elementary observation available"* reads: **IF** the
> universe is an instance of this model, **THEN** … . R64 audited the token claim's empirical support to
> **zero in every row it cites** (flatness, holography, deployment), so the conditional has no premise.
> It remains a sound **internal** theorem — measured `20/20`, and registry entry `A5` — and it is not an
> inequality on the world.**

### R66.5 The three discriminators: one genuine, one weak, one circular

* **(1) BANDWIDTH — genuine, and the round's one keeper.** *"No conservation laws of arbitrarily high
  order; a clean gap between the low Noether set and the free sector."* This is a real negative
  prediction with a definite form, and the model's own conservation catalog (R59, re-tagged) contains
  exactly four low-order laws — energy, particle number, charge/band, angular momentum. **A fundamental
  theory exhibiting a tower of arbitrarily high-order conservation laws would count against A0.**
  Registered below as `B6`.
* **(2) QUANTIZED ENFORCEMENT — weak.** *"Constraint violations relax in gap-quanta (the `d0`
  structure), not continuously."* True in-model (`d0 = 2q` is the minimal move), but **everything
  quantum is already quantized**, so the observable separates A0 from *classical continuum* rivals only
  — and those are not the live rivals. Keep as a consistency remark, not a discriminator.
* **(3) PROJECTION SIGNATURE — circular, and empirically adverse.** *"Enforcement is
  dissipative-projective (collapse-like), not unitary — which the model already claims is just …
  measurement."*

> **`[KILL]` R48.3 already fenced exactly this: *"Is 'the fold is the only dynamics' DERIVED or CHOSEN?
> CHOSEN — it is the object's definition"*, and *"Not defensible: 'the measurement problem is
> solved.'"* So (3) restates the model's own definition and cannot discriminate. **And the empirical
> situation runs against it**: the world's evolution is unitary between measurements, which A0 must
> either accommodate as an approximation — giving up the discriminator — or contradict. R49 moved the
> measurement row to **NOT STATABLE IN THE MODEL** for this reason, and a row that is not statable
> cannot be a discriminating observable.**

### R66.6 The code-rate contact dies without the firewall

```text
   the model's code rate                : ½   (rate ½, isodual, MacWilliams-fixed — a theorem)
   the model's entropy-area coefficient : 1   (S = A exactly; 4G ≡ 1 absorbs the ¼ — R55.4)
   the target                           : the ¼ in S = A/4
```

> **`[DEAD ON ARRIVAL]` Two failures. The numbers differ by a factor 2 (`½` vs `¼`), and — decisively —
> **the model contains no `¼` at all**: its entropy-area relation has coefficient exactly `1`, the `¼`
> having been absorbed into the unit convention `4G ≡ 1` (R55.4, and R65 confirmed it). There is nothing
> on the model side for the `¼` to be. The draft tagged it `[CANDIDATE ONLY]` and expected death by the
> numerology firewall; it dies before reaching the firewall, on a units audit.**

### R66.7 A0, post-audit — the deliverable

> **`[THE POST-AUDIT FORM]` A0 splits into three pieces with three different statuses.
>
> **A0a — the identification `[EXACT]`.** *The band is a choice of macro-variables; the syndrome map is
> the coarse-graining; a fibre is a macrostate; `log₂|fibre|` is its entropy; `Λ_max` is the largest
> macrostate multiplicity.* This is a theorem-level dictionary, it makes the model a **Jaynes instance**,
> and it is a genuine gain of the audit.
>
> **A0b — the assumption, and it is the real hinge `[ASSUMPTION, no elementary evidence]`.** *The
> macro-variables are not a choice: the universe's are the low power sums `{1,…,q}`, with `q ≪ n`.* This
> is what A0 asserts **beyond** Jaynes — Jaynes' framework is agnostic about *which* macro-variables —
> and it is precisely what the entropy argument fails to reach, because entropy exists for *any* choice.
> **A0b is the hinge, and it is untested.**
>
> **A0c — the slogan `[WITHDRAWN]`.** *"Law does not evolve states; it verifies them."* Contradicts the
> model's own `A4`; the model has both a verification structure and a dynamics (§R66.3).
>
> **Honest evidential status of A0b, itemised:**
>
> ```text
>    the entropy-existence argument   does not reach it (false dichotomy; Jaynes covers any macro set)
>    the Frenkel criterion            an internal theorem; its inference to the world needs the
>                                     token claim, audited to zero (R64)
>    the code-rate / ¼ contact        dead on a units audit
>    discriminator (1) bandwidth      GENUINE — the one live negative prediction (registered as B6)
>    discriminator (2) quantization   weak (separates classical rivals only)
>    discriminator (3) projection     circular (restates the definition) and empirically adverse
>    ⟹  ZERO elementary evidence, ONE genuine negative discriminator, ONE exact identification
> ```
>
> **And the one-line replacement for the draft's closing sentence:** *the edifice hangs on one sentence
> — that the universe's macro-variables are the low power sums — which the existence of entropy does not
> witness, whose only live test is the absence of high-order conservation laws, and whose statement of
> what entropy IS is now an exact theorem rather than an argument.*
>
> **Why this is a strengthening, not a demolition.** The program loses a claimed piece of elementary
> evidence it never had, and gains (i) an exact thermodynamic reading of `Λ_max` and `harith`, (ii) a
> correctly-counted hinge (`A0b`, one sentence, clearly untested), and (iii) one registered falsifiable
> negative. That is the same trade R49 and R54 made: the aspirational rows retire and the exact rows
> sharpen.**

### R66.8 What changed

```text
   ADDED  [DOES NOT DISCRIMINATE] the entropy-existence argument fails: its premise is a FALSE
                  DICHOTOMY that omits the actual rival (Hamiltonian/unitary dynamics constrains
                  the TRAJECTORY, not the state, and has entropy), and it merges "constrained by
                  law" with "determined by initial data". "Entropy exists" is compatible with any
                  bandwidth. "The second law is the observation that law is band-limited" is
                  WITHDRAWN as evidence
   ADDED  [EXACT — the gain] the band IS a macro-variable set: syndrome map = coarse-graining,
                  fibre = macrostate, log₂|fibre| = Boltzmann entropy, Λ_max = largest
                  multiplicity (n = 16, q = 2: 1820 → 1817 macrostates, max 4, mean 0.0044 bits).
                  The model is a JAYNES INSTANCE with a distinguished macro set — which is WHY the
                  entropy argument could not discriminate, and which makes harith a bound on the
                  entropy of the most degenerate macrostate
   ADDED  [CONTRADICTS THE AXIOMS] A0's "law does not evolve states; it verifies them" denies A4:
                  R60's minimal set has a band AND a dynamics, and the fold carries time, entropy,
                  chirality and the Landauer accounting. A0 is the hinge of the VERIFICATION HALF
                  only — it overstates by exactly one axiom
   ADDED  [SHARPENED] the Frenkel threshold is q ≤ log₂Ω(n,t)/log₂p — direction right (small q ⟹
                  gas exists), line dependent on t and p as well as n
   ADDED  [CONDITIONAL] the inference from "thermodynamics exists" to "the world's law-bandwidth"
                  needs the token claim, which R64 audited to zero in every cited row. It is an
                  internal theorem (20/20, registry A5), not an inequality on the world
   ADDED  [KILL] discriminator (3): circular (R48.3 — the single dynamics is CHOSEN, and "the
                  measurement problem is solved" was ruled not defensible) and empirically adverse
                  (the world is unitary between measurements; R49 moved the row to NOT STATABLE)
   ADDED  [DEAD]  the code-rate/¼ contact: ½ ≠ ¼, and the model has S = A with coefficient exactly
                  1 (4G ≡ 1 absorbs the ¼) — there is no ¼ in the model. Dies on a units audit,
                  before the firewall
   ADDED  [THE DELIVERABLE] A0 post-audit, in three pieces: A0a the identification [EXACT], A0b
                  "the universe's macro-variables are the low power sums" [ASSUMPTION, the real
                  hinge, ZERO elementary evidence], A0c the slogan [WITHDRAWN]. Status: zero
                  elementary evidence, one genuine negative discriminator, one exact identification
   KEPT   [GENUINE] discriminator (1): no arbitrarily high-order conservation laws — a real
                  negative prediction, registered as B6
   WEAK           discriminator (2): quantized enforcement separates classical continuum rivals
                  only, since everything quantum is already quantized
```

**The finding, in one sentence.** The hardest test lands against the argument and for the framework:
**the existence of thermodynamics does not discriminate A0**, because A0's premise is a false dichotomy
that omits the real rival — Hamiltonian and unitary dynamics constrain the *trajectory* rather than the
state, leave the instantaneous state entirely unconstrained, and have entropy anyway, since on the
Gibbs/Jaynes account entropy counts microstates compatible with the macro-variables one *chooses* to
track — so "entropy exists" is compatible with every bandwidth and witnesses none; but the audit
replaces the argument with something better than it, an **exact term-by-term identification** in which
the band *is* the macro-variable set, the syndrome map *is* the coarse-graining, a fibre *is* a
macrostate, `log₂|fibre|` *is* its Boltzmann entropy and `Λ_max` *is* the largest macrostate
multiplicity — so the model is a **Jaynes instance with a distinguished macro set**, which is precisely
why the entropy argument could never have discriminated, and which hands the prize a second faithful
translation (`harith` bounds the entropy of the most degenerate macrostate); what remains of A0 after
the audit is **one sentence** — that the universe's macro-variables are the low power sums, `q ≪ n` —
since its other sentence ("law verifies, it does not evolve") denies the model's own dynamics axiom, its
Frenkel face is an internal theorem whose inference to the world needs a token claim already audited to
zero, its `¼` contact dies on a units audit, and of its three discriminators one is circular and
empirically adverse, one separates only classical rivals, and **one is genuine**: no arbitrarily
high-order conservation laws. That is A0's honest status — **zero elementary evidence, one live negative
prediction, and one exact theorem where an argument used to be.**


---

## R67 (task #117) — harith attacked with R59's symplectic frame: two exact geometric restatements, and one decisive negative — the ENTIRE symplectic frame is finite, so by R44's prohibition it is provably off harith's critical path, which retires the whole anomaly arc (R45–R65) from the attack (2026-07-30)

*User directive: attack `harith` with the R59 symplectic-reduction/Lagrangian insight, four ranked
angles. Links fetched first: arXiv `quant-ph/0602001` (Gross, the finite-dimensional Hudson theorem)
and Wikipedia "Maslov index" — both verbatim below, and both decide their angle. Arithmetic in
`experiments/r67_harith_symplectic_attack.py`. **Bit-gain toward `harith`: 0.0000 on every angle**, and
the round's value is route-space, in R44's genre.*

### R67.0 Verdicts

```text
  angle (coordinator's ranking)      tag          verdict
  --------------------------------  -----------  ----------------------------------------
  0. WHERE the hypothesis lives      [EXACT]      NEW: the band condition is
   (prerequisite to all four)                     χ(0,r) = 0 for r = 1..q, i.e. the
                                                  vanishing of the characteristic
                                                  function on a SEGMENT OF ONE
                                                  LAGRANGIAN LINE — q of the n² phase-
                                                  space points, 2^{−28} at the prize
  0'. admissibility, geometrically   [EXACT]      NEW: L ∩ ({0}×ℤ/n) = {0}×H^⊥ exactly
                                                  (4 cells), so R ∩ H^⊥ = ∅ IS the
                                                  disjointness of the band segment from
                                                  where the crystal's Lagrangian meets
                                                  the momentum Lagrangian
  1. discrete Hudson (Gross)         KILLED,      Gross is for ODD dimension (verbatim),
                                     PRICED       and its hypothesis is positivity at ALL
                                                  n² points — 2^{28} THICKER than ours.
                                                  And the DIAGNOSTIC: our statement's
                                                  char-0 version is TRUE at 2-power
                                                  dimension (R40.1, Lam–Leung), so the
                                                  two have OPPOSITE dimension-dependence
                                                  — harith's openness is at the
                                                  CHARACTERISTIC, not the dimension
  2. Maslov index as R60's missing   KILLED —     THE ROUND'S SHARPEST OUTPUT. There is
   archimedean datum                 and it       NO Maslov index here: the Lagrangian
                                     GENERALISES  Grassmannian of (ℤ/n)² is FINITE
                                                  (3, 7, 15 at n = 2, 4, 8 — i.e. 2n−1),
                                                  so π₁ = 0 and there are no loops to
                                                  index. We have the RESIDUE without the
                                                  LIFT — and σ mod 8 is a PLACE-2 datum,
                                                  which R44 rules out as a class
  → the generalisation                [EXACT]      the WHOLE symplectic frame is finite
                                                  (phase space, Grassmannian, reduction,
                                                  moment map), so by R44 it is provably
                                                  off harith's critical path — and with
                                                  it the entire anomaly arc R45, R46,
                                                  R55, R57, R58, R62, R65
  3. moment-map localization          PRICED       exact at r = 2 only (Gauss closed form
                                                  verified at six primes); reaches rows
                                                  {1, 2} = 2 of 4096 = 2^{−11} of the band
  4. reduction functoriality of the   = R38        the census IS functorial (R63.2's
   census                             RESTATED     descent), but the fold's collapse factor
                                                  is 2^{|M|} (16 at |M| = 4, 64 at 6), so
                                                  at the prize it is 2^{520192} and the
                                                  induced fibre map overshoots the 2^{128}
                                                  target by 520064 bits. R38 already
                                                  measured this route at EXACTLY ZERO
```

### R67.1 Where harith's hypothesis lives, and what admissibility is

**The characteristic function's `a = 0` line is the Fourier transform.** With
`χ(a,b) = ⟨1_M|U^aV^b|1_M⟩`, we have `χ(0,r) = Σ_x 1_M(x)ζ^{rx} = 1̂_M(r)` (verified on sampled
configurations, 0 violations). So:

> **`[EXACT]` **`harith`'s hypothesis is the vanishing of the characteristic function on a SEGMENT OF
> ONE LAGRANGIAN LINE**: the band condition is `χ = 0` on `{0} × {1,…,q}` ⊂ `(ℤ/n)²`. That is `q` of
> the `n²` phase-space points:
>
> ```text
>    n = 2^4  : q/n² = 2^{−7}      n = 2^10 : 2^{−15}      n = 2^20 : 2^{−28}
> ```
>
> This is the first time the hypothesis has been located in phase space, and it is the fact that
> disposes of angle 1.**

**And admissibility is a Lagrangian-intersection condition.** R59.1 identified the crystal's stabilizer
group as the Lagrangian `L = ⟨(B,0),(0,D)⟩`. Computing its meeting with the momentum Lagrangian:

```text
   L ∩ ({0} × ℤ/n) = {0} × ⟨D⟩ = {0} × H^⊥        exact at (n,q) = (16,2), (32,4), (64,2), (1024,32)
   and R ∩ H^⊥ = ∅ at every cell
```

> **`[EXACT]` **The band lives on the momentum Lagrangian; the crystal lives on `L`; the two Lagrangians
> meet in `{0} × H^⊥`; and admissibility `R ∩ H^⊥ = ∅` IS the disjointness of the band segment from that
> meeting.** The model's oldest side condition turns out to be the geometry of its two Lagrangians, which
> is the cleanest thing R59's insight buys. **Price: it restates a definition — 0.0000 bits toward
> `harith`** — and §R67.4 says why it cannot cash out.**

### R67.2 Angle 1: Hudson is for odd dimension, its hypothesis is `2^{28}` thicker, and the dimension-dependence runs the other way

Source, verbatim (Gross, `quant-ph/0602001`): *"On a Hilbert space of **odd** dimension, the only pure
states to possess a non-negative Wigner function are stabilizer states."* The fetched abstract *"does
not explicitly address even dimensions or qubits, nor does it provide statement about why even
dimensions fail"* — so, per mode-12 discipline, **what breaks at 2 is not claimed here.** Two things
can be said without it, and both are decisive.

> **`[KILLED, PRICED]` **(a) The hypotheses are not comparable, and ours is exponentially weaker.**
> Gross assumes **positivity at all `n²` phase-space points**; `harith` may assume only **vanishing at
> `q` of them** (§R67.1). At the prize that is a factor **`2^{28}`** less hypothesis. So a Hudson-type
> theorem cannot be borrowed: it would first have to be weakened from a whole-phase-space condition to a
> `q`-point condition on one Lagrangian line, which is not a technical gap but a different theorem.
>
> **(b) The dimension-dependence runs the OTHER WAY, which kills the framing outright.** The
> coordinator's framing was *"at `2^k` it fails — `harith` as the quantitative failure question"*. But
> **our statement's characteristic-zero version is TRUE at 2-power dimension**: R40.1 proved it, via
> Lam–Leung's classification of vanishing sums of roots of unity at a 2-power (*"row 1 vanishes ⟹ `S` is
> a union of antipodal pairs"*, iterated). So at 2-power dimension our vacuum-uniqueness-shaped statement
> **holds**, while the Hudson-type one is (reportedly) unavailable. **The two statements have opposite
> dimension-dependence, so `harith` is not the quantitative failure of discrete Hudson at 2.**
>
> **And the diagnostic is worth more than the kill.** `harith`'s openness is not at the *dimension*; it
> is at the **characteristic**. R40.1 already named the exact breaking step — *"Lam–Leung's antipodal
> classification itself: mod `p` the statement '`Σ_{a∈S}g^a ≡ 0` forces `S` antipodally paired' is
> wildly false (one linear condition mod `p` has ≈ `2^n/p` solutions)"* — and that has nothing to do
> with the invertibility of 2 in the dimension. **Angle 1 was looking for the wall in the wrong
> variable.****

### R67.3 Angle 2: there is no Maslov index — and the consequence retires the whole anomaly arc

Source, verbatim (Wikipedia, *Maslov index*): it is *"an integer-valued invariant in symplectic
geometry"*; it assigns *"an integer to a loop in the Lagrangian Grassmannian"*; and *"the topology of
`Λ(V)` is nontrivial: its fundamental group is isomorphic to `ℤ`."*

```text
   Lagrangians of (ℤ/n)²  (order-n maximal isotropics), enumerated exhaustively:
      n = 2 : 3        n = 4 : 7        n = 8 : 15          — i.e. 2n − 1, a FINITE SET
```

> **`[KILLED]` **The Maslov index does not exist for this object.** Its definition requires loops in the
> Lagrangian Grassmannian and `π₁(Λ) ≅ ℤ`; ours is a **finite set** (`2n − 1` points), so `π₁ = 0` and
> there are no nontrivial loops to assign integers to. This is the third application of R42.4's
> discreteness argument — after the topological-defect classification and R63's homotopy items — and it
> is the same one-line reason each time.
>
> **What we have is the RESIDUE without the LIFT.** Milgram's `σ mod 8` (R55: `σ = 1`, two routes, eight
> `n`; R58.3: living in the `ℤ/8` of finite quadratic forms) is exactly the shadow a Maslov index would
> reduce to — and the lift is absent, not merely uncomputed.**

> **`[EXACT — the round's sharpest output, and it generalises past the angle]` A `mod 8` congruence is a
> datum **at the place 2**: a finite-place condition. R44 proved — from strong approximation, with
> exhibited CRT witnesses — that **no finite conjunction of finite-place conditions can force an element
> to vanish**, and that every proof of `harith` needs an **archimedean size input or an exact global
> evaluation**. Therefore:
>
> > **the `ζ₈`/Milgram invariant is provably OFF `harith`'s critical path**, and with it **the entire
> > anomaly arc: R45 (`c = n^{3/2}ζ₈`), R46 (five-`n` verification), R55 (`σ = 1`), R57 (the Weil-index
> > correction), R58 (the `ℤ/8` home), R62 (the double-cover correction), R65 (the residue exclusion).
>
> **And the generalisation is the real answer to the directive.** Every object in R59's symplectic frame
> is finite: the phase space `(ℤ/n)²`, the Lagrangian Grassmannian (`2n − 1` points), the reduction
> `K^⊥/K`, the moment map `μ : (ℤ/n)² → ℤ/2`. **A finite frame supplies only finite-place data, so by
> R44 the symplectic frame as a whole cannot prove `harith`** — not because we failed to find the
> argument, but because the admissible instruments (archimedean size; exact global evaluation) are not
> among the things a finite symplectic geometry produces. Over `ℝ` a Lagrangian has a covolume and a
> Maslov index; over `ℤ/n` it has neither.
>
> **This is the honest verdict on the directive: R59's insight is structurally the best statement of the
> fold the program has, and it is provably not a route to `harith`.** Recorded in R44's genre — a
> prohibition, which is the most useful kind of negative because it retires a class rather than an
> attempt. And it sharpens R60.5's demand from *"the axioms contain no archimedean datum"* to
> **"nor does the symplectic frame built on them"**: the missing input must come from the height/Mahler
> family R56.2 identified, and from nowhere in this geometry.**

### R67.4 Angles 3 and 4, priced

**Angle 3 — localization is exact at `r = 2` and reaches two rows.** Finite stationary phase is exact
for quadratic phases; verified at six primes that `|Σ_x e(x²/p)| = √p` to `10^{−9}`.

> **`[PRICED]` Localization reaches `r = 1` (a geometric series) and `r = 2` (the Gauss closed form) —
> **2 of `q = 4096` rows, i.e. `2^{−11}` of the band.** For `r ≥ 3` the corpus's own ranking is the
> authority: R41.4 identified the Gauss sum as *"the ONE complete count-equals-period identity the
> corpus owns"*, and SYNTHESIS §14 A1.2 records that *"the analogous closed form for band-constrained
> sepRes is not known"*. R38.3(iii) measured that band rows cost 256 bits each against a 56.49-bit
> margin, so a two-row mechanism cannot support the first-moment bound — with R39.6's correction
> attached (that does **not** foreclose a per-row mechanism; none is attached). **The coordinator's prior
> that `r ≥ 3` is the wall is confirmed, and the wall is at `r = 3`, not further out.** Bit-gain
> 0.0000.**

**Angle 4 — the census is functorial, and the collapse factor eats the bound.**

```text
   n = 32, |M| = 4 : 3620 distinct pushforwards, max preimage 16 = 2^4
   n = 32, |M| = 6 : 41328 distinct pushforwards, max preimage 64 = 2^6
   ⟹ collapse factor = 2^{|M|}, so at the prize 2^{520192}
```

> **`[= R38 RESTATED]` R63.2 established the descent (`p_r(fold M) = p_{2r}(M)`, so PTE-agreement on
> `1..q` descends to `1..⌊q/2⌋`), which *is* functoriality of the census under reduction. But the
> induced map on fibres is `2^{|M|}`-to-one, so *"fibre(M) maps into fibre(fold M)"* gives no bound on
> `Λ_max(n,q)`: at the prize the collapse factor `2^{520192}` overshoots the `2^{128}` target by
> **520064 bits**. And this is R38's shell descent in symplectic clothing — R38 measured that route and
> concluded *"the self-similarity is EXACT and worth EXACTLY ZERO"*. **Angle 4 is a renaming of a killed
> route, now with its collapse factor quantified.** Bit-gain 0.0000.**

### R67.5 What changed

```text
   ADDED  [EXACT] harith's hypothesis LOCATED in phase space: the band condition is
                  χ(0,r) = 0 for r = 1..q — the vanishing of the characteristic function on a
                  SEGMENT OF ONE LAGRANGIAN LINE, q of n² points, 2^{−28} at the prize
   ADDED  [EXACT] ADMISSIBILITY IS A LAGRANGIAN-INTERSECTION CONDITION: L ∩ ({0}×ℤ/n) =
                  {0}×H^⊥ exactly (4 cells), so R ∩ H^⊥ = ∅ is the disjointness of the band
                  segment from where the crystal's Lagrangian meets the momentum Lagrangian
   ADDED  [EXACT — the round's sharpest] THE WHOLE SYMPLECTIC FRAME IS FINITE (phase space;
                  Grassmannian = 2n−1 points; reduction; moment map), so by R44's prohibition it
                  supplies only finite-place data and is PROVABLY OFF harith's CRITICAL PATH —
                  and with it the ENTIRE ANOMALY ARC (R45, R46, R55, R57, R58, R62, R65), since
                  σ mod 8 is a place-2 datum. Sharpens R60.5 from "the axioms contain no
                  archimedean datum" to "nor does the symplectic frame built on them"
   ADDED  [KILLED] the Maslov index does not exist here: the Lagrangian Grassmannian is FINITE
                  (3, 7, 15 at n = 2, 4, 8), so π₁ = 0 and there are no loops to index. We have
                  the RESIDUE without the LIFT. Third application of R42.4's discreteness argument
   ADDED  [KILLED, PRICED] angle 1: Gross's theorem is for ODD dimension (verbatim) and its
                  hypothesis is positivity at all n² points — 2^{28} THICKER than ours; and the
                  dimension-dependence runs the OTHER WAY, since our char-0 statement is TRUE at
                  2-power dimension (R40.1). harith's openness is at the CHARACTERISTIC, not the
                  dimension, and R40.1 already named the breaking step (Lam–Leung mod p).
                  "harith as the quantitative failure of discrete Hudson at 2" is FALSE
   ADDED  [PRICED] angle 3: localization is exact at r = 2 only (Gauss verified at six primes),
                  reaching rows {1,2} = 2^{−11} of the band. The coordinator's r ≥ 3 prior is
                  CONFIRMED and the wall is at r = 3 exactly
   ADDED  [= R38]  angle 4: the census IS functorial (R63.2), but the fold's collapse factor is
                  2^{|M|} = 2^{520192} at the prize, overshooting the 2^{128} target by 520064
                  bits. R38's killed route, with the factor now quantified
   NOT CLAIMED     what breaks in the Wigner construction at 2-power dimension: the fetched
                  abstract does not address even dimensions, so no claim is made
   BIT-GAIN        0.0000 on all four angles, priced individually
```

**The finding, in one sentence.** Turning R59's symplectic insight on `harith` produces two exact
geometric restatements and one decisive negative that is worth more than either: the hypothesis is
**located** — the band condition is the vanishing of the characteristic function on a *segment of one
Lagrangian line*, `q` of `n²` phase-space points — and **admissibility is revealed as a
Lagrangian-intersection condition** (`L` meets the momentum Lagrangian exactly in `{0}×H^⊥`, and
`R ∩ H^⊥ = ∅` is the band's disjointness from that meeting); but every angle closes at `0.0000` bits,
and the reason is uniform and provable: **the entire symplectic frame is finite** — the phase space, the
Lagrangian Grassmannian (`2n − 1` points, so `π₁ = 0` and *there is no Maslov index at all*, only its
`mod 8` residue), the reduction, the moment map — so by **R44's prohibition** it supplies only
finite-place data and cannot contain the archimedean size input or exact global evaluation that any proof
of `harith` provably needs; **which retires the whole `ζ₈`/Milgram anomaly arc from the attack**
(R45–R65 are structurally beautiful and off the critical path), confirms the coordinator's `r ≥ 3` prior
for localization (exact at `r = 2`, `2^{−11}` of the band), shows angle 4 to be R38's killed descent with
its collapse factor now measured at `2^{|M|} = 2^{520192}`, and disposes of angle 1 twice over — Gross's
hypothesis is `2^{28}` thicker than anything `harith` may assume, and the dimension-dependence runs the
opposite way, since our statement's char-0 version is **true** at 2-power dimension: **`harith`'s wall is
at the characteristic, not the dimension, and R40.1 named it years-of-rounds ago.**

---

## R68 (task #118) — harith attacked with heights/Mahler, the one surviving archimedean route: the height family is DIRECTION-WRONG **as a class** (every theorem in it is a lower bound, and a lower bound on the archimedean size is exactly what the p-adic hypothesis already gives), the archimedean estimate is **ATTAINED** on the antipodal-flip class (so mode 12's slack is `≤ 0.2180` bits, not `0.4164`), the window note is **11.49 bits worse than NormBound** at the prize, and R44's route space collapses to one option — plus the `16√π` duty answered by **one Γ at three points** (2026-07-30)

*References fetched first: Wikipedia "Lehmer's conjecture" and "Mahler measure"; Smyth's constant via
search; Erdélyi, arXiv:1406.2233 (`pdftotext`), which supplies Beller–Newman and Borwein–Lockhart
verbatim. Arithmetic in `experiments/r68_heights_and_mahler.py`. **Bit-gain toward `harith`: 0.0000
on every angle**; the round's value is a tightened wall, a dominated mechanism, and a route-space
collapse in R44's genre.*

### R68.0 Verdicts

```text
  angle (coordinator's ranking)       tag           verdict
  ---------------------------------  ------------  ----------------------------------------
  (a) sepRes as a norm; product       [EXACT]       the equivalence FAILS, and structurally:
   formula; is harith a Lehmer-type   KILLED AS     the product formula converts p^M | x into
   statement?                         A CLASS       |N(x)| >= p^M, a LOWER bound; every theorem
                                                    in the Lehmer family (Lehmer, Dobrowolski,
                                                    Voutier, Smyth, Schinzel-Zassenhaus,
                                                    Bogomolov/Amoroso-David) is ALSO a lower
                                                    bound.  Two lower bounds never conflict, so
                                                    the family is LOGICALLY INERT here.  harith
                                                    needs an UPPER bound on a height
  (b) reciprocal vs non-reciprocal    PRICED        the one non-inert use exists (Landau upper
                                                    x Lehmer lower x multiplicativity bounds the
                                                    NUMBER of non-cyclotomic factors: <= 24.6
                                                    by Smyth, <= 4065 by Voutier-Dobrowolski),
                                                    and it cannot reach harith, whose conclusion
                                                    is a DEGREE statement (deg = n - B =
                                                    1048448).  Dobrowolski's decay in d is
                                                    exactly what forbids count -> degree
  (c) the window mechanism vs the     DOMINATED     first evaluation of the note AT THE PRIZE:
   13-shell wall                                    its THM needs log2 p > 11258.2 where
                                                    NormBound needs 2686.7 and the prize has
                                                    256.  In wall units the window mechanism
                                                    has deficit 20.9887 vs NormBound's 9.4943
                                                    -- 11.4944 bits WORSE, 5.9944 worse than
                                                    the binding wall.  Same mechanism, two
                                                    named losses
  -> and a correction to the note      CORRECTED     its "exponent race 2/gamma vs deployed 2..4"
                                                    is at CONSTANT gamma; at the prize
                                                    gamma = 1/256, so the race is n^512 vs
                                                    n^12.8
  THE ROUND'S SHARPEST OUTPUT          [EXACT]      mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||^2
   (d) pricing the archimedean class                EXACTLY, so the ledger's 4t is the EQUALITY
                                                    CASE, attained on the antipodal-flip pairs
                                                    B = A + n/2 -- an admissible, arithmetically
                                                    distinguished class.  The Parseval step is
                                                    not lossy; only Jensen is
  -> and Jensen is nearly attained too MEASURED     flip x Rudin-Shapiro is admissible and sits
                                                    0.2180 bits below the bound (stable over
                                                    h = 2^4..2^13; exhaustive n=16 max 0.0209).
                                                    TOTAL PROVABLE ARCHIMEDEAN SLACK <= 0.2180,
                                                    correcting R16's 0.4164 DOWNWARD.  Mode 12
                                                    tightens from 4.2% to 2.1%
  place-2 bookkeeping                  [EXACT]      sum_{s<v} phi(2^s) = phi(n), so
                                                    v_2(sepRes) <= phi(n) = EXACTLY 1.0000 bit
                                                    per conjugate = the WHOLE prize budget --
                                                    but the unconditional part is 1/phi(n) =
                                                    1.9e-6 bits and the rest is a fragment of
                                                    harith's own conclusion
  16 sqrt(pi) duty, digs (1)(2)(3)     ANSWERED     one Gamma at three points: q=2 -> 1
                                                    (Parseval, exact), q=1 -> Gamma(3/2) =
                                                    sqrt(pi)/2 and the Stirling point of the
                                                    COUNT, q->0 -> e^{-gamma/2} and the HEIGHT.
                                                    harith's ledger is the q->0 member, so the
                                                    wall is pi-free BY PLACEMENT, not by luck
```

### R68.1 The height dictionary, and why the equivalence the seed asked for FAILS

**The dictionary, first, because everything is priced in it.** `f = f_D = 1_M − 1_{M'}` has
coefficients in `{−1,0,1}` with `k = |M Δ M'| = 2t` nonzero; `x = f(ζ_n) ∈ ℤ[ζ_n]`;
`|N(x)| = |sepRes n f| = ∏_{u ∈ (ℤ/n)^×}|f(ζ^u)|` (`NormBound.natAbs_sepRes_eq_prod_norm`, exact).
Write

```text
   lambda(x) := log2|N(x)| / phi(n)   =  log2 of the GEOMETRIC MEAN of |f| over the
                                        primitive n-th roots  =  the Mahler-measure
                                        functional at q -> 0
```

R15's multiplicity gives `p^{q/2} ∣ N(x)`; the product formula (R44.1) turns that into
`lambda(x) ≥ (q/2)log₂p/φ(n) = 1.0000` bit at the prize (the knife-edge `q·log₂p = n`), and the
estimate gives `lambda(x) ≤ 1 + ½log₂t = 10.4943`. **So `harith`'s estimate route is exactly a
demand for an UPPER bound on a Mahler-type height, below a lower bound the hypothesis already
supplies.**

> **`[EXACT]` **The asked-for equivalence with a Lehmer-type statement FAILS, and the failure is
> structural, not technical.** The product formula converts `𝔭`-adic divisibility into a **lower**
> bound on `lambda`; every theorem in the Lehmer family is **also** a lower bound — Lehmer's
> conjecture (*"either `M(p) = 1` or `M(p) > μ`"*, verbatim), Dobrowolski (*"`log M(P) ≥
> C(log log D/log D)³`"*, verbatim), Voutier (`C ≥ 1/4`, `D ≥ 2`), Smyth 1971 (non-reciprocal:
> `M(α) ≥ 1.324717…`, the smallest Pisot number, root of `x³−x−1`), Schinzel–Zassenhaus, and the
> Bogomolov/Zhang/Amoroso–David small-points family. **Two lower bounds never conflict.** To
> contradict `p^M ∣ N(x)` one needs `|N(x)| < p^M`, and no lower-bound theorem can ever produce
> that. **The entire named family is LOGICALLY INERT on `harith`: 0.0000 bits, provably, and not
> for want of an argument.**
>
> A fortiori for the small-points branch: every root of unity in the problem has height **0**, so
> Bogomolov/Zhang/Amoroso–David are *vacuous* on our points. The only nonzero height in sight is
> `h(x)` of the **value**, and bounding that from above **is** the estimate route.
>
> This promotes `TIGHT.ESTIMATE.WALL.MODE12`'s angle-3 tautology (*"the product formula adds
> nothing"*) from one mechanism to **a whole class of mathematics**, and it is the height-theoretic
> twin of R44: R44 said finite-place data cannot force vanishing; R68 says archimedean *lower*-bound
> data cannot either. **What is required is an upper bound, and upper bounds on heights come only
> from the algebra — coefficient norms — which §R68.3 prices to exhaustion.**

### R68.2 Angle (b): the dichotomy resolves, and the one non-inert use cannot reach a degree statement

The seed hoped the band constraint might force **non**-reciprocality, letting Smyth's unconditional
`M ≥ 1.3247…` fire. It does fire — and it still buys nothing, for a reason worth recording because
it is the only place in the family where a lower bound is *not* inert.

**The non-inert use.** Landau gives `M(f) ≤ ‖f‖₂ = √k` (`= 9.9943` bits at the prize); Mahler
measure is multiplicative and cyclotomic factors have `M = 1`; so if every non-cyclotomic
irreducible factor obeys `log₂M ≥ c`, their **number** is `≤ 9.9943/c`:

```text
   Smyth 1971 (non-reciprocal, UNCONDITIONAL)  c = log2 1.324718 = 0.40569  ->  <=   24.6 factors
   Lehmer's number (CONJECTURAL)               c = log2 1.176281 = 0.23423  ->  <=   42.7 factors
   Voutier-Dobrowolski at d = 2^20             c = 0.0024584               ->  <= 4065   factors
```

> **`[PRICED]` **The dichotomy does not decide the route, because the route dies on the *type* of
> conclusion, not on the reciprocality branch.** `harith`'s conclusion is a **degree** statement —
> `(X^n−1)/(X^B−1) ∣ f_D`, degree `n − B = 1048448` at the prize — while everything the Lehmer
> family can give is a bound on the **count** of non-cyclotomic factors. **Count cannot be converted
> to degree, and Dobrowolski's bound is precisely why:** it *decays* in the degree
> (`~(loglog d/log d)³`), which is exactly the license for a single non-cyclotomic factor of degree
> `~n` with Mahler measure `1 + o(1)`. So even the strongest imaginable input here — Lehmer proved,
> plus the band forcing non-reciprocality — leaves `f_D` free to be one huge nearly-cyclotomic
> factor, which is the case `harith` has to exclude. **Bit-gain 0.0000; the branch is decided and
> the decision is that the branch does not matter.**

### R68.3 The round's sharpest output: the archimedean estimate is ATTAINED, and by an admissible class

Everything above says the archimedean input must be an *upper* bound. The corpus has exactly one,
and this section proves it cannot be improved.

**An exact identity, verified to `10^{−13}` on twelve random cells at `n = 16..128`:**

```text
      mean_{m odd} |c^(m)|^2  =  4t - ||c_fold||_2^2 ,     c_fold(y) := c(y) + c(y + n/2)
```

(Parseval over `ℤ/n` minus the even-row sum, which is the fold's energy.) Its three corners:

```text
   ||c_fold||^2 = 0   antipodal FLIP  B = A + n/2   ->  mean = 4t   = THE LEDGER'S BOUND
   ||c_fold||^2 ~ 2t  generic pair                  ->  mean ~ 2t   (0.5000 bits below)
   ||c_fold||^2 = 4t  antipodal SYMMETRY            ->  mean = 0    (sepRes = 0, degenerate)
```

> **`[EXACT]` **The Parseval/AM–GM step of `NormBound` is not a lossy inequality — it is an
> EQUALITY, on the antipodal-flip pairs `B = A + n/2`.** Measured `QM/(2√t)`: **`1.000000` exactly**
> at `n = 16, 32, 64, 128, 256` for flips, against `0.629–0.733` for random pairs (asymptote
> `1/√2 = 0.70711`). And the equality class is not exotic — it is **admissible** (disjointness only
> requires `A ∩ (A+n/2) = ∅`, which the flip construction satisfies by definition), it is
> **arithmetically distinguished** (every EVEN row of a flip vanishes in char 0, so flips are the
> natural band-killer candidates, and they are the class the orchestrator's own descent sketch
> singled out — note §8), and it is **exactly what `harith` must exclude** (a flip is antipodally
> *anti*symmetric, hence never `μ_{d₀}`-coset-constant unless zero).
>
> **Consequence: the 0.5000 bits by which the ledger's `4t` exceeds the generic `2t` are NOT
> available to any proof, because a proof must cover the flip class.** The bound is generically
> loose and worst-case exact — the classic shape of a wall that measurement mistakes for slack.

### R68.4 And Jensen is nearly attained too: the whole archimedean class is worth `≤ 0.2180` bits

After §R68.3 only the Jensen step `GM ≤ QM` remains. For a flip pair the whole spectrum is explicit:
`c = (1 − X^{n/2})·D` with `D ∈ {−1,0,1}^{n/2}`, and `|c^(m)| = 2|D(ζ^m)|` on the odd rows, so
`GM/QM = GM_odd(|D|)/‖D‖₂`. Take `D` **Rudin–Shapiro** — a Littlewood polynomial, i.e. full support,
which is the prize's *own* density (`t/h = 520192/524288 = 0.99219`):

```text
   h = 2^k :      16      32      64     128     256     512    1024    2048    4096    8192
   GM/QM   : 0.86642 0.89786 0.87420 0.86841 0.83752 0.85292 0.84811 0.85637 0.85883 0.85973
   random D: 0.79944 0.76833 0.76448 0.76506 0.74974 0.74431 0.74556 0.74698 0.74582 0.74940
                                                          (e^{-gamma/2} = 0.74931, as it must)
   exhaustive at n = 16 : MAX GM/QM = 0.92398 (t = 8, full flip) , 0.98560 (t = 6)
```

> **`[MEASURED, `n ≤ 2^14`]` **The flip × Rudin–Shapiro family is an admissible pair whose
> archimedean ledger sits only `0.2180` bits below the bound, with no decay in `h`** (Erdélyi,
> arXiv:1406.2233 Thm 2.1, proves the ratio is bounded below by an absolute constant — verbatim
> *"`M₀(P_n) ≥ c₁√N`"* — though his explicit `c₁ = e^{−227}` is unusable, so the *value* `0.855` is
> measured, not proved). Exhaustive search at `n = 16` finds flips within **`0.0209` bits** of the
> bound.
>
> **Therefore the TOTAL PROVABLE SLACK in the entire archimedean-estimate class is `≤ 0.2180`
> bits** — and this **corrects the corpus in the direction that makes the wall higher.**
> `TIGHT.ESTIMATE.WALL.MODE12` records *"total slack available from improving EVERY archimedean step
> is `γ/(2 ln 2) = 0.4164`"*; that number is the **flip × generic** line (it applies `e^{−γ/2}` to
> the bound `2√t`). The three lines are distinct and all three are now measured:
>
> ```text
>    ledger bound            1 + 1/2 log2 t                    = 10.4943
>    generic pair            1/2 log2(2t) - gamma/(2 ln 2)      =  9.5780   gap 0.9164
>    flip x generic (R16)    bound - gamma/(2 ln 2)             = 10.0780   gap 0.4164
>    flip x Rudin-Shapiro    bound - 0.2180                     = 10.2763   gap 0.2180  <- PROVABLE
> ```
>
> **Mode 12 tightens from "the estimate is tight to 4.2%" to "tight to 2.1%, with an explicit
> attaining family."** Residual wall after spending every archimedean bit that exists:
> **`14.7763` at orbit 11**, `9.2763` at orbit 0.

**And the band leaves no footprint in the one channel R16 did not test.** R16's angle 4 measured
`GM/QM` (killer/random `0.994–1.036`) and `NEG.DEPLETION` refuted Mahler depletion — but both
**divide by `QM`**, which is precisely the quantity §R68.3 shows carries the 0.5 bits. Measured here
on the 89 extra-prime witnesses:

```text
   cell        killer QM/(2 sqrt t)   random    ratio
   v5_q1_t2         0.86603           0.71565   1.210     <- t = 2, killer value = sqrt3/2 exactly
   v5_q2_t4         0.86603           0.70985   1.220     <- t = 4, same degenerate corner
   v6_q1_t2         0.71108           0.70884   1.003
   v6_q2_t4         0.63807           0.70910   0.900
   v7_q1_t2         0.71108           0.70176   1.013
```

> **`[MEASURED]` No depletion in the `QM` channel either; the only deviations are in the `t = 2,4`
> degenerate corner and they point **upward** — toward the equality case, i.e. *against* the route.
> With R16 angle 4 and `NEG.DEPLETION`, all three archimedean channels are now tested and all three
> are null.**

### R68.5 Angle (c): the window mechanism, evaluated at the prize cell for the first time — and dominated

`notes/heights_and_the_window.md` is the corpus's height asset (§9 verdict PROMOTE TO THM). Nobody
had ever put the prize's numbers into it.

```text
   gamma = q/n = 1/256 ,  k = 2t = 1040384 ,  log2 p = 256
   window THM threshold      log2 p > (4/gamma)(1 + 1/2 log2 k)      = 11258.2
   window flat rung-0        log2 p > n(1 + 1/2 log2 k)/ceil(w/2)    =  5629.1
   NormBound/sepRes          log2 p > phi(n)(1 + 1/2 log2 t)/(q/2)   =  2686.7
   the prize                                                          =   256
```

Per primitive conjugate (the wall's units): the note's ledger is **cost `21.9887`, budget `1.0000`,
deficit `20.9887`**, against NormBound's `9.4943` at orbit 0 and the binding `14.9943` at orbit 11.

> **`[DOMINATED]` **The window mechanism is `11.4944` bits worse than the estimate the corpus already
> knows is dead, and `5.9944` bits worse than the binding wall. It needs a prime `4.19×` longer in
> bits than NormBound needs.** It is not a new instrument: it is the *same* product-formula/Mahler
> mechanism with two structural losses — **(i)** it counts accidental zeros over all `n` frequencies
> while only `⌈w/2⌉` are known-vanishing, a divisibility-per-conjugate ratio of `γ/2` where `sepRes`
> gets `γ` (factor 2, R15's multiplicity is what buys the difference); **(ii)** the `2^{deg h}` in
> `|Res(h, X^n−1)| ≤ 2^{deg h}M(h)^n` costs 1 bit per frequency where Parseval costs `½`.
>
> **CORRECTION to the note (§8.3, §8.5).** *"The open front is a single number: the exponent `2/γ`
> against the deployed `2..4`"* is evaluated at **constant `γ`**. At the prize `γ = q/n = 1/256`, so
> the note's phase needs `p > 16^{1/γ}n^{2/γ} = 2^{11264} = n^{512}` while the prize has
> `p = n^{12.8}`. **The race is `512` vs `12.8`, not `2/γ` vs `4`** — the note's own framing hid a
> factor `1/γ` that is `256` at the cell that matters. Its theorem is real and its regime is
> `2^{11258}`-far from the challenge.

### R68.6 A place-2 identity: the cyclotomic part of `sepRes` is worth EXACTLY the whole budget

Verified at `v = 4, 5, 6`: `|Res(Φ_{2^s}, Φ_{2^v})| = 2^{φ(2^s)}` for every `s < v` (`2, 2, 4, 16,
256, 65536, …`) — the independent re-derivation of §7(b)'s `𝔭`-unit lemma, now with the exponent.
And

```text
      sum_{s=0}^{v-1} phi(2^s)  =  phi(2^v)  =  phi(n)          exactly
```

> **`[EXACT]` `v₂(sepRes) ≤ φ(n)`, with equality iff `X^{n/2} − 1 ∣ f`. Since the budget is
> `1.0000` bit per conjugate, **factoring the cyclotomic part out of `sepRes` is worth at most
> `φ(n)/φ(n) = 1.0000 bit — numerically the ENTIRE prize budget**, and for an independent reason
> (the knife-edge `q·log₂p = n` on one side, a cyclotomic degree sum on the other). The two places
> of R42's `{2, p, ∞}` carry *equal weight* in `sepRes`.
>
> **What is actually collectible is `1/φ(n) = 1.9 × 10^{−6}` bits:** the only unconditional
> cyclotomic factor is `Φ₁ = X − 1` (from `f_D(1) = |M| − |M'| = 0`), contributing `Res(X−1,Φ_n) =
> Φ_n(1) = 2`. Every further factor is a fragment of `harith`'s own conclusion, so the remaining
> `1.0000` bit is **circular, not slack.** Recorded so that no later round re-derives the identity
> and mistakes it for a gain.

### R68.7 The `16√π` duty: one Γ at three points

**Dig (1) — is the sliver the window mechanism's archimedean volume? NO.** The window/`sepRes`
archimedean input is Landau + Jensen (Parseval, AM–GM): `π`-free by inspection, and the note's own
§8.1 records *"no convex body"*. There is no `√(2πB)` anywhere in its hypothesis side. **But the
sliver IS in that note — on the CONCLUSION side.** Its §9.2 THM gives the large-`p` fibre size
`C(t+u,t) ≤ C(B,⌊B/2⌋)`, and at the prize `B = n/d₀ = 2^{20}/2^{13} = 128`:

```text
   C(128,64) = 2^124.1714 ,  target 2^128 ,  margin = 2^128/C(128,64) = 14.2074 = 3.8286 bits
   sliver = 2^129/C(128,64) = 28.4147043591 = 2 x that margin = sqrt(2 pi B) at B = 128
                                                              (16 sqrt pi = 28.3592616145)
```

> **`[EXACT, = R61 restated with a fourth name]` The window note's own large-`p` theorem *computes
> the prize*, and the sliver is its margin.** So the answer to the dig is a clean separation rather
> than a coincidence: **the one archimedean constant the program OWNS is the Γ-factor of the COUNT
> (Stirling, on the conclusion side); the one it NEEDS is the Γ-factor of the HEIGHT (Jensen, on the
> hypothesis side). They are on opposite sides of the implication, and `harith`'s wall is on the
> hypothesis side.** Bit-gain 0.0000.

**Dig (2) — a completed counting object whose `∞`-factor is the sliver? Only Stirling, and Stirling
is not a functional equation.** The completion exists and is exactly
`2^B = C(B,B/2)·√(πB/2)·(1+O(1/B))` (`3.402824e38` vs `3.396184e38` at `B = 128`).

> **`[KILLED]` An Euler product requires a `p`-INDEXED family of finite factors. R44.3 measured that
> the census's geometric constants are `p`-INDEPENDENT (`26/26` universality) — which R44 already
> explained adelically (an archimedean local factor cannot see `p`). **A `p`-independent finite part
> cannot be an Euler product**, so the "completed object" has exactly two factors, place 2 and place
> `∞`, which is Stirling's formula and nothing more. 0.0000 bits.

**Dig (3) — where `π` provably enters, and why the wall is `π`-free.** Verbatim from
arXiv:1406.2233: Borwein–Lockhart proved that for random Littlewood polynomials
`lim 2^{−(n+1)} Σ_f (M_q(f))^q/n^{q/2} = Γ(1 + q/2)`. So the generic normalisation of the `L_q` norm
on our coefficient class is `Γ(1+q/2)^{1/q}`:

```text
   q = 2   :  Gamma(2)^{1/2}   = 1.000000     <- PARSEVAL: the corpus's own step, exact
   q = 1   :  Gamma(3/2)       = 0.886227 = sqrt(pi)/2
   q -> 0  :  exp(Gamma'(1)/2) = 0.749306 = e^{-gamma/2}     <- MAHLER: harith's ledger
```

> **`[EXACT — the duty's answer]` `π` and `γ` are the SAME Γ at DIFFERENT POINTS of one family, and
> `harith`'s ledger sits at the point where the value is `e^{−γ/2}`.** `sepRes` is a **geometric**
> mean over the primitive conjugates, i.e. the `q → 0` member; `√π = Γ(1/2)` is the `q = 1` member
> and the Stirling point of the count. **The wall is `π`-free BY PLACEMENT, not by luck**, and the
> corpus's recurring `√π` is not a hint that a Gaussian argument is waiting — it is the Γ-factor of
> a different functional.
>
> **And no Gaussian-vs-worst-case refinement can put `√π` to work here**, for a reason §R68.4 makes
> precise: `Γ(1+q/2)` is an **average** over the Littlewood class, while the wall is a
> **supremum** — and §R68.4 exhibits the supremum's attaining family (flip × Rudin–Shapiro, within
> `0.2180` bits). A typical-case constant cannot bound a worst case whose extremiser is explicit.
>
> **Three sub-bit constants, now separated for good:**
>
> ```text
>    0.5000  the Parseval/primitive-row factor 2         place-2 arithmetic  (R68.3)
>    0.4164  gamma/(2 ln 2), the Jensen gap              Gamma at q -> 0     (mode 12)
>    0.4944  1/2 log2(520192/262128), worst-vs-typical t place-2 arithmetic  (R22.1)
> ```
>
> They are three different numbers with three different origins, and only the middle one is
> archimedean. R22.1's `0.4944` in particular is **not** the `γ`-constant it sits next to.

### R68.8 What changed

```text
   ADDED  [EXACT] THE HEIGHT FAMILY IS DIRECTION-WRONG AS A CLASS: the product formula
                  turns p^M | x into a LOWER bound on the archimedean size, and Lehmer,
                  Dobrowolski, Voutier, Smyth, Schinzel-Zassenhaus and Bogomolov/Amoroso-
                  David are ALL lower bounds. Two lower bounds never conflict, so the whole
                  family is LOGICALLY INERT: 0.0000 bits, provably. harith is therefore NOT
                  equivalent to any Lehmer-type statement -- its hypothesis and that family
                  sit on the SAME side of the inequality. (Promotes mode 12's angle-3
                  tautology from one mechanism to a class; the height twin of R44)
   ADDED  [EXACT] and small-points theorems are vacuous a fortiori: our points are ROOTS OF
                  UNITY, height 0. The only nonzero height is h(x) of the VALUE
   ADDED  [PRICED] angle (b) decided and it does not matter: the one non-inert use (Landau
                  x multiplicativity x a Lehmer lower bound) bounds the NUMBER of non-
                  cyclotomic factors (<= 24.6 Smyth, <= 42.7 Lehmer, <= 4065 Voutier-
                  Dobrowolski), while harith's conclusion is a DEGREE statement (n - B =
                  1048448). Dobrowolski's decay in d is exactly what forbids count -> degree
   ADDED  [EXACT — the round's sharpest] mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||^2 EXACTLY,
                  so NormBound's Parseval/AM-GM step is an EQUALITY on the antipodal-flip
                  pairs B = A + n/2 (QM/(2 sqrt t) = 1.000000 at n = 16..256) -- an
                  admissible, arithmetically distinguished class that harith must exclude.
                  The generic 0.5000 bits are NOT available to a proof
   ADDED  [MEASURED] flip x Rudin-Shapiro is admissible at the prize's own density and sits
                  0.2180 bits below the bound with no decay over h = 2^4..2^13 (exhaustive
                  n=16 max: 0.0209 bits). TOTAL PROVABLE ARCHIMEDEAN SLACK <= 0.2180 bits
   CORRECTED      TIGHT.ESTIMATE.WALL.MODE12's "0.4164 bits of total slack" is the FLIP x
                  GENERIC line; the generic-pair gap is 0.9164 and the PROVABLE gap is
                  <= 0.2180. Mode 12 tightens from "tight to 4.2%" to "tight to 2.1%, with an
                  explicit attaining family". Residual wall 14.7763 at orbit 11
   ADDED  [MEASURED] the QM channel, which R16 angle 4 and NEG.DEPLETION both divide out,
                  is ALSO null on the 89 extra-prime witnesses; its only deviations are the
                  t = 2,4 corner (killer value exactly sqrt3/2) and they point UPWARD
   ADDED  [DOMINATED] the window note AT THE PRIZE for the first time: its THM needs
                  log2 p > 11258.2 vs NormBound's 2686.7 vs the prize's 256; in wall units
                  deficit 20.9887 -- 11.4944 bits worse than orbit 0 and 5.9944 worse than
                  the binding wall. Same mechanism, two named losses (all-n frequencies
                  instead of the band's gamma; 2^{deg h} instead of Parseval's 1/2 bit)
   CORRECTED      the note's 8.3/8.5 "exponent race 2/gamma vs deployed 2..4" is at CONSTANT
                  gamma; at the prize gamma = 1/256 so it is n^512 vs n^12.8
   ADDED  [EXACT] sum_{s<v} phi(2^s) = phi(n), and |Res(Phi_{2^s},Phi_{2^v})| = 2^{phi(2^s)},
                  so v_2(sepRes) <= phi(n) = EXACTLY 1.0000 bit = the whole prize budget --
                  but only 1/phi(n) = 1.9e-6 bits is unconditional (Phi_1, from f_D(1) = 0)
                  and the rest assumes a fragment of harith's conclusion. Circular, not slack
   ADDED  [EXACT] 16 sqrt(pi) dig (1): the sliver is NOT the window's archimedean volume
                  (that input is Landau+Jensen, pi-free); it is the margin of the window
                  note's own CONCLUSION -- C(128,64) = 2^124.1714 under the 2^128 target by
                  3.8286 bits = sliver/2, a fourth name for R61's rational. The constant we
                  OWN is the Gamma-factor of the COUNT; the one we NEED is the Gamma-factor
                  of the HEIGHT; opposite sides of the implication
   ADDED  [KILLED] dig (2): the only completion is Stirling (2^B = C(B,B/2) sqrt(pi B/2)),
                  and an Euler product needs p-INDEXED finite factors while R44.3 measured
                  the census constants p-INDEPENDENT (26/26). No functional equation
   ADDED  [EXACT] dig (3): ONE GAMMA, THREE POINTS. Borwein-Lockhart (verbatim) gives the
                  generic L_q normalisation Gamma(1+q/2)^{1/q}: 1 at q=2 (Parseval), sqrt(pi)/2
                  at q=1, e^{-gamma/2} as q->0. harith's ledger is the q->0 member, so THE
                  WALL IS PI-FREE BY PLACEMENT. And no Gaussian refinement can help: Gamma is
                  an AVERAGE, the wall is a SUPREMUM, and R68.4 exhibits the extremiser
   ADDED          the three sub-bit constants separated: 0.5000 (place-2), 0.4164 (Gamma at
                  q->0), 0.4944 (R22.1's worst-vs-typical t, place-2) -- not the same number
   ROUTE SPACE    R44 left two instruments; R68 caps the SIZE-ESTIMATE branch at <= 0.2180
                  bits against a 14.9943-bit wall and shows the named theorems inert, so what
                  survives archimedean is only a BAND-AWARE size input -- and all three
                  measured channels say the band has no archimedean footprint. The live
                  option is EXACT GLOBAL EVALUATION (SYNTHESIS 14 A1.2)
   BIT-GAIN       0.0000 on every angle, priced individually
```

**The finding, in one sentence.** Height theory is the class R44's prohibition and R56.2's redirect
both point at, and turning it on `harith` produces one structural kill and one tightened wall: the
kill is that **every theorem in the height family is a *lower* bound on archimedean size, which is
exactly what the `𝔭`-adic hypothesis already supplies — so the family is logically inert and
`harith` is not equivalent to any Lehmer-type statement**, the seed's hoped-for equivalence failing
because both sides live on the same side of the inequality; and the tightening is that
`NormBound`'s archimedean estimate is **attained** — `mean_{m odd}|ĉ(m)|² = 4t − ‖c_fold‖²` exactly,
so the Parseval step is an *equality* on the antipodal-flip class `B = A + n/2` (admissible,
arithmetically distinguished, and precisely what `harith` must exclude), and adding a Rudin–Shapiro
half brings an explicit admissible family to within `0.2180` bits of the whole bound, which
**corrects mode 12's recorded slack from `0.4164` downward and leaves a residual wall of `14.7763`
bits at orbit 11**; meanwhile the corpus's own height asset, priced at the prize cell for the first
time, turns out to be `11.4944` bits *worse* than the estimate it was hoped to replace (its phase
begins at `p > 2^{11258}`, and its "exponent race `2/γ` vs `2..4`" is `n^{512}` vs `n^{12.8}` once
`γ = 1/256` is substituted); and the `16√π` duty resolves into a single sentence — **`π` and `γ` are
one Γ at two points of the Borwein–Lockhart family, the sliver is the Γ-factor of the *count* and
the wall wants the Γ-factor of the *height*, so the wall is `π`-free by placement and no
Gaussian-versus-worst-case refinement is available, because Γ is an average and the wall is a
supremum whose extremiser is now exhibited.** After R67 retired the symplectic frame and R68 caps
the archimedean-estimate branch, **R44's two admissible instruments have become one: exact global
evaluation.**

---

## R69 (task #120) — exact global evaluation, R44's last admissible instrument: the place 2 DOES evaluate exactly (`v₂(sepRes) = a·φ(n) + ord_{(X+1)}(c_fold mod 2)`, an exact strengthening of `NormBound`'s criterion), it buys **2.0000 bits on R68's own extremizer** where every estimate is capped at `0.2180` — but the near-flip family defeats it in the worst case (`0.0000`), the archimedean branch does **not** evaluate even for Rudin–Shapiro, and the structural reason is named: **every closed form evaluates a RULE, and the band is a CONDITION** (2026-07-30)

*References fetched first: Wikipedia "Stickelberger's theorem" and "Jacobi sum"; Stickelberger's
congruence via search (`ord_p G_k(q) = σ_p(k)/(p−1)`, verbatim). Arithmetic in
`experiments/r69_exact_evaluation.py` — all identities exact (Bareiss determinants over `ℤ`, no
floats in any identity). **Bit-gain toward `harith`: 0.0000 worst-case, 2.0000 on the extremizer
class** — the first instrument in the program to beat R68's archimedean cap at all.*

### R69.0 Verdicts

```text
  item                                tag           verdict
  ---------------------------------  ------------  ----------------------------------------
  the place-2 exact evaluation        [THM]         NEW: v_2(sepRes n f) = a*phi(n) +
                                                    ord_{(X+1)}(g mod 2), where
                                                    f mod Phi_n = 2^a g.  49/49 exact
                                                    agreement at n = 8..64.  Since p is
                                                    ODD this is an exact STRENGTHENING of
                                                    NormBound: the criterion is on the ODD
                                                    PART of sepRes
  full-support +-1 polynomials        [THM]         every D in {-1,1}^h is (X+1)^{h-1}
                                                    mod 2, so v_2(sepRes) = phi(n) - 1
                                                    EXACTLY -- an identity, not a property
                                                    of any particular family
  R68's extremizer, exact-evaluated   [EXACT]       c = (1 - X^{n/2})D gives
                                                    c mod Phi_n = 2D exactly, so
                                                    v_2 = 2 phi(n) - 1 and the odd part is
                                                    2.1957 bits under the bound at h = 128
                                                    (1.0000 flip + 1.0000 full-support +
                                                    0.1957 archimedean).  R68's cap on
                                                    every ESTIMATE is 0.2180 -- exact
                                                    evaluation beats it by 10x
  the anti-correlation                [EXACT]       ONE object c_fold controls both places:
                                                    archimedean bound attained iff
                                                    c_fold = 0; place-2 gain >= 1 bit iff
                                                    c_fold = 0 mod 2.  The estimate's worst
                                                    case sits inside the valuation's best
  -> and its defeat                    KILLED        NEAR-flips separate them: ||c_fold||^2
                                                    = 2 keeps the archimedean cost at the
                                                    bound while c_fold mod 2 = X^a + X^b has
                                                    ord = 2^{v_2(b-a)} = 1 for ODD offset.
                                                    WORST-CASE GAIN 0.0000
  the archimedean branch              MEASURED,     NO closed form even for Rudin-Shapiro --
                                      NEGATIVE      the 2-automatic, Golay-identity-obeying
                                                    best case.  Odd parts of N(P_k):
                                                    1, 1, 17, 13217, 2113*8476663297, then
                                                    36- and 89-digit primes.  No pattern
  the Golay identity                  [EXACT]       P P~ + Q Q~ = 2h verified as a
                                                    polynomial identity in Z[X]/(X^h+1),
                                                    k = 1..6 -- but it relates N(P) to
                                                    N(2h - Q Q~): an equation in two
                                                    unknowns, not an evaluation
  THE STRUCTURAL GAP                  [EXACT]       every closed form in the family
                                                    (Gauss, Jacobi, coset, Stickelberger)
                                                    evaluates an object given by a RULE;
                                                    harith's object is given by a
                                                    CONDITION (q vanishings mod p), and a
                                                    condition has no evaluation until it is
                                                    solved -- which IS harith
```

### R69.1 The place 2 evaluates exactly, and it strengthens the machine-checked criterion

Three standard facts, composed: `2` is **totally ramified** in `ℚ(ζ_n)` for `n = 2^v`
(`(2) = (1−ζ)^{φ(n)}`, one prime, Galois-stable); hence `v₂(N(x)) = v_{(1−ζ)}(x)` for every `x`;
and `Φ_n = X^{n/2}+1 ≡ (X+1)^{φ(n)}` over `𝔽₂`. Writing `f mod Φ_n = 2^a·g` with `g ≢ 0 (mod 2)`:

```text
      v_2(sepRes n f)  =  a * phi(n)  +  ord_{(X+1)}(g mod 2)
```

> **`[THM]` Verified against exact Bareiss resultants: **49/49 agreement** at `n = 8, 16, 32, 64`,
> on ordinary disjoint pairs and on antipodal flips. And because **`p` is odd**, the entire 2-part
> is invisible to `p^{q/2} ∣ sepRes`, so `NormBound`'s criterion sharpens **exactly**:
>
> ```text
>    OLD  |sepRes n f|                      <  p^{q/2}   =>   band-vanishing impossible
>    NEW  |sepRes n f| / 2^{v_2(sepRes)}    <  p^{q/2}   =>   band-vanishing impossible
> ```
>
> with `v₂` given in closed form by the formula above — a **combinatorial** quantity of the folded
> support, no estimate involved. This is an exact global evaluation in R44's admissible second
> class, it is Lean-ready (a few dozen lines: ramification + reduction mod 2), and it is the first
> refinement of that criterion since R37.
>
> **And it is available for one identifiable reason: mod 2 the SIGNS DIE.** `f_D = 1_M − 1_{M'}`
> reduces to the indicator of its **support** — a purely combinatorial object. Archimedeanly the
> signs are everything (they are what makes the cancellation), which is exactly why §R69.4 finds no
> closed form there.

### R69.2 Full-support `±1` polynomials, and the extremizer priced against its own cap

> **`[THM]` Every `D ∈ {−1,1}^h` satisfies `D ≡ 1 + X + ⋯ + X^{h−1} = (X^h+1)/(X+1) = (X+1)^{h−1}`
> mod 2, so `v₂(sepRes) = h − 1 = φ(2h) − 1` **exactly, for every one of them** — an identity about
> the class, not a property of a family.** Confirmed by exact resultant on Rudin–Shapiro,
> `k = 1..7`: `v₂ = 1, 3, 7, 15, 31, 63, 127`.

Now R68's extremizer `c = (1 − X^{n/2})·D`. Since `ζ^{n/2} = −1` on the primitive rows,
`c mod Φ_n = 2D` **exactly** (asserted in the script), so `sepRes n c = 2^{φ(n)}·N(D(ζ))` and
`v₂ = φ(n) + (h−1) = 2φ(n) − 1`:

```text
   k   h     log2|sepRes|/phi   v_2/phi   log2(ODD part)/phi   ledger bound   GAIN
   4   16         2.79313       1.93750         0.85563           3.00000     2.1444
   5   32         3.34456       1.96875         1.37581           3.50000     2.1242
   6   64         3.80604       1.98438         1.82167           4.00000     2.1783
   7  128         4.29646       1.99219         2.30427           4.50000     2.1957
```

> **`[EXACT — the round's proof of concept]` Exact evaluation separates R68's extremizer from the
> ledger bound by `2.1957` bits, where **R68 proved that every archimedean ESTIMATE is capped at
> `0.2180` bits**. A factor `10` past the estimate barrier, on the very object built to saturate
> it.** The decomposition is clean and two of its three terms are exact and unconditional on the
> class:
>
> ```text
>    1.0000  the flip's factor 2      (c mod Phi_n = 2D)              EXACT
>    1.0000  the full-support 2-part  (v_2 = phi(n) - 1, R69.2)       EXACT
>    0.1957  the archimedean slack RS actually has                    measured
> ```
>
> **This is what the route looked like when it worked**: not a better inequality, an identity.

### R69.3 One object controls both places — and the near-flip family separates them

```text
   ARCHIMEDEAN (R68) :  mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||_2^2
                        -> the bound is ATTAINED iff  c_fold = 0        (antipodal flip)
   PLACE 2  (R69.1)  :  v_2(sepRes) = a*phi(n) + ord_{(X+1)}(c_fold mod 2)
                        -> a >= 1, i.e. a FULL bit, iff  c_fold = 0 mod 2
```

> **`[EXACT]` `c_fold` is `f mod Φ_n` up to sign, so the same object governs both places, and it
> governs them in **opposite** directions: the configurations that saturate the archimedean bound
> are exactly the ones that hand back a full bit at the place 2. **The estimate's worst case lies
> inside the valuation's best case.** That is a genuinely new structural fact about the audit, and
> the first time the program's two places have been seen to trade.

**And it is why the round does not close.** The anti-correlation is not uniform:

```text
   near-flip: break ONE antipodal pair.  ||c_fold||^2 = 2, so the archimedean cost stays at
   1 + 1/2 log2 t - O(1/t) -- while c_fold mod 2 = X^a + X^b and
        ord_{(X+1)}(X^a + X^b) = 2^{v_2(b-a)}       (verified: 1, 2, 1, 4, 8, 16)
   An adversary chooses the offset ODD  ->  ord = 1  ->  place-2 gain 1/phi(n) = 0.0000 bits.
```

> **`[KILLED]` **Worst-case gain of the exact place-2 evaluation: `0.0000` bits.** The wall stands
> at `14.9943`. What changed is structural rather than numerical: **it is no longer the same
> configurations that bind at both places**, and the separating family is explicit and thin (one
> broken pair at an odd offset). Anyone who closes that gap — a lower bound on
> `ord_{(X+1)}(c_fold mod 2)` for band-constrained `c` — converts this into up to `2.0000` bits.
> **Recorded as the sharpest available successor question**, and note its type: it is a question
> about the place 2, so by R44 it cannot suffice alone — consistent with the `0.0000`, which the
> arithmetic produced independently of the prohibition.

### R69.4 The archimedean branch does not evaluate, tested on the best object there is

If any family had a closed-form resultant it would be Rudin–Shapiro: 2-automatic, built by a
transfer-matrix recursion with `det = −2ζ^{2^j}`, and obeying the Golay identity. The odd parts of
`N(P_k(ζ_{2h}))`, exactly:

```text
   k=1,2 : 1 , 1        k=3 : 17        k=4 : 13217        k=5 : 2113 * 8476663297
   k=6   : 124756778198061773175594079177782401                        (36 digits, prime)
   k=7   : 6133141392854637024586862544063393219933931362795446457607925097519978993636777878400844 9
```

And the Golay identity **is** exact — verified as a polynomial identity in `ℤ[X]/(X^h+1)` for
`k = 1..6`: `P·P̃ + Q·Q̃ = 2h + 0` where `~` is `X ↦ X^{−1}`.

> **`[MEASURED, NEGATIVE]` **The place-2 part evaluates in closed form and the odd part does not**:
> a sequence of large primes and semiprimes with no pattern, growing like `2^{2.3h}`. The Golay
> identity does not rescue it — it relates `N(P)` to `N(2h − Q·Q̃)`, an **equation in two unknowns**,
> not an evaluation. (Consistent with the literature: Erdélyi's 2014 paper exists precisely because
> *"not even nontrivial lower bounds for the Mahler measure of the Rudin–Shapiro polynomials have
> been known before"* — verbatim.) **If the most structured admissible object in the program has no
> archimedean closed form, the archimedean branch of exact evaluation has no witness.**

### R69.5 Which families evaluate — and the structural gap, stated once

```text
   family                                object        status          witness
   monomial / quadratic phase x -> x^2   Gauss sum     CLOSED FORM     gauss_two_pow_closed:
                                                                       zeta^{k-1}S(2^k) = (1+zeta^2)^k
   product of two characters             Jacobi sum    CLOSED FORM     J = g(chi)g(psi)/g(chi psi),
                                                                       |J| = sqrt p  (verbatim)
   coset indicator 1_{mu_d}              geometric     CLOSED FORM     0 off d | r, else d
   VALUATION of a Gauss sum              Stickelberger CLOSED FORM     ord_p G_k(q) =
                                                                       sigma_p(k)/(p-1) (verbatim)
   full-support +-1 (2-automatic)        RS / Golay    PLACE 2 ONLY    v_2 = phi(n) - 1 (R69.2)
   band-constrained f_D                  harith        NOT A RULE      q vanishings mod p
```

> **`[EXACT]` **Every closed form in the family evaluates an object given by an explicit RULE — a
> character, a coset, an automaton. `harith`'s object is given by an implicit CONDITION, and a
> condition has no evaluation until it is solved.** So "the analogous closed form for
> band-constrained `sepRes`" (SYNTHESIS §14 A1.2) is not a technique waiting to be applied: it
> **presupposes the classification of the band's solution set**, which is `harith`. That is the
> honest shape of route #2, and it explains why R41.4 could name the desideratum without supplying
> it: a mirror statement needs both sides, and our A-side is the unknown.
>
> **What survives is the asset of the round:** the place-2 evaluation needs **no rule**, because mod
> 2 the object degenerates to its support. Stickelberger's genre — a *valuation*-side exact theorem
> — is therefore the one member of the exact-evaluation family that is actually available here, and
> `Multiplicity15` is where it belongs.

### R69.6 What changed

```text
   ADDED  [THM]   v_2(sepRes n f) = a*phi(n) + ord_{(X+1)}(g mod 2), f mod Phi_n = 2^a g
                  (49/49 exact agreement, n = 8..64) -- and since p is ODD this SHARPENS
                  NormBound's criterion exactly: the test is on the ODD PART of sepRes.
                  Lean-ready; the first refinement of that criterion since R37
   ADDED  [THM]   every full-support +-1 polynomial is (X+1)^{h-1} mod 2, so
                  v_2(sepRes) = phi(n) - 1 EXACTLY for the whole class (RS: 1,3,7,...,127)
   ADDED  [EXACT] R68's extremizer exact-evaluated: c mod Phi_n = 2D exactly, v_2 = 2phi(n)-1,
                  and the ODD part is 2.1957 bits under the ledger bound at h = 128 --
                  10x past R68's PROVED 0.2180-bit cap on every archimedean estimate.
                  Decomposition 1.0000 (flip) + 1.0000 (full support) + 0.1957 (archimedean)
   ADDED  [EXACT] THE TWO PLACES TRADE THROUGH ONE OBJECT: c_fold controls the archimedean
                  equality case (||c_fold|| = 0) and the place-2 gain (c_fold = 0 mod 2), in
                  OPPOSITE directions -- the estimate's worst case is the valuation's best
   ADDED  KILLED  and the near-flip family separates them: ||c_fold||^2 = 2 with an ODD
                  offset keeps the archimedean cost at the bound while ord_{(X+1)} = 1.
                  WORST-CASE GAIN 0.0000; the wall stands at 14.9943
   ADDED  [SUCCESSOR] the sharpest successor question, typed: a lower bound on
                  ord_{(X+1)}(c_fold mod 2) for BAND-CONSTRAINED c converts this into up to
                  2.0000 bits -- and being a place-2 question it cannot suffice alone (R44),
                  which the measured 0.0000 confirms independently
   ADDED  MEASURED, NEGATIVE: the archimedean branch does not evaluate even for Rudin-Shapiro
                  (odd parts 1, 1, 17, 13217, 2113*8476663297, then 36- and 89-digit primes;
                  no pattern), and the Golay identity P P~ + Q Q~ = 2h -- verified exactly as
                  a polynomial identity, k = 1..6 -- is an equation in two unknowns
   ADDED  [EXACT] THE STRUCTURAL GAP: every closed form (Gauss, Jacobi, coset, Stickelberger)
                  evaluates a RULE; the band is a CONDITION. So route #2 presupposes the
                  classification of the band's solution set, i.e. harith. This explains
                  R41.4's "names the desideratum, does not supply it" -- the A-side is unknown
   BIT-GAIN       0.0000 worst-case; 2.0000 on the extremizer class (the first instrument in
                  the program to beat the archimedean cap at all)
```

**The finding, in one sentence.** R44's last admissible instrument turns out to be **half
available**: at the place 2 there *is* an exact global evaluation — `v₂(sepRes) = a·φ(n) +
ord_{(X+1)}(c_fold mod 2)`, exact, combinatorial, needing no rule because mod 2 the signs die and
`f_D` collapses to its support indicator — and it **sharpens the machine-checked criterion to the
odd part of `sepRes`**, which buys `2.1957` bits on R68's own extremizer, ten times past the
`0.2180`-bit cap R68 proved binds every archimedean estimate; the two places turn out to **trade
through one object** (`c_fold` saturates the archimedean bound exactly when it hands back a full bit
at 2), which is the first time the program has seen its places anti-correlate; but the trade is
defeated by an explicit thin family (break one antipodal pair at an odd offset: archimedean cost
unchanged, place-2 gain zero), so the **worst-case gain is `0.0000` and the wall stands at
`14.9943`** — and on the archimedean side the branch has no witness at all, since even
Rudin–Shapiro, the most structured admissible object in the program, has resultant odd parts that
are just large primes, its exact Golay identity being an equation in two unknowns rather than an
evaluation. **The structural reason is now named once and for all: every closed form in this family
evaluates an object given by a RULE, and the band is a CONDITION — so route #2 does not await a
technique, it awaits the classification of the band's solution set, which is `harith` itself.**
